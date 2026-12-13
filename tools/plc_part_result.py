"""Station 1 completed-part lamps: Y13 green, Y14 red, mutually exclusive."""
try:
    from .plc_motion_signals import Ladder, bit, all_of, any_of, negate, compare, append_ladder, render_instructions
except ImportError:
    from plc_motion_signals import Ladder, bit, all_of, any_of, negate, compare, append_ladder, render_instructions

COMMENTS = {
    'Y13': '工位1零件合格绿灯，整轮自动测力流程完成且合格后亮',
    'Y14': '工位1零件不合格红灯，整轮流程完成且零件异常后亮',
    'D6180': '零件结果请求：0双灯灭，1合格绿灯，2不合格红灯；上位机写',
    'D6181': '零件结果已执行状态：0双灯灭，1绿灯，2红灯；PLC只读输出',
    'D6182': '零件结果接口标识H5254，PLC只读输出',
    'D6183': '零件结果接口版本K1，PLC只读输出',
}
RESERVED = rb'(?<![A-Z0-9_])(?:D618[0-3]|M72[0-9]{2}|Y13|Y14)(?![0-9])'


def make_ladder():
    l = Ladder(7200, 7300)
    l.section('01 零件结果接口及上电复位灭灯')
    l.add(('SM0',), 'MOV\tH5254\tD6182')
    l.add(('SM0',), 'MOV\tK1\tD6183')
    clear = l.expression(any_of(bit('SM2'), bit('M6602')))
    l.add((clear,), 'MOV\tK0\tD6180')
    l.add(('SM0',), 'MOV\tK0\tD6181')
    l.section('02 接收已完成零件的结果 非法值双灯灭')
    valid = l.expression(all_of(negate(bit('SM2')), negate(bit('M6602')),
                               any_of(compare('D6180', '=', 'K1'), compare('D6180', '=', 'K2'))))
    l.add((valid,), 'MOV\tD6180\tD6181')
    l.section('03 单一结果状态驱动红绿灯 互斥输出')
    for code, output in ((1, 'Y13'), (2, 'Y14')):
        enabled = l.expression(compare('D6181', '=', f'K{code}'))
        l.add((enabled,), f'OUT\t{output}', 22)
    return l


def patch_ladder(source):
    return append_ladder(source, make_ladder(), '工位1整件测试结果 Y13合格绿灯 Y14不合格红灯')


def instruction_list():
    return render_instructions(make_ladder(), '零件完成结果 D6180-D6183 Y13绿 Y14红')
