"""Station 1 reset: X4 / M6600 -> stop all -> Z zero -> rotary zero.

The sequencer runs in the PLC independently of the PC. Each preparation,
trigger and wait phase occupies a distinct scan; old Done bits cannot finish it.
TMR timer presets are counts * time base in ms (Xinje basic manual, section 3-15).
"""
try:
    from .plc_motion_signals import Ladder, bit, all_of, any_of, negate, compare, append_ladder, render_instructions
except ImportError:
    from plc_motion_signals import Ladder, bit, all_of, any_of, negate, compare, append_ladder, render_instructions

import re

STATE_TEXT = {0:'待机',1:'停止准备',2:'请求三轴停止',3:'等待三轴停止',
              4:'Z轴回零准备',5:'请求Z轴回零',6:'等待Z轴回零',
              7:'双旋转轴回零准备',8:'请求双旋转轴回零',9:'等待双旋转轴回零',
              10:'复位完成',11:'异常停止准备',12:'请求异常停止',13:'等待异常停止',
              14:'复位未完成，三轴已停止',15:'无法确认三轴停止'}
ACTIVE = (*range(1,10),11,12,13)
GATES = {300:6640,310:6641,320:6642,410:6643,420:6644,430:6645,
         600:6646,610:6647,620:6648,400:6639,330:6630,340:6631,350:6632,
         500:6633,510:6634,520:6635}
COMMENTS = {
    'X4':'工位1实体复位按钮：上升沿触发，先停三轴，再Z回0，再双旋转轴回0',
    'M6600':'工位1上位机复位请求，上升沿；不自动重发',
    'M6601':'工位1取消复位请求，PLC处理后清零',
    'M6602':'工位1复位进行中（PLC写）',
    'M6603':'工位1普通运动允许（PLC写）',
    'M6605':'本扫描复位故障汇总，统一撤销触发并转异常停止',
    'M6606':'本扫描取消请求快照',
    'M6607':'X4已松开允许复位，避免上电按住误动作',
    'M6608':'X4上升沿', 'M6609':'软件复位请求上升沿',
    'D6160':'工位1复位阶段：0待机 1-9执行 10完成 11-13异常停止 14停止确认 15停止未确认',
    'D6161':'工位1复位事件序号，接受一次复位加1，16位回绕',
    'D6162':'工位1复位来源：1=X4，2=上位机',
    'D6163':'工位1复位原因：0正常 1停止超时 2Z超时 3旋转超时 4轴故障 5指令异常 6取消',
    'D6164':'工位1复位接口标识H5253，仅PLC写',
    'T500':'工位1复位停止超时10s', 'T501':'工位1复位Z回零超时60s',
    'T502':'工位1复位双旋转回零超时60s','T503':'工位1复位异常停止超时10s',
}
for axis, name in enumerate(('螺母轴K0','Z轴K1','测力轴K2')):
    COMMENTS[f'M{6610+axis}'] = name+'复位顺序内部回零触发'
    COMMENTS[f'M{6613+axis}'] = name+'复位顺序内部停止触发'
for raw, gated in GATES.items():
    COMMENTS[f'M{gated}'] = f'原命令M{raw}经复位互锁后的执行触点'
RESERVED = rb'(?<![A-Z0-9_])(?:M6[6-9][0-9]{2}|T50[0-3])(?![0-9])'


def gate_original_ladder(source):
    """Preserve commissioned instructions/parameters, replace only command contacts."""
    for raw, gated in GATES.items():
        source = re.sub(r'LDP\tM'+str(raw)+r'(?!\d)', 'LDP\tM'+str(gated), source)
    return source


