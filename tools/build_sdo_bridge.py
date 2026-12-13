"""Append SDO ladder rungs to a COPY of the supplied XDH project.

Preserves both source mirrors (ladnodes_instlist and ladmodules), every original
rung, all EtherCAT mappings, and all other archive entries. The generated project
must still be compiled in Xinje XDPPro before it is downloaded to a PLC.
"""
from pathlib import Path
from datetime import datetime
import re
import shutil
from zipfile import ZipFile
import xml.etree.ElementTree as ET
from xml.sax.saxutils import escape

try:
    from . import plc_motion_signals, plc_station_reset, plc_station_start, plc_part_result
except ImportError:  # Direct invocation: python tools/build_sdo_bridge.py
    import plc_motion_signals
    import plc_station_reset
    import plc_station_start
    import plc_part_result

ROOT = Path(__file__).resolve().parent.parent
SOURCE = ROOT / "PLC" / "车间测力机.xdp"
if not SOURCE.exists():
    SOURCE = ROOT / "PLC" / "backups" / "车间测力机_生成基线.xdp"
DESTINATION = ROOT / "PLC" / "车间测力机_含SDO标定.xdp"
LADDER_FILES = ("plc1/ladnodes_instlist.xmd", "plc1/ladmodules.xmd")
# Ordinary contact code 2, function code 21 and reset code 24 are the encodings
# already used in the supplied XDP project's CompressLadNodes.
RUNGS = (
    ("SM2", "RST\tM6000", 24),
    ("SM2", "RST\tM6001", 24),
    ("SM2", "RST\tM6002", 24),
    ("SM2", "MOV\tK2\tD6006", 21),
    ("SM0", "MOV\tH5344\tD6010", 21),
    ("SM0", "MOV\tK1\tD6011", 21),
    ("SM0", "MOV\tD6012\tD6013", 21),
    ("M6000", "EC_SDORD\tD6000\tD6001\tD6002\tD6004\tD6006\tM6002", 21),
    ("M6001", "EC_SDOWR\tD6000\tD6001\tD6002\tD6004\tD6003\tD6006\tM6002", 21),
)
COMMENTS = {
    "D6000": "标定SDO：EtherCAT从站号，工位1/2/3对应3/4/5",
    "D6001": "标定SDO：对象索引",
    "D6002": "标定SDO：子索引",
    "D6003": "标定SDO：数据字节数1/2/4",
    "D6004": "标定SDO：数据低字（读结果/写参数）",
    "D6005": "标定SDO：数据高字",
    "D6006": "标定SDO：指令状态，0等待/1处理中/2成功/其他错误",
    "D6010": "标定SDO：程序标识H5344，仅PLC写",
    "D6011": "标定SDO：接口版本K1，仅PLC写",
    "D6012": "标定SDO：上位机扫描握手请求",
    "D6013": "标定SDO：PLC扫描握手回显，仅PLC写",
    "M6000": "标定SDO：读触发，完成后上位机复位",
    "M6001": "标定SDO：写触发，完成后上位机复位",
    "M6002": "标定SDO：完成锁存位，每次请求前上位机复位",
}


def patch_ladder(source):
    match = re.search(r"<CompressLadNodes>(.*?)</CompressLadNodes>", source, re.S)
    if match is None:
        raise ValueError("Missing ladder source")
    original = match[1]
    last = max(int(value) for value in re.findall(r"(?m)^\s*(\d+):", original))
    label_row, group_row = last + 1, last + 2
    nodes = [f"{label_row}:0,0,25,;变送器标定SDO通讯 单客户端串行使用 D6000-M6002,",
             f"{group_row}:0,0,14,GROUP,"]
    wires = []
    for row, (contact, instruction, kind) in enumerate(RUNGS, start=last + 3):
        nodes.append(f"{row}:0,0,2,LD\t{contact},11,0,{kind},{instruction},")
        wires.append(f"{row}:" + ''.join(f"{col},10," for col in range(1, 11)))
    nodes.append(f"{last + 3 + len(RUNGS)}:0,0,14,GROUPE,")
    source = source[:match.end(1)] + '\n' + '\n'.join(nodes) + source[match.end(1):]
    source = source.replace("</CompressLines>", '\n' + '\n'.join(wires) + "</CompressLines>", 1)
    ET.fromstring(source)
    return source


