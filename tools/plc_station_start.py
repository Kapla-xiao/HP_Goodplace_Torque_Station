"""X1 records one full-flow request; the PC retains ownership of recipe execution."""
try:
    from .plc_motion_signals import Ladder, bit, all_of, negate, compare, append_ladder, render_instructions
except ImportError:
    from plc_motion_signals import Ladder, bit, all_of, negate, compare, append_ladder, render_instructions

COMMENTS = {
    'X1': '工位1全流程启动按钮，上升沿，一次执行一轮上位机当前配方',
    'D6170': 'X1启动事件序号，独立读取；按一次加1，16位回绕',
    'D6171': 'X1上位机会话许可，0禁用，非0随机令牌；PLC启动清零',
    'M7000': 'X1松开后允许下一次按下',
    'M7001': 'X1上升沿内部脉冲',
    'T504': 'X1松开消抖50ms',
}
RESERVED = rb'(?<![A-Z0-9_])(?:M7[01][0-9]{2}|T504)(?![0-9])'


def make_ladder():
    l = Ladder(7100,7200)
    l.section('01 上电清除旧事件和上位机许可')
    for instruction,kind in (('MOV\tK0\tD6170',21),('MOV\tK0\tD6171',21),('RST\tM7000',24)):
        l.add(('SM2',),instruction,kind)
    l.section('02 松开50ms才允许下一次按下 长按只产生一次事件')
    released = l.expression(negate(bit('X1')))
    l.add((released,), 'TMR\tT504\tK5\tK10')
    l.add(('T504',), 'SET\tM7000',24)
    l.add(('@X1',), 'OUT\tM7001',22)
    l.section('03 仅准备好且上位机允许时记录一次启动 X4复位优先')
    allowed = l.expression(all_of(bit('M7001'),bit('M7000'),bit('M6603'),
                                 negate(bit('M6602')),negate(bit('SM2')),
                                 compare('D6109','=','K1'),negate(compare('D6171','=','K0'))))
    l.add((allowed,), 'INC\tD6170')
    l.add((allowed,), 'MOV\tK0\tD6180')
    l.add(('M7001',), 'RST\tM7000',24)
    return l


def patch_ladder(source):
    return append_ladder(source,make_ladder(),'工位1 X1全流程启动事件 上位机在线许可后按下生效')


def instruction_list():
    return render_instructions(make_ladder(), 'X1单次全流程启动 独立事件D6170 许可D6171')