def make_ladder():
    l = Ladder(6700,7000)
    def emit(condition, instruction, kind=21):
        l.add((l.expression(condition),), instruction, kind)
    def mov(condition, value, address='D6160'):
        emit(condition, f'MOV\tK{value}\t{address}')
    def rst(condition, *addresses):
        for address in addresses: emit(condition, f'RST\t{address}',24)
    def set_(condition, *addresses):
        for address in addresses: emit(condition, f'SET\t{address}',23)
    on = bit('SM0')
    startup = bit('SM2')
    l.section('01 初始化 接口标识和每扫描临时位清理')
    for address in range(6160,6164): mov(startup,0,f'D{address}')
    rst(startup,'M6600','M6601','M6607')
    emit(on,'MOV\tH5253\tD6164')
    emit(bit('M6601'),'OUT\tM6606',22)
    for address in range(6610,6616): rst(on,f'M{address}')
    l.section('02 X4和软件复位请求 上升沿检测及阶段快照')
    set_(all_of(negate(bit('X4')),negate(startup)),'M6607')
    l.add(('@X4',),'OUT\tM6608',22)
    l.add(('@M6600',),'OUT\tM6609',22)
    # Snapshot phase flags once before any transitions this scan.
    phases = {s: l.name(compare('D6160','=',f'K{s}'), f'扫描开始阶段{s}：{STATE_TEXT[s]}') for s in range(16)}
    def active_range():
        return any_of(all_of(compare('D6160','>','K0'),compare('D6160','<','K10')),
                      all_of(compare('D6160','>','K10'),compare('D6160','<','K14')))
    active = l.name(active_range(), '扫描开始时复位进行中：阶段1-9或11-13')
    hardware = all_of(bit('M6608'),bit('M6607'))
    accepted = l.name(all_of(negate(startup),negate(active),any_of(hardware,bit('M6609'))), '本扫描接受新的复位请求')
    mov(accepted,1)
    emit(accepted,'INC\tD6161')
    mov(accepted,2,'D6162')
    mov(all_of(accepted,hardware),1,'D6162')
    mov(accepted,0,'D6163')

    l.section('03 三轴停止完成和健康条件')
    stop_done = l.name(all_of(*(all_of(bit(f'M{base}'),negate(bit(f'M{base+1}')))
                        for base in (4100,4300,4500)),
                       *(any_of(compare(f'D{20000+200*i}','=','K0'),
                                compare(f'D{20000+200*i}','=','K1')) for i in range(3))), '三轴A_STOP完成且轴静止')
    healthy = l.name(all_of(*(all_of(bit(f'M{20000+50*i}'),
                             compare(f'D{20001+200*i}','=','K0'),
                             negate(bit(f'M{20001+50*i}'))) for i in range(3))), '三轴已使能且无故障')
    def home_done(axis, base):
        return all_of(bit(f'M{base}'),negate(bit(f'M{base+1}')),negate(bit(f'M{base+2}')),
                      compare(f'D{20000+200*axis}','=','K1'))
    l.section('04 停止准备及触发 正常和异常停止共用清理')
    rst(any_of(phases[1],phases[11]), *(f'M{x}' for x in
        (300,310,320,330,340,350,410,420,430,500,510,520,600,610,620,400,401,4100,4300,4500)))
    mov(phases[1],2)
    mov(phases[11],12)
    set_(any_of(phases[2],phases[12]),'M6613','M6614','M6615')
    mov(phases[2],3)
    mov(phases[12],13)
    mov(all_of(phases[3],stop_done,healthy),4)
    mov(all_of(phases[13],stop_done),14)
    l.section('05 停止确认后先Z回0 再双旋转轴回0 每段独立准备触发等待')
    rst(phases[4],'M2300','M340')
    mov(phases[4],5)
    rst(phases[7],'M2100','M2500','M330','M350')
    mov(phases[7],8)
    for stage, axes in ((5,((2200,6611),)), (8,((2000,6610),(2400,6612)))):
        for parameter, trigger in axes:
            emit(phases[stage],f'EDMOV\tK0\tHD{parameter}')
            for offset in (20,21,22):mov(phases[stage],0,f'HD{parameter+offset}')
            set_(phases[stage],f'M{trigger}')
        mov(phases[stage],stage+1)
    mov(all_of(phases[6],home_done(1,2300)),7)
    mov(all_of(phases[9],home_done(0,2100),home_done(2,2500)),10)

    l.section('06 超时 故障 取消和外部停止 统一转入异常停止')
    rst(on,'M6605')
    failures = []
    for stage, timer, counts, code in ((3,500,100,1),(6,501,600,2),(9,502,600,3),(13,503,100,1)):
        emit(phases[stage],f'TMR\tT{timer}\tK{counts}\tK100')
        if stage==13:
            mov(all_of(phases[13],bit(f'T{timer}'),negate(stop_done)),15)
        else: failures.append((all_of(phases[stage],bit(f'T{timer}')),code))
    home_phases = any_of(*(phases[x] for x in range(4,10)))
    failures += [(all_of(any_of(phases[3],home_phases),negate(healthy)),4),
                 (all_of(phases[3],any_of(*(bit(f'M{x}') for x in (4102,4103,4302,4303,4502,4503)))),5),
                 (all_of(phases[6],any_of(bit('M2303'),bit('M2304'))),5),
                 (all_of(phases[9],any_of(*(bit(f'M{x}') for x in (2103,2104,2503,2504)))),5),
                 (all_of(any_of(accepted,*(phases[x] for x in range(1,10))),bit('M6606')),6),
                 (all_of(home_phases,any_of(bit('M500'),bit('M510'),bit('M520'))),6)]
    for condition, code in failures:
        mov(condition,code,'D6163')
        set_(condition,'M6605')
    mov(bit('M6605'),11)
    rst(bit('M6605'),*(f'M{x}' for x in range(6610,6616)))
    rst(bit('M6606'),'M6601')

    # Re-evaluate AFTER transitions so every normal command is gated immediately.
    l.section('07 更新复位忙及普通运动许可 清除复位期间到达的旧命令')
    l.cache.clear(); l.comparisons.clear()
    active_now = active_range()
    emit(active_now,'OUT\tM6602',22)
    blocked = any_of(active,active_now)
    # Discard requests arriving during reset, including its final scan. They must
    # not become delayed rising edges when normal command gates reopen.
    rst(blocked,*(f'M{x}' for x in (300,310,320,330,340,350,410,420,430,600,610,620,400,401)))
    permitted = any_of(*(compare('D6160','=',f'K{s}') for s in (0,10,14)))
    emit(all_of(permitted,negate(blocked),negate(startup)),'OUT\tM6603',22)
    l.section('08 命令互锁 回零允许复位内部触发 停止始终可用')
    for raw, gated in GATES.items():
        external = all_of(bit(f'M{raw}'),bit('M6603'))
        if raw in (330,340,350):
            external = any_of(external,bit(f'M{6610+(raw-330)//10}'))
        elif raw in (500,510,520):
            external = any_of(bit(f'M{raw}'),bit(f'M{6613+(raw-500)//10}'))
        emit(external,f'OUT\tM{gated}',22)
    return l


def patch_ladder(source):
    return append_ladder(source,make_ladder(),'工位1 X4及上位机复位 先停止再Z回零再旋转回零')


def instruction_list():
    return render_instructions(make_ladder(), '工位1复位 独立状态D6160-D6164 先停止再Z回0再旋转回0')
