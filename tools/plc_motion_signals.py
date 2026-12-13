"""Generate the eleven motion signals (D6100..D6110) and the position/force copy (D6172..D6179).

LDI node type 3 is defined by XDPPro Support.LadNodeNS.NodeTypeEnum.ND_INOT.
CMP/EDCMP produce greater/equal/less bits in that order (Xinje basic manual).
All temporary results are refreshed every scan; none are persistent latches.
"""
import re
import xml.etree.ElementTree as ET
from xml.sax.saxutils import escape


STATUS_NAMES = (
    "螺母轴运动中", "螺母轴已停止", "螺母轴正转", "螺母轴反转",
    "测力轴运动中", "测力轴已停止", "测力轴正转", "测力轴反转",
    "可绘图", "准备好（三轴）", "可计算",
)
COMMENTS = {f"D{6100+i}": f"运动状态[{i}]：{name}，0否/1是，PLC只读输出"
            for i, name in enumerate(STATUS_NAMES)}
COMMENTS.update({
    "D6120": "可计算配置：角度下限FP64，占D6120-D6123，单位度",
    "D6124": "可计算配置：角度上限FP64，占D6124-D6127，单位度",
    "D6128": "可计算配置：1启用/0禁用，上电清零，修改上下限前先禁用",
    "D6140": "11个运动状态发布缓冲D6140-D6150，不含X1和X4",
    "M6200": "运动状态内部运算区M6200-M6599，禁止外部写入",
})
# HD5012 螺母轴位置、HD5032 Z 轴位置、HD5052 测力轴位置、HD5072 工位1变送器力值（均为32位）
POSITION_FORCE_SOURCES = (5012, 5032, 5052, 5072)
COMMENTS.update({f"D{6172 + 2 * index}": f"{name}，HD{source}副本，32位，PLC每扫描刷新，只读"
                 for index, (source, name) in enumerate(zip(
                     POSITION_FORCE_SOURCES, ("螺母轴位置", "Z轴位置", "测力轴位置", "工位1变送器力值原始值")))})
RESERVED = rb"(?<![A-Z0-9_])(?:D61[0-9]{2}|M6[2-5][0-9]{2})(?![0-9])"


def bit(address):
    return ("bit", address)


def all_of(*args):
    return ("and", *args)


def any_of(*args):
    return ("or", *args)


def negate(arg):
    return ("not", arg)


def compare(left, relation, right, floating=False):
    return ("EDCMP" if floating else "CMP", left, relation, right)


class Ladder:
    def __init__(self, start_bit=6200, end_bit=6600):
        self.rungs = []
        self.next_bit = start_bit
        self.end_bit = end_bit
        self.cache = {}
        self.comparisons = {}
        self.sections = {}
        self.comments = {}

    def section(self, title):
        self.sections[len(self.rungs)] = title

    def name(self, expr, title):
        contact = self.expression(expr)
        self.comments[contact.lstrip('!')] = ('不满足：' if contact.startswith('!') else '') + title
        return bit(contact)

    def allocate(self, count=1):
        start = self.next_bit
        self.next_bit += count
        if self.next_bit > self.end_bit:
            raise ValueError("Motion status scratch range exhausted")
        return f"M{start}"

    def add(self, contacts, instruction, kind=21):
        if not 1 <= len(contacts) <= 11:
            raise ValueError("Ladder row exceeds available contact columns")
        self.rungs.append((tuple(contacts), instruction, kind))

    def expression(self, expr):
        if expr in self.cache:
            return self.cache[expr]
        op, *args = expr
        if op == "bit":
            result = args[0]
        elif op in ("CMP", "EDCMP"):
            left, relation, right = args
            key = (op, left, right)
            if key not in self.comparisons:
                base = self.allocate(3)
                self.add(("SM0",), f"{op}\t{left}\t{right}\t{base}")
                self.comparisons[key] = int(base[1:])
                for offset, symbol in enumerate(('>', '=', '<')):
                    self.comments[f'M{int(base[1:])+offset}'] = f'{left} {symbol} {right} 比较结果'
            start = self.comparisons[key]
            result = f"M{start + {'>': 0, '=': 1, '<': 2}[relation]}"
        elif op == "not":
            source = self.expression(args[0])
            # Native normally-closed contact replaces two rows and a scratch relay.
            result = source[1:] if source.startswith('!') else '!' + source
        elif op in ("and", "or"):
            sources = [self.expression(arg) for arg in args]
            if not sources:
                raise ValueError("Empty expression")
            if len(sources) == 1:
                return sources[0]
            result = self.allocate()
            self.comments[result] = (' 且 ' if op == 'and' else ' 或 ').join(sources).replace('!', '非')
            if op == "and":
                # Split long series chains into intermediate coils.
                while len(sources) > 11:
                    intermediate = self.allocate()
                    self.comments[intermediate] = ' 且 '.join(sources[:11]).replace('!', '非')
                    self.add(sources[:11], f"OUT\t{intermediate}", 22)
                    sources = [intermediate, *sources[11:]]
                self.add(sources, f"OUT\t{result}", 22)
            else:
                self.add((sources[0],), f"OUT\t{result}", 22)
                for source in sources[1:]:
                    self.add((source,), f"SET\t{result}", 23)
        else:
            raise ValueError(op)
        self.cache[expr] = result
        return result


