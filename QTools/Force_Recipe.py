"""Offline force-test recipes. No PLC writes or motion execution live here."""

from copy import deepcopy
import json
import math
import os
from pathlib import Path
import tempfile

AUTO_TIGHTEN_ACTION = "auto_tighten"
POINT_FORCE_MIN = 35.0
AUTO_TIGHTEN_HELP = (
    "自动测力拧螺母：测力轴以 15°/s 往返扫描，顺时针有效范围 -38°～-72°，逆时针有效范围 -52°～-18°；"
    "初始从 -38° 开始；逆时针 -72°→-52°、后续顺时针 -18°→-38° 均为空行程，"
    "到达 -52°（逆时针）或 -38°（顺时针）才开始判定采样，其余范围的力值仍绘图、不计入分组；"
    "换向或离开有效范围时清空残组。力值按绝对值判断，目标下限和上限在本工位 Setting 中设置并随执行步骤保存。"
    "顺时针和逆时针平面力均可触发螺母调整；平面力是否达标仅以逆时针方向为准，最终还须验证过点力。"
    "平面力每 20 点一组，组内每点都在组均值 ±4 kgf·cm 内才有效，两个方向有效组均立即按均值转螺母，测力轴不停："
    "完整力值用蓝色曲线显示，参与采样与判定的应用点用橙色标出。"
    "低于下限时按力值 ≤10、≤15、≤20、>20 分别正转 20°、10°、5°、2°；"
    "高于上限时，力值 ≤30 反转 2°、>30 反转 10°，速度 360°/s；螺母转动期间的点不计入分组。"
    "上述螺母调整角度均为有效角度；与最近运动方向相反时额外补偿 8° 空行程，"
    "顺时针转逆时针、逆时针转顺时针均适用，同方向连续调整不补偿；首次方向沿用当前流程记录，默认顺时针。"
    "逆时针连续 5 组、每组 20 点通过稳定性检查且均值绝对值均在设置范围内即停止，完成平面力调整；"
    "逆时针不合格组或任一方向螺母调整均清零连续组数，换向只清空残组，逆时针完整达标组可跨趟累计；顺时针组不计入达标组数；"
    "每件自动测力限时 45 秒，超时标记零件异常，确认停止后继续后续步骤；运动故障仍中止流程，可随时停止。"
    "最后一个测力步骤结束后、卸力前，测力轴先定位到 -18°，再以 15°/s 扫描至 -8° 验证过点力；"
    "在 -18°～-8°（含边界）内至少一个力值严格大于本工位设置的过点力下限才通过；"
    "旧配方未设置时下限为 35 kgf·cm，不取绝对值，等于下限或无有效点均判零件不合格。"
    "验证后，螺母轴以 360°/s 按最近一次螺母调整的反方向转 2° 卸力："
    "之前顺时针拧紧则逆时针松 2°，之前逆时针松开则顺时针紧 2°；到位后才执行退轴、抬升。"
    "卸力同样补偿换向空行程，即轴总行程为 8° 空行程加 2° 有效卸力，共 10°。"
    "本流程未调整过螺母时，默认按拧紧方向的反方向（逆时针）卸力。"
)


