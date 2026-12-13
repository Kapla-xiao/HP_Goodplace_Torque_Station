"""Rebuild three independent station configuration pages; then run pyside6-uic."""
from pathlib import Path
import re
import sys
import xml.etree.ElementTree as ET

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))
from QTools.Force_Recipe import COMPLETION_OPTIONS, EDITABLE_ACTIONS, Z_TARGET_MIN, Z_TARGET_MAX, default_recipe


def prop(node, name, kind, value):
    child = ET.SubElement(ET.SubElement(node, "property", name=name), kind)
    child.text = str(value)
    return child


def size(node, name, width, height):
    child = ET.SubElement(ET.SubElement(node, "property", name=name), "size")
    ET.SubElement(child, "width").text = str(width)
    ET.SubElement(child, "height").text = str(height)


def font(node, points, bold=False):
    child = ET.SubElement(ET.SubElement(node, "property", name="font"), "font")
    ET.SubElement(child, "family").text = "Microsoft YaHei UI"
    ET.SubElement(child, "pointsize").text = str(points)
    if bold:
        ET.SubElement(child, "bold").text = "true"


def layout(parent, kind, name, **attrs):
    if parent.tag == "layout":
        parent = ET.SubElement(parent, "item")
    return ET.SubElement(parent, "layout", {"class": kind, "name": name, **attrs})


def widget(parent, kind, name, text=None, **item_attrs):
    if parent.tag == "layout":
        parent = ET.SubElement(parent, "item", {k: str(v) for k, v in item_attrs.items()})
    node = ET.SubElement(parent, "widget", {"class": kind, "name": name})
    if text is not None:
        prop(node, "title" if kind == "QGroupBox" else "text", "string", text)
    return node


def button(parent, name, text):
    node = widget(parent, "QPushButton", name, text)
    size(node, "minimumSize", 0, 34)
    return node


def spin(parent, name, minimum, maximum, value=0, suffix="", decimals=0, **attrs):
    node = widget(parent, "QDoubleSpinBox", name, **attrs)
    for key, val in (("minimum", minimum), ("maximum", maximum), ("value", value)):
        prop(node, key, "double", val)
    prop(node, "decimals", "number", decimals)
    prop(node, "keyboardTracking", "bool", "false")
    if suffix:
        prop(node, "suffix", "string", suffix)
    size(node, "minimumSize", 0, 34)
    return node