def build(source=SOURCE, destination=DESTINATION):
    source, destination = Path(source), Path(destination)
    if source.resolve() == destination.resolve():
        raise ValueError("Refusing to overwrite the original PLC project")
    with ZipFile(source) as archive:
        entries = {entry.filename: archive.read(entry) for entry in archive.infolist()}
        pattern = rb"(?<![A-Z0-9_])(?:D60(?:0[0-9]|[12][0-9]|3[01])|M60(?:0[0-9]|1[0-5]))(?![0-9])"
        for name, data in entries.items():
            if re.search(pattern, data):
                raise ValueError(f"Reserved SDO address range already used: {name}")
            if re.search(plc_motion_signals.RESERVED, data):
                raise ValueError(f"Reserved motion status address range already used: {name}")
            if re.search(plc_station_reset.RESERVED, data):
                raise ValueError(f"Reserved station reset address range already used: {name}")
            if re.search(plc_station_start.RESERVED, data):
                raise ValueError(f"Reserved station start address range already used: {name}")
            if re.search(plc_part_result.RESERVED, data):
                raise ValueError(f"Reserved part result address or output already used: {name}")
        for name in LADDER_FILES:
            ladder = plc_station_reset.gate_original_ladder(entries[name].decode("utf-8"))
            ladder = plc_station_reset.patch_ladder(patch_ladder(ladder))
            ladder = plc_station_start.patch_ladder(ladder)
            ladder = plc_motion_signals.patch_ladder(ladder)
            entries[name] = plc_part_result.patch_ladder(ladder).encode("utf-8")
        name = "plc1/regcomment.xmd"
        comments = entries[name].decode("utf-8")
        named_comments = {}
        for module in (plc_motion_signals, plc_station_reset, plc_station_start, plc_part_result):
            named_comments.update(module.make_ladder().comments)
            named_comments.update(module.COMMENTS)
        comments = comments.replace("</CompressRegComments>",
                                    '\n' + '\n'.join(escape(f"{key}:{value}") for key, value in
                                                    (COMMENTS | named_comments).items())
                                    + '\n</CompressRegComments>')
        ET.fromstring(comments)
        entries[name] = comments.encode("utf-8")
        if destination.exists():
            backup_dir = destination.parent / "backups"
            backup_dir.mkdir(exist_ok=True)
            stamp = datetime.now().strftime("%Y%m%d-%H%M%S-%f")
            shutil.copy2(destination, backup_dir / f"{destination.stem}_{stamp}.xdp")
        staged = destination.with_suffix(destination.suffix + ".tmp")
        with ZipFile(staged, "w") as output:
            for entry in archive.infolist():
                output.writestr(entry, entries[entry.filename])
        staged.replace(destination)
    # An instruction-list fallback is provided for review/manual entry, without END
    # so it can be appended to the existing main program in the programming tool.
    instructions = ["; XDH SDO bridge v1. Generated by tools/build_sdo_bridge.py",
                    "; Single client only; see SDO_标定接入说明.txt before download.", ""]
    for contact, instruction, _ in RUNGS:
        instructions.extend([f"LD\t{contact}", instruction, ""])
    (destination.parent / "SDO_Bridge.il").write_text('\n'.join(instructions), encoding="utf-8-sig")
    (destination.parent / "Motion_Status.il").write_text(
        plc_motion_signals.instruction_list(), encoding="utf-8-sig")
    (destination.parent / "Station1_Reset.il").write_text(
        plc_station_reset.instruction_list(), encoding="utf-8-sig")
    (destination.parent / "Station1_Start.il").write_text(
        plc_station_start.instruction_list(), encoding="utf-8-sig")
    (destination.parent / "Part_Result.il").write_text(
        plc_part_result.instruction_list(), encoding="utf-8-sig")
    return destination


if __name__ == "__main__":
    print(build())