# Axis roles are taken from PLC/车间测力机.xdp, not from the PDO planning document.
# The project contains only K0/K1/K2; these are NOT three station address sets.
# regcomment.xmd: M1100=螺母轴使能, M1200=Z轴使能, M1300=扭矩轴使能.
# ladnodes_instlist.xmd: M410 -> A_MOVEA HD2600 HD2650 M2700 K0;
# M420 -> A_MOVEA HD2800 D2850 M2900 K1 (D2850 is as written in the source);
# M430 -> A_MOVEA HD3000 HD3050 M3100 K2. QThread/PLC_Motion_Thread.py executes
# these blocks for station 1. Force sampling / limits are host recipe logic,
# not existing PLC sequence instructions. Home entries correspond to return-to-zero
# A_MOVEA branches M330/M340/M350, not a new physical homing procedure.
EDITABLE_ACTIONS = {
    "z_move": ("Z 轴升降", "", "", True),
    "nut_rotate": ("螺母轴旋转", "°", "°/s", True),
    "force_rotate": ("测力轴旋转", "°", "°/s", True),
    "dual_rotate": ("双轴同步旋转", "°", "°/s", True),
    AUTO_TIGHTEN_ACTION: ("自动测力拧螺丝", "", "", False),
}
# Keep saved legacy steps readable without changing their execution semantics.
ACTIONS = {
    **EDITABLE_ACTIONS,
    "z_home": ("Z 轴回零", "", "", False),
    "nut_home": ("螺母轴回零", "", "", False),
    "force_home": ("测力轴回零", "", "", False),
    "zero": ("力值软件归零", "", "", False),
    "sample": ("静态测力采样", "", "", False),
    "wait": ("等待稳定", "", "", False),
}
LEGACY_FORCE_FIELDS = ("force_unit", "force_scale", "force_min", "force_max")
COMPLETION_OPTIONS = ("到位即完成", "到位后等待")
MAX_STEPS = 200
# PLC/车间测力机.xdp: Z positioning HD2804 and return-to-zero HD2204.
Z_DEFAULT_SPEED = 2000.0
Z_TARGET_MIN = -3200.0
Z_TARGET_MAX = 0.0
RECIPE_DIR = Path(__file__).resolve().parent.parent / "Parameter" / "Force_Recipes"


def make_step(action="wait", target=0.0, speed=0.0, dwell=1.0, sample=False, note=""):
    return dict(action=action, target=target, speed=speed, dwell=dwell,
                sample=sample, note=note)


def completion_label(step):
    if step["action"] == AUTO_TIGHTEN_ACTION:
        return "自动调节至目标"
    if ACTIONS[step["action"]][3]:
        return COMPLETION_OPTIONS[int(step["dwell"] > 0)]
    return "持续采样" if step["action"] == "sample" else "顺序执行"


def default_recipe(station):
    """Basic four-step sequence, used only when no saved configuration exists."""
    return {
        "version": 1, "station": station, "name": f"工位 {station} 基础执行步骤",
        "steps": [
            make_step("z_move", -1500, Z_DEFAULT_SPEED, 0, note="Z 轴下降"),
            make_step("force_rotate", 180, 30, 0, note="测力轴旋转 180°"),
            make_step("force_rotate", 0, 30, 0, note="测力轴回 0"),
            make_step("z_move", 0, Z_DEFAULT_SPEED, 0, note="Z 轴回 0"),
        ],
    }


def validate_recipe(recipe):
    """Validate before replacing in-memory data or any saved recipe."""
    if not isinstance(recipe, dict):
        raise ValueError("执行步骤必须是 JSON 对象。")
    if type(recipe.get("version")) is not int or recipe["version"] != 1:
        raise ValueError("不支持的执行步骤版本。")
    if type(recipe.get("station")) is not int or recipe["station"] not in (1, 2, 3):
        raise ValueError("工位编号必须为 1、2 或 3。")
    if not isinstance(recipe.get("name"), str) or not 1 <= len(recipe["name"].strip()) <= 80:
        raise ValueError("执行步骤名称不能为空，且不能超过 80 个字符。")

    def number(value, label, lower, upper):
        if type(value) not in (int, float) or not math.isfinite(value) or not lower <= value <= upper:
            raise ValueError(f"{label}必须是 {lower:g}～{upper:g} 范围内的有限数值。")

    number(recipe.get("torque_min", 24.0), "力值判定下限", 0, 1e6)
    number(recipe.get("torque_max", 28.0), "力值判定上限", 0, 1e6)
    number(recipe.get("tickpoint_torque_min", POINT_FORCE_MIN), "过点力判定下限", 0, 1e6)
    if recipe.get("torque_min", 24.0) >= recipe.get("torque_max", 28.0):
        raise ValueError("力值判定下限必须小于上限。")

    steps = recipe.get("steps")
    if not isinstance(steps, list) or not 1 <= len(steps) <= MAX_STEPS:
        raise ValueError(f"流程应包含 1～{MAX_STEPS} 个步骤。")
    for index, step in enumerate(steps, 1):
        label = f"第 {index} 步："
        if not isinstance(step, dict) or not isinstance(step.get("action"), str) or step["action"] not in ACTIONS:
            raise ValueError(label + "未知动作。")
        if step["action"] == "z_move":
            number(step.get("target"), label + "Z 轴目标位置", Z_TARGET_MIN, Z_TARGET_MAX)
        else:
            number(step.get("target"), label + "目标位置", -1e6, 1e6)
        number(step.get("speed"), label + "速度", 0, 1e6)
        number(step.get("dwell"), label + "等待 / 采样时间", 0, 3600)
        if type(step.get("sample")) is not bool:
            raise ValueError(label + "采样标志必须为布尔值。")
        if not isinstance(step.get("note"), str) or len(step["note"]) > 200:
            raise ValueError(label + "备注最多 200 个字符。")
        if ACTIONS[step["action"]][3] and step["speed"] <= 0:
            raise ValueError(label + "定位速度必须大于 0。")
        if step["action"] == "dual_rotate":
            number(step.get("force_target"), label + "测力轴目标位置", -1e6, 1e6)
            number(step.get("force_speed"), label + "测力轴速度", 1e-12, 1e6)
        if step["action"] in ("sample", "wait") and step["dwell"] <= 0:
            raise ValueError(label + "采样 / 等待时间必须大于 0。")
        if step["action"] == "sample" and not step["sample"]:
            raise ValueError(label + "静态测力必须启用采样。")
        if step["action"] not in ("z_move", "nut_rotate", "force_rotate", "dual_rotate", "sample", "wait") and step["sample"]:
            raise ValueError(label + "回零和清零步骤不支持同时采样。")
    return recipe