def build():
    pages = []
    for station in (1, 2, 3):
        suffix = f"_{station}"
        page = ET.Element("widget", {"class": "QWidget", "name": "Station_Page" + suffix})
        pages.append(page)
        font(page, 10)
        main = layout(page, "QVBoxLayout", "Settings_Layout" + suffix)
        for margin in ("leftMargin", "topMargin", "rightMargin", "bottomMargin"):
            prop(main, margin, "number", 20)
        prop(main, "spacing", "number", 12)
        title = widget(main, "QLabel", "Settings_Title" + suffix, f"工位 {station} · 测力流程配置")
        font(title, 22, True)
        subtitle = widget(main, "QLabel", "Settings_Subtitle" + suffix,
                          f"为工位 {station} 编排 Z 轴升降、双旋转轴动作与测力采样。执行步骤独立保存在本机。")
        prop(subtitle, "wordWrap", "bool", "true")
        entry_suffix = "" if station == 1 else suffix
        calibration_row = layout(main, "QHBoxLayout", "Calibration_Entry_Layout" + entry_suffix)
        calibration_hint = widget(calibration_row, "QLabel", "Calibration_Entry_Hint" + entry_suffix,
                                  "变送器标定 · 点击后工位 1 的 Z 轴先移动到 -2400，到位后进入分步标定")
        prop(calibration_hint, "wordWrap", "bool", "true")
        calibration_button = button(calibration_row, "Calibration_Open" + entry_suffix, "标定")
        prop(calibration_button, "toolTip", "string", "工位 1 的 Z 轴先移动到 -2400，到位后标定当前工位变送器")
        if station == 1:
            reset_row = layout(main, 'QHBoxLayout', 'Station_Reset_Layout_1')
            hint = widget(reset_row, 'QLabel', 'Station_Reset_Status_1',
                          '工位1复位：先停止三轴，Z轴回0，再让两个旋转轴回0')
            prop(hint, 'wordWrap', 'bool', 'true')
            reset_button = button(reset_row, 'Station_Reset_1', '工位1复位（回零）')
            prop(reset_button, 'autoRepeat', 'bool', 'false')
        body = layout(main, "QVBoxLayout", "Station_Layout" + suffix)
        prop(body, "spacing", "number", 8)
        timer_row = layout(body, "QHBoxLayout", "Measurement_Timer_Layout" + suffix)
        timer = widget(timer_row, "QLabel", "Auto_Tighten_Timer" + suffix, "测力计时：0.0 / 45 s")
        prop(timer, "toolTip", "string", "自动测力开始后计时；45 秒未连续五组达标则标记零件异常，确认停止后继续后续步骤。范围随执行步骤一起保存。")
        content = layout(body, "QHBoxLayout", "Recipe_Content" + suffix, stretch="1,0")
        for margin in ("leftMargin", "rightMargin"):
            prop(content, margin, "number", 20)
        left = layout(content, "QVBoxLayout", "Recipe_List_Layout" + suffix)
        top = layout(left, "QHBoxLayout", "Recipe_Toolbar" + suffix)
        for margin in ("leftMargin", "rightMargin"):
            prop(top, margin, "number", 0)
        widget(top, "QLabel", "Recipe_Name_Label" + suffix, "执行步骤名称")
        name = widget(top, "QLineEdit", "Recipe_Name" + suffix)
        prop(name, "text", "string", default_recipe(station)["name"])
        prop(name, "maxLength", "number", 80)
        size(name, "minimumSize", 160, 36)
        for key, text in (("Import_Recipe", "导入"),
                          ("Export_Recipe", "导出")):
            button(top, key + suffix, text)
        widget(top, "QLabel", "Torque_Min_Label" + suffix, "力值判定下限（绝对值）")
        lower_limit = spin(top, "Torque_Min" + suffix, 0, 1e6, 24, " kgf·cm", decimals=1)
        prop(lower_limit, "singleStep", "double", 0.1)
        widget(top, "QLabel", "Torque_Max_Label" + suffix, "上限")
        upper_limit = spin(top, "Torque_Max" + suffix, 0, 1e6, 28, " kgf·cm", decimals=1)
        prop(upper_limit, "singleStep", "double", 0.1)
        button(top, "Save_Recipe" + suffix, "保存执行步骤")
        tools = layout(left, "QHBoxLayout", "Step_Toolbar" + suffix)
        for key, text in (("Add_Step", "+ 添加"), ("Duplicate_Step", "复制"),
                          ("Delete_Step", "删除"), ("Move_Up", "上移"), ("Move_Down", "下移")):
            button(tools, key + suffix, text)
        widget(tools, "QLabel", "Step_Count" + suffix,
               f'{len(default_recipe(station)["steps"])} 个步骤 · 顺序执行')
        table = widget(left, "QTableWidget", "Recipe_Table" + suffix)
        prop(table, "editTriggers", "set", "QAbstractItemView::EditTrigger::NoEditTriggers")
        prop(table, "selectionBehavior", "enum", "QAbstractItemView::SelectionBehavior::SelectRows")
        prop(table, "selectionMode", "enum", "QAbstractItemView::SelectionMode::SingleSelection")
        prop(table, "alternatingRowColors", "bool", "true")
        prop(table, "showGrid", "bool", "false")
        size(table, "minimumSize", 0, 220)
        prop(table, "rowCount", "number", 0)
        for title in ("步骤", "动作", "目标位置", "速度", "等待/采样", "采集力值", "完成条件", "备注"):
            col = ET.SubElement(table, "column")
            prop(col, "text", "string", title)
        editor = widget(content, "QGroupBox", "Step_Editor" + suffix, "")
        prop(editor, "styleSheet", "string",
             f"QGroupBox#Step_Editor{suffix} {{ margin-top: 0px; padding-top: 0px; }}")
        size(editor, "minimumSize", 280, 0)
        size(editor, "maximumSize", 320, 16777215)
        form = layout(editor, "QFormLayout", "Step_Form" + suffix)
        prop(form, "verticalSpacing", "number", 6)
        labels = ("动作", "目标位置", "定位速度", "等待 / 采样时间", "采样", "备注")
        for row, title in enumerate(labels):
            name = "Step_Action_Label" if row == 0 else (
                "Step_Target_Label" if row == 1 else
                "Step_Speed_Label" if row == 2 else
                "Step_Field_Label_%s" % (row + 1))
            widget(form, "QLabel", name + suffix, title, row=row if row < 3 else row + 1, column=0)
        widget(form, "QLabel", "Step_Completion_Label" + suffix, "完成条件", row=3, column=0)
        completion = widget(form, "QComboBox", "Step_Completion" + suffix, row=3, column=1)
        prop(completion, "toolTip", "string", "到位即完成：PLC 确认到位后结束本步；到位后等待：到位后再等待指定时间。")
        for title in COMPLETION_OPTIONS:
            prop(ET.SubElement(completion, "item"), "text", "string", title)
        combo = widget(form, "QComboBox", "Step_Action" + suffix, row=0, column=1)
        for title, *_ in EDITABLE_ACTIONS.values():
            prop(ET.SubElement(combo, "item"), "text", "string", title)
        spin(form, "Step_Target" + suffix, Z_TARGET_MIN, Z_TARGET_MAX, row=1, column=1)
        spin(form, "Step_Speed" + suffix, 0, 1e6, row=2, column=1)
        spin(form, "Step_Dwell" + suffix, 0, 3600, suffix=" s", decimals=3, row=4, column=1)
        widget(form, "QCheckBox", "Step_Sample" + suffix, "采集力值", row=5, column=1)
        note = widget(form, "QLineEdit", "Step_Note" + suffix, row=6, column=1)
        prop(note, "maxLength", "number", 200)
        help_label = widget(form, "QLabel", "Step_Help" + suffix,
                            "Z 轴方向按实际标定；参数请按实际工艺配置。", row=7, column=0, colspan=2)
        prop(help_label, "wordWrap", "bool", "true")
        widget(form, "QLabel", "Step_Force_Target_Label" + suffix,
               "测力轴目标位置", row=8, column=0)
        spin(form, "Step_Force_Target" + suffix, -1e6, 1e6, 0, " °", row=8, column=1)
        widget(form, "QLabel", "Step_Force_Speed_Label" + suffix,
               "测力轴速度", row=9, column=0)
        spin(form, "Step_Force_Speed" + suffix, 0, 1e6, 15, " °/s", row=9, column=1)
        execution = layout(body, "QHBoxLayout", "Motion_Toolbar" + suffix)
        for key, text in (("Run_Step", "点动（单步）"), ("Run_Flow", "连动（全流程）"), ("Stop_Motion", "停止工位")):
            control = button(execution, key + suffix, text)
            prop(control, "enabled", "bool", "true" if station == 1 else "false")
            prop(control, "autoRepeat", "bool", "false")
            if key == "Run_Step":
                prop(control, "toolTip", "string", "执行选中步骤，成功后选中下一步；最后一步完成后回到第一步，等待再次点击。")
            elif key == "Run_Flow":
                prop(control, "toolTip", "string", "从第一步开始，按顺序执行整个流程。")
        status_row = layout(body, "QHBoxLayout", "Status_Layout" + suffix)
        motion_status = widget(status_row, "QLabel", "Motion_Status" + suffix,
                              "工位 1 · 已配置 K0 / K1 / K2；点击执行将驱动设备" if station == 1 else "未配置 PLC 轴映射 · 仅可编辑执行步骤")
        prop(motion_status, "wordWrap", "bool", "true")
        status = widget(status_row, "QLabel", "Recipe_Status" + suffix, "已载入 4 个基础执行步骤 · 可修改后保存")
        prop(status, "wordWrap", "bool", "true")
        if station == 1:
            plc_status = widget(body, 'QLabel', 'PLC_Status_1', 'PLC 状态：尚未读取，执行或采样时刷新')
            prop(plc_status, 'wordWrap', 'bool', 'true')
            size(plc_status, 'minimumSize', 0, 40)
            size(plc_status, 'maximumSize', 16777215, 40)
        note = widget(main, "QLabel", "Settings_Mode" + suffix,
                      "点动：每次执行一个步骤；连动：从第一步执行完整流程。停止工位为软件减速停止。"
                      if station == 1 else "本工位尚未配置 PLC 轴映射，可独立编辑、导入和保存执行步骤。")
        prop(note, "wordWrap", "bool", "true")
    path = ROOT / "GUI_Files" / "XXY_UI.ui"
    source = path.read_text(encoding="utf-8")
    match = re.search(r'(?m)^( *)<widget class="QWidget" name="(?:Setting_Page|Station_Page_1)">', source)
    start = match.start()
    end = re.search(r'(?m)^ *<widget class="QWidget" name="Author_Page">', source[start:]).start() + start
    indent = match.group(1)
    replacement = ""
    for page in pages:
        ET.indent(page, space=" ", level=len(indent))
        replacement += indent + ET.tostring(page, encoding="unicode").rstrip() + "\n"
    source = source[:start] + replacement + source[end:]
    tree = ET.fromstring(source)
    names = [node.get("name") for node in tree.iter("widget")]
    assert len(names) == len(set(names)), "Duplicate Designer widget names"
    path.write_text(source, encoding="utf-8")


if __name__ == "__main__":
    build()