def make_ladder():
    ladder = Ladder()
    ladder.section('01 角度区间初始化 未确认生产角度前保持禁用')
    # Non-retained configuration: no guessed production angle limits.
    for address in range(6120, 6129):
        ladder.add(("SM2",), f"MOV\tK0\tD{address}")
    running_scan = negate(bit("SM2"))
    axes = []
    for axis, (home, move, stop) in enumerate(((2100, 2700, 4100),
                                              (2300, 2900, 4300),
                                              (2500, 3100, 4500))):
        title = ('螺母轴K0', 'Z轴K1', '测力轴K2')[axis]
        ladder.section(f'02-{axis+1} {title} 健康 运动 停止及方向判断')
        state = f"D{20000 + axis * 200}"
        healthy = all_of(running_scan, bit(f"M{20000 + axis * 50}"),
                         negate(bit(f"M{20001 + axis * 50}")),
                         compare(f"D{20001 + axis * 200}", "=", "K0"))
        busy = any_of(*(bit(f"M{base+offset}") for base in (home, move, stop)
                        for offset in (1, 2)))
        state_moving = all_of(compare(state, ">", "K1"), compare(state, "<", "K7"))
        moving = all_of(running_scan, any_of(state_moving, busy))
        # Include commands awaiting acceptance, not only feedback after acceptance.
        pending = any_of(*(bit(f"M{base+10*axis}") for base in (300, 330, 410, 500, 600)),
                         bit("M400"), bit("M401"))
        stopped = all_of(healthy, compare(state, "=", "K1"),
                         negate(moving), negate(pending))
        velocity = f"D{20048 + axis * 200}"
        forward = all_of(healthy, moving, compare(velocity, ">", "K0", True))
        reverse = all_of(healthy, moving, compare(velocity, "<", "K0", True))
        axes.append(tuple(ladder.name(expr, title+'：'+label) for expr, label in
                          zip((moving, stopped, forward, reverse, healthy),
                              ('运动中', '已停止', '正转', '反转', '已使能且无故障'))))

    nut, z, force = axes
    ladder.section('03 可绘图 准备好 可计算')
    reset_clear = all_of(negate(bit("M6602")),negate(compare('D6160','=','K15')))
    plotting = all_of(reset_clear, any_of(force[2], force[3]))
    ready = all_of(reset_clear, nut[1], z[1], force[1],
                   *(negate(direction) for direction in (*nut[2:4], *force[2:4])))
    # Use positive comparisons so invalid/unordered comparisons cannot allow a sample.
    lower_ok = any_of(compare("D20444", ">", "D6120", True),
                      compare("D20444", "=", "D6120", True))
    upper_ok = any_of(compare("D20444", "<", "D6124", True),
                      compare("D20444", "=", "D6124", True))
    interval_ok = any_of(compare("D6120", "<", "D6124", True),
                         compare("D6120", "=", "D6124", True))
    calculable = all_of(force[4], compare("D6128", "=", "K1"),
                        interval_ok, lower_ok, upper_ok)
    outputs = (*nut[:4], *force[:4], plotting, ready, calculable)
    contacts = [ladder.expression(expr) for expr in outputs]
    for contact, name in zip(contacts, STATUS_NAMES):
        ladder.comments[contact.lstrip('!')] = name
    # Publish only after every expression has been evaluated. Avoid exposing the
    # temporary clear/set operations used for Boolean expression evaluation.
    ladder.section('04 仅发布11个运动信号 D6100-D6110')
    for index, contact in enumerate(contacts):
        ladder.add(("SM0",), f"MOV\tK0\tD{6140+index}")
        ladder.add((contact,), f"MOV\tK1\tD{6140+index}")
    ladder.add(("SM0",), "BMOV\tD6140\tD6100\tK11")
    # 上位机每帧一次 FC03 读 D6100-D6179；HD 区与 D 区不能合并成一个请求，只复制需要的 4 个双字。
    ladder.section('05 复制位置与力值到 D6172-D6179 供上位机一次连续读取')
    for index, source in enumerate(POSITION_FORCE_SOURCES):
        ladder.add(("SM0",), f"DMOV\tHD{source}\tD{6172 + 2 * index}")
    return ladder