def read_recipe(path):
    path = Path(path)
    if path.stat().st_size > 1_000_000:
        raise ValueError("执行步骤文件过大。")
    recipe = validate_recipe(json.loads(path.read_text(encoding="utf-8-sig")))
    return {key: value for key, value in recipe.items() if key not in LEGACY_FORCE_FIELDS}


def write_recipe(path, recipe):
    validate_recipe(recipe)
    recipe = {key: value for key, value in recipe.items() if key not in LEGACY_FORCE_FIELDS}
    path = Path(path)
    path.parent.mkdir(parents=True, exist_ok=True)
    temporary = None
    try:
        with tempfile.NamedTemporaryFile(mode="w", encoding="utf-8", dir=path.parent,
                                         prefix=path.name + ".", suffix=".tmp", delete=False) as stream:
            temporary = Path(stream.name)
            json.dump(recipe, stream, ensure_ascii=False, indent=2, allow_nan=False)
            stream.write("\n")
            stream.flush()
            os.fsync(stream.fileno())
        os.replace(temporary, path)
    finally:
        if temporary is not None and temporary.exists():
            temporary.unlink()


class Recipe_Controller:
    """Bind Designer controls to three independent, locally stored recipes."""

    def __init__(self, window, directory=RECIPE_DIR):
        self.window = window
        self.directory = Path(directory)
        self.recipes = {}
        self.dirty = set()
        self.locked = set()
        self.loading = False
        self.status_messages = {}
        self.widgets = {
            1: {
                "Delete_Step": window.Delete_Step_1,
                "Duplicate_Step": window.Duplicate_Step_1,
                "Move_Down": window.Move_Down_1,
                "Move_Up": window.Move_Up_1,
                "Recipe_Table": window.Recipe_Table_1,
                "Station_Page": window.Station_Page_1,
                "Step_Action": window.Step_Action_1,
                "Step_Completion": window.Step_Completion_1,
                "Step_Dwell": window.Step_Dwell_1,
                "Step_Note": window.Step_Note_1,
                "Step_Sample": window.Step_Sample_1,
                "Step_Speed": window.Step_Speed_1,
                "Step_Speed_Label": window.Step_Speed_Label_1,
                "Step_Target": window.Step_Target_1,
                "Step_Target_Label": window.Step_Target_Label_1,
                "Step_Force_Speed": window.Step_Force_Speed_1,
                "Step_Force_Speed_Label": window.Step_Force_Speed_Label_1,
                "Step_Force_Target": window.Step_Force_Target_1,
                "Step_Force_Target_Label": window.Step_Force_Target_Label_1,
            },
            2: {
                "Delete_Step": window.Delete_Step_2,
                "Duplicate_Step": window.Duplicate_Step_2,
                "Move_Down": window.Move_Down_2,
                "Move_Up": window.Move_Up_2,
                "Recipe_Table": window.Recipe_Table_2,
                "Station_Page": window.Station_Page_2,
                "Step_Action": window.Step_Action_2,
                "Step_Completion": window.Step_Completion_2,
                "Step_Dwell": window.Step_Dwell_2,
                "Step_Note": window.Step_Note_2,
                "Step_Sample": window.Step_Sample_2,
                "Step_Speed": window.Step_Speed_2,
                "Step_Speed_Label": window.Step_Speed_Label_2,
                "Step_Target": window.Step_Target_2,
                "Step_Target_Label": window.Step_Target_Label_2,
                "Step_Force_Speed": window.Step_Force_Speed_2,
                "Step_Force_Speed_Label": window.Step_Force_Speed_Label_2,
                "Step_Force_Target": window.Step_Force_Target_2,
                "Step_Force_Target_Label": window.Step_Force_Target_Label_2,
            },
            3: {
                "Delete_Step": window.Delete_Step_3,
                "Duplicate_Step": window.Duplicate_Step_3,
                "Move_Down": window.Move_Down_3,
                "Move_Up": window.Move_Up_3,
                "Recipe_Table": window.Recipe_Table_3,
                "Station_Page": window.Station_Page_3,
                "Step_Action": window.Step_Action_3,
                "Step_Completion": window.Step_Completion_3,
                "Step_Dwell": window.Step_Dwell_3,
                "Step_Note": window.Step_Note_3,
                "Step_Sample": window.Step_Sample_3,
                "Step_Speed": window.Step_Speed_3,
                "Step_Speed_Label": window.Step_Speed_Label_3,
                "Step_Target": window.Step_Target_3,
                "Step_Target_Label": window.Step_Target_Label_3,
                "Step_Force_Speed": window.Step_Force_Speed_3,
                "Step_Force_Speed_Label": window.Step_Force_Speed_Label_3,
                "Step_Force_Target": window.Step_Force_Target_3,
                "Step_Force_Target_Label": window.Step_Force_Target_Label_3,
            },
        }
        for station in (1, 2, 3):
            self.widgets[station]["Torque_Min"] = getattr(window, f"Torque_Min_{station}")
            self.widgets[station]["Torque_Max"] = getattr(window, f"Torque_Max_{station}")
            self.widgets[station]["Tickpoint_Torque_Min"] = getattr(window, f"Tickpoint_Torque_Min_{station}")
        self.load_station(1)
        self.load_station(2)
        self.load_station(3)

    def load_station(self, station):
        recipe = default_recipe(station)
        error = None
        path = self.path(station)
        if path.exists():
            try:
                recipe = deepcopy(read_recipe(path))
                if recipe["station"] != station:
                    raise ValueError("保存文件的工位编号不匹配。")
            except (OSError, ValueError) as exc:
                recipe = default_recipe(station)
                error = str(exc)
        self.recipes[station] = recipe
        action = self.widget("Step_Action", station)
        action.clear()
        for key, (title, *_) in EDITABLE_ACTIONS.items():
            action.addItem(title, key)
        completion = self.widget("Step_Completion", station)
        completion.clear()
        completion.addItems(COMPLETION_OPTIONS)
        self.refresh(station)
        if error or not path.exists():
            self.dirty.add(station)
        self.status(station, "加载失败，请重新配置：" + error if error else
                    ("已加载本工位执行步骤" if path.exists() else "已载入 4 个基础执行步骤 · 可修改后保存"))

    def widget(self, name, station):
        return self.widgets[station][name]

    def path(self, station):
        return self.directory / f"station_{station}.json"

    def status(self, station, text):
        previous = self.status_messages.get(station)
        self.status_messages[station] = text
        getattr(self.window, f"Save_Recipe_{station}").setToolTip(text)
        title = f"工位 {station} · 测力流程配置" + (" • 未保存" if station in self.dirty else "")
        getattr(self.window, f"Settings_Title_{station}").setText(title)
        getattr(self.window, f"Button_Workstation_{station}").setToolTip(title)
        if text != previous and text != "有未保存的更改":
            log = self.window.plot_logs[station]
            if text.startswith(("保存失败", "加载失败", "导入失败", "导出失败", "校验失败")):
                log.error(text)
            else:
                log.info(text)

    def changed(self, station):
        self.dirty.add(station)
        self.status(station, "有未保存的更改")

    def refresh_limits(self, station):
        from PySide6.QtCore import QSignalBlocker
        for field, key, default in (("Torque_Min", "torque_min", 24.0), ("Torque_Max", "torque_max", 28.0),
                                    ("Tickpoint_Torque_Min", "tickpoint_torque_min", POINT_FORCE_MIN)):
            control = self.widget(field, station)
            with QSignalBlocker(control):
                control.setValue(self.recipes[station].get(key, default))

    def update_limits(self, station):
        if self.loading or station in self.locked:
            return
        self.recipes[station]["torque_min"] = self.widget("Torque_Min", station).value()
        self.recipes[station]["torque_max"] = self.widget("Torque_Max", station).value()
        self.recipes[station]["tickpoint_torque_min"] = self.widget("Tickpoint_Torque_Min", station).value()
        self.changed(station)

    def refresh(self, station, selected=0):
        from PySide6.QtWidgets import QTableWidgetItem
        self.loading = True
        try:
            recipe = self.recipes[station]
            self.refresh_limits(station)
            table = self.widget("Recipe_Table", station)
            table.setRowCount(len(recipe["steps"]))
            for row, step in enumerate(recipe["steps"]):
                title, unit, velocity_unit, motion = ACTIONS[step["action"]]
                if step["action"] == "dual_rotate":
                    target_text = (f'螺母轴 {step["target"]:g}° / 测力轴 '
                                   f'{step["force_target"]:g}°')
                    speed_text = (f'螺母轴 {step["speed"]:g}°/s / 测力轴 '
                                  f'{step["force_speed"]:g}°/s')
                else:
                    target_text = f'{step["target"]:g} {unit}'.rstrip() if motion else "—"
                    speed_text = f'{step["speed"]:g} {velocity_unit}'.rstrip() if motion else "—"
                values = (str(row + 1), title, target_text, speed_text,
                          f'{step["dwell"]:g} s', "开启" if step["sample"] else "—",
                          completion_label(step), step["note"])
                for column, value in enumerate(values):
                    item = QTableWidgetItem(value)
                    table.setItem(row, column, item)
            table.selectRow(max(0, min(selected, table.rowCount() - 1)))
        finally:
            self.loading = False
        self.select_step(station)

    def select_step(self, station):
        if self.loading:
            return
        row = self.widget("Recipe_Table", station).currentRow()
        steps = self.recipes[station]["steps"]
        valid = station not in self.locked and 0 <= row < len(steps)
        for name in ("Step_Action", "Step_Target", "Step_Speed", "Step_Completion", "Step_Dwell",
                     "Step_Sample", "Step_Note", "Step_Force_Target", "Step_Force_Speed"):
            self.widget(name, station).setEnabled(valid)
        self.widget("Delete_Step", station).setEnabled(valid)
        self.widget("Duplicate_Step", station).setEnabled(valid)
        self.widget("Move_Up", station).setEnabled(valid and row > 0)
        self.widget("Move_Down", station).setEnabled(valid and row < len(steps) - 1)
        if not valid:
            return
        self.loading = True
        try:
            step = steps[row]
            action = self.widget("Step_Action", station)
            action.setPlaceholderText(ACTIONS[step["action"]][0])
            action.setCurrentIndex(action.findData(step["action"]))
            title, unit, speed_unit, motion = ACTIONS[step["action"]]
            dual = step["action"] == "dual_rotate"
            completion = self.widget("Step_Completion", station)
            completion.setEnabled(motion)
            completion.setPlaceholderText(completion_label(step))
            completion.setCurrentIndex(int(step["dwell"] > 0) if motion else -1)
            self.widget("Step_Dwell", station).setMinimum(0.001 if motion and step["dwell"] > 0 else 0)
            target = self.widget("Step_Target", station)
            limits = (Z_TARGET_MIN, Z_TARGET_MAX) if step["action"] == "z_move" else (-1e6, 1e6)
            target.setRange(*limits)
            target.setValue(step["target"])
            self.widget("Step_Speed", station).setValue(step["speed"])
            self.widget("Step_Target_Label", station).setText("螺母轴目标位置" if dual else "目标位置")
            self.widget("Step_Speed_Label", station).setText("螺母轴速度" if dual else "定位速度")
            force_target = self.widget("Step_Force_Target", station)
            force_speed = self.widget("Step_Force_Speed", station)
            force_target.setValue(step.get("force_target", 0.0))
            force_speed.setValue(step.get("force_speed", 15.0))
            force_target.setVisible(dual)
            force_speed.setVisible(dual)
            self.widget("Step_Force_Target_Label", station).setVisible(dual)
            self.widget("Step_Force_Speed_Label", station).setVisible(dual)
            self.widget("Step_Dwell", station).setValue(step["dwell"])
            self.widget("Step_Sample", station).setChecked(step["sample"])
            self.widget("Step_Note", station).setText(step["note"])
            self.widget("Step_Target", station).setSuffix(" " + unit if unit else "")
            self.widget("Step_Speed", station).setSuffix(" " + speed_unit if speed_unit else "")
            force_target.setSuffix(" °")
            force_speed.setSuffix(" °/s")
            self.widget("Step_Target", station).setEnabled(motion)
            self.widget("Step_Speed", station).setEnabled(motion)
            force_target.setEnabled(dual)
            force_speed.setEnabled(dual)
            self.widget("Step_Dwell", station).setEnabled(
                step["dwell"] > 0 if motion else step["action"] != AUTO_TIGHTEN_ACTION)
            self.widget("Step_Sample", station).setEnabled(motion or step["action"] == "wait")
            if step["action"] == AUTO_TIGHTEN_ACTION:
                help_text = AUTO_TIGHTEN_HELP
            elif dual:
                help_text = "螺母轴与测力轴在同一步启动，分别按各自目标角度和速度运行；任一轴故障或超时会停止流程。"
            elif step["action"] == "z_move":
                help_text = (f"Z 轴目标范围：{Z_TARGET_MIN:g}～{Z_TARGET_MAX:g}。工程参考速度为 {Z_DEFAULT_SPEED:g}；"
                             "从 0 到 −1500，速度 5 至少需 300 秒。")
            else:
                help_text = "轴方向按实际标定；示例参数需调整。"
            self.widget("Step_Action", station).setToolTip(help_text)
        finally:
            self.loading = False

    def edit_step(self, station):
        if self.loading or station in self.locked:
            return
        row = self.widget("Recipe_Table", station).currentRow()
        if row < 0:
            return
        # A legacy step uses placeholder text until the user chooses a supported action.
        action = (self.widget("Step_Action", station).currentData()
                  or self.recipes[station]["steps"][row]["action"])
        motion = ACTIONS[action][3]
        step = make_step(action, self.widget("Step_Target", station).value() if motion else 0,
                         self.widget("Step_Speed", station).value() if motion else 0,
                         self.widget("Step_Dwell", station).value(),
                         self.widget("Step_Sample", station).isChecked(),
                         self.widget("Step_Note", station).text())
        if action == "dual_rotate":
            step["force_target"] = self.widget("Step_Force_Target", station).value()
            step["force_speed"] = self.widget("Step_Force_Speed", station).value()
        if action != self.recipes[station]["steps"][row]["action"]:
            if action == "z_move":
                step["target"] = max(Z_TARGET_MIN, min(Z_TARGET_MAX, step["target"]))
            if motion and step["speed"] == 0:
                step["speed"] = Z_DEFAULT_SPEED if action == "z_move" else 30
            if action == "dual_rotate" and step["force_speed"] == 0:
                step["force_speed"] = 15
            if action in ("wait", "sample") and step["dwell"] == 0:
                step["dwell"] = 1
        step["sample"] = True if action == "sample" else (step["sample"] if motion or action == "wait" else False)
        if action == AUTO_TIGHTEN_ACTION:
            step["dwell"] = 0
        self.recipes[station]["steps"][row] = step
        # Update the table without resetting focused editor fields/cursor.
        editor = self.widget("Step_Note", station)
        position = editor.cursorPosition()
        self.refresh(station, row)
        editor.setCursorPosition(position)
        self.changed(station)

    def edit_completion(self, station):
        if self.loading or station in self.locked:
            return
        row = self.widget("Recipe_Table", station).currentRow()
        if row < 0:
            return
        step = self.recipes[station]["steps"][row]
        if not ACTIONS[step["action"]][3]:
            return
        # Persist the choice using the existing dwell value so old files keep
        # their timing: zero means no wait; a positive value means wait after Done.
        if self.widget("Step_Completion", station).currentIndex() == 1:
            step["dwell"] = step["dwell"] if step["dwell"] > 0 else 1.0
        else:
            step["dwell"] = 0.0
        self.refresh(station, row)
        self.changed(station)


    def add_step(self, station):
        steps = self.recipes[station]["steps"]
        if len(steps) >= MAX_STEPS:
            self.status(station, f"最多添加 {MAX_STEPS} 步")
            return
        row = self.widget("Recipe_Table", station).currentRow() + 1
        steps.insert(row, make_step("z_move", speed=Z_DEFAULT_SPEED, dwell=0))
        self.refresh(station, row)
        self.changed(station)

    def duplicate_step(self, station):
        row = self.widget("Recipe_Table", station).currentRow()
        steps = self.recipes[station]["steps"]
        if row < 0 or len(steps) >= MAX_STEPS:
            return
        steps.insert(row + 1, deepcopy(steps[row]))
        self.refresh(station, row + 1)
        self.changed(station)

    def delete_step(self, station):
        row = self.widget("Recipe_Table", station).currentRow()
        if row >= 0:
            del self.recipes[station]["steps"][row]
            self.refresh(station, row)
            self.changed(station)

    def move_step(self, station, offset):
        row = self.widget("Recipe_Table", station).currentRow()
        steps = self.recipes[station]["steps"]
        if 0 <= row < len(steps) and 0 <= row + offset < len(steps):
            steps[row], steps[row + offset] = steps[row + offset], steps[row]
            self.refresh(station, row + offset)
            self.changed(station)

    def confirm_replace(self, station):
        from PySide6.QtWidgets import QMessageBox
        return station not in self.dirty or QMessageBox.question(
            self.window, "未保存的更改", f"替换工位 {station} 当前未保存的执行步骤？",
            QMessageBox.StandardButton.Yes | QMessageBox.StandardButton.No,
            QMessageBox.StandardButton.No) == QMessageBox.StandardButton.Yes

    def check(self, station):
        try:
            validate_recipe(self.recipes[station])
        except ValueError as exc:
            self.status(station, "校验失败：" + str(exc))
            return False
        return True

    def save(self, station):
        if not self.check(station):
            return False
        try:
            write_recipe(self.path(station), self.recipes[station])
        except (OSError, ValueError) as exc:
            self.status(station, "保存失败：" + str(exc))
            return False
        self.dirty.discard(station)
        self.status(station, f"已保存 · {self.path(station).name}")
        return True

    def import_recipe(self, station):
        from PySide6.QtWidgets import QFileDialog
        path, _ = QFileDialog.getOpenFileName(self.window, "导入到当前工位", str(self.directory), "执行步骤 (*.json)")
        if not path:
            return
        try:
            recipe = deepcopy(read_recipe(path))
        except (OSError, ValueError) as exc:
            self.status(station, "导入失败：" + str(exc))
            return
        if self.confirm_replace(station):
            recipe["station"] = station
            self.recipes[station] = recipe
            self.refresh(station)
            self.changed(station)

    def export_recipe(self, station):
        from PySide6.QtWidgets import QFileDialog
        if not self.check(station):
            return
        path, _ = QFileDialog.getSaveFileName(self.window, "导出执行步骤", str(self.path(station)), "执行步骤 (*.json)")
        if not path:
            return
        if not Path(path).suffix:
            path += ".json"
        try:
            write_recipe(path, self.recipes[station])
        except (OSError, ValueError) as exc:
            self.status(station, "导出失败：" + str(exc))
            return
        self.status(station, "已导出 · " + Path(path).name)
