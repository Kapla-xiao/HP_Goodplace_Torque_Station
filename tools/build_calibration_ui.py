"""Install station calibration entries; the wizard lives in Calibration_Dialog.py."""
import re
import xml.etree.ElementTree as ET

from tools.build_settings_ui import ROOT, button, layout, prop, widget


def install():
    path = ROOT / "GUI_Files" / "XXY_UI.ui"
    source = path.read_text(encoding="utf-8")
    for station in (1, 2, 3):
        match = re.search(rf'(?m)^( *)<widget class="QWidget" name="Station_Page_{station}">', source)
        start = match.start()
        next_name = f"Station_Page_{station + 1}" if station < 3 else "Author_Page"
        end = re.search(rf'(?m)^ *<widget class="QWidget" name="{next_name}">', source[start:]).start() + start
        page = ET.fromstring(source[start:end])
        suffix = "" if station == 1 else f"_{station}"
        if page.find(f'.//widget[@name="Calibration_Open{suffix}"]') is None:
            main = page.find(f'layout[@name="Settings_Layout_{station}"]')
            row = layout(main, "QHBoxLayout", "Calibration_Entry_Layout" + suffix)
            hint = widget(row, "QLabel", "Calibration_Entry_Hint" + suffix,
                          "变送器标定 · 点击后工位 1 的 Z 轴先移动到 -2400，到位后进入分步标定")
            prop(hint, "wordWrap", "bool", "true")
            entry = button(row, "Calibration_Open" + suffix, "标定")
            prop(entry, "toolTip", "string", "工位 1 的 Z 轴先移动到 -2400，到位后标定当前工位变送器")
            item = next(item for item in main.findall('item') if row in list(item))
            main.remove(item)
            main.insert(2, item)
        indent = match.group(1)
        ET.indent(page, space=" ", level=len(indent))
        source = source[:start] + indent + ET.tostring(page, encoding="unicode").rstrip() + '\n' + source[end:]
    root = ET.fromstring(source)
    names = [node.get("name") for node in root.iter("widget")]
    assert len(names) == len(set(names))
    path.write_text(source, encoding="utf-8")


if __name__ == "__main__":
    install()