def patch_ladder(source):
    return append_ladder(source, make_ladder(), "运动信号 D6100-D6110 共11字 位置力值副本D6172-D6179 X1和X4独立读取")


def append_ladder(source, ladder, label):
    match = re.search(r"<CompressLadNodes>(.*?)</CompressLadNodes>", source, re.S)
    if match is None:
        raise ValueError("Missing ladder source")
    last = max(map(int, re.findall(r"(?m)^\s*(\d+):", match[1])))
    nodes = [f"{last+1}:0,0,25,;{label},",
             f"{last+2}:0,0,14,GROUP,"]
    wires = []
    row = last+3
    for index, (contacts, instruction, kind) in enumerate(ladder.rungs):
        if index in ladder.sections:
            nodes.append(f'{row}:0,0,25,;{ladder.sections[index]},')
            row += 1
        # The original XDP stores series contacts as LD nodes, not AND nodes.
        cells = ''.join(f"{col},0,30,LDP\t{contact[1:]}," if contact.startswith('@')
                        else f"{col},0,3,LDI\t{contact[1:]}," if contact.startswith('!')
                        else f"{col},0,2,LD\t{contact},"
                        for col, contact in enumerate(contacts))
        nodes.append(f"{row}:" + cells + f"11,0,{kind},{instruction},")
        wires.append(f"{row}:" + ''.join(f"{col},10," for col in range(len(contacts), 11)))
        row += 1
    nodes.append(f"{row}:0,0,14,GROUPE,")
    source = source[:match.end(1)] + '\n' + escape('\n'.join(nodes)) + source[match.end(1):]
    source = source.replace("</CompressLines>", '\n' + '\n'.join(wires) + "</CompressLines>", 1)
    ET.fromstring(source)
    return source


def render_instructions(ladder, title):
    lines = ['; '+title]
    for index, (contacts, instruction, _) in enumerate(ladder.rungs):
        if index in ladder.sections:
            lines += ['; '+ladder.sections[index]]
        for i, contact in enumerate(contacts):
            op = ('LDP' if i == 0 else 'ANDP') if contact.startswith('@') else (
                ('LDI' if i == 0 else 'ANI') if contact.startswith('!') else ('LD' if i == 0 else 'AND'))
            lines.append(op+'\t'+contact.lstrip('!@'))
        lines += [instruction, ""]
    return '\n'.join(lines)


def instruction_list():
    return render_instructions(make_ladder(), '连续运动信号 D6100-D6110 共11字，位置力值副本 D6172-D6179；需在XDPPro编译后下载。')
