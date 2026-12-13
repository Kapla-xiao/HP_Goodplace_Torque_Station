"""单个工位执行步骤表格的操作：加载、添加、复制、删除、上移、下移、保存、导入、导出。

步骤数据存放在 Recipe_Controller.recipes[station]，右侧编辑区和运动执行读取的是同一份数据。
"""

from copy import deepcopy
from pathlib import Path

from PySide6.QtCore import QSignalBlocker
from PySide6.QtWidgets import QFileDialog, QTableWidgetItem

from QTools.Force_Recipe import (ACTIONS, MAX_STEPS, Z_DEFAULT_SPEED, completion_label,
                                 make_step, read_recipe, write_recipe)


class Recipe_Table:
    def __init__(self, controller, station, path, table):
        self.controller = controller
        self.station = station
        self.path = Path(path)
        self.table = table

    @property
    def recipe(self):
        return self.controller.recipes[self.station]

    @property
    def steps(self):
        return self.recipe["steps"]

    def load(self):
        if not self.path.exists():
            self.show_recipe(0)
            self.controller.dirty.add(self.station)
            self.controller.status(self.station, "未找到执行步骤文件 · 可修改后保存")
            return
        try:
            recipe = read_recipe(self.path)
            if recipe["station"] != self.station:
                raise ValueError("保存文件的工位编号不匹配。")
        except (OSError, ValueError) as exc:
            self.show_recipe(0)
            self.controller.dirty.add(self.station)
            self.controller.status(self.station, "加载失败，请重新配置：" + str(exc))
            return
        self.controller.recipes[self.station] = recipe
        self.show_recipe(0)
        self.controller.dirty.discard(self.station)
        self.controller.status(self.station, f"已加载 · {self.path.name}")

    def show_recipe(self, selected=None):
        """Redisplay the saved limits and steps without changing recipe data."""
        self.controller.refresh_limits(self.station)
        self.draw(self.table.currentRow() if selected is None else selected)

    def draw(self, selected=0):
        steps = self.steps
        with QSignalBlocker(self.table):
            self.table.setRowCount(len(steps))
            for row, step in enumerate(steps):
                title, unit, speed_unit, motion = ACTIONS[step["action"]]
                if step["action"] == "dual_rotate":
                    target_text = (f'螺母轴 {step["target"]:g}° / 测力轴 '
                                   f'{step["force_target"]:g}°')
                    speed_text = (f'螺母轴 {step["speed"]:g}°/s / 测力轴 '
                                  f'{step["force_speed"]:g}°/s')
                else:
                    target_text = f'{step["target"]:g} {unit}'.rstrip() if motion else "—"
                    speed_text = f'{step["speed"]:g} {speed_unit}'.rstrip() if motion else "—"
                values = (
                    str(row + 1), title,
                    target_text,
                    speed_text,
                    f'{step["dwell"]:g} s', "开启" if step["sample"] else "—",
                    completion_label(step), step["note"],
                )
                for column, value in enumerate(values):
                    self.table.setItem(row, column, QTableWidgetItem(value))
            if steps:
                self.table.selectRow(max(0, min(selected, len(steps) - 1)))
        # 表格信号被屏蔽，需要手动同步右侧编辑区和上移/下移/删除按钮状态。
        self.controller.select_step(self.station)

    def changed(self, selected):
        self.draw(selected)
        self.controller.changed(self.station)

    def add_step(self):
        if len(self.steps) >= MAX_STEPS:
            self.controller.status(self.station, f"最多添加 {MAX_STEPS} 步")
            return
        row = self.table.currentRow() + 1
        self.steps.insert(row, make_step("z_move", speed=Z_DEFAULT_SPEED, dwell=0))
        self.changed(row)

    def duplicate_step(self):
        row = self.table.currentRow()
        if row < 0 or len(self.steps) >= MAX_STEPS:
            return
        self.steps.insert(row + 1, deepcopy(self.steps[row]))
        self.changed(row + 1)

    def delete_step(self):
        row = self.table.currentRow()
        if row < 0:
            return
        del self.steps[row]
        self.changed(row)

    def move_up(self):
        row = self.table.currentRow()
        steps = self.steps
        if not (0 < row < len(steps)):
            return
        steps[row - 1], steps[row] = steps[row], steps[row - 1]
        self.changed(row - 1)

    def move_down(self):
        row = self.table.currentRow()
        steps = self.steps
        if not (0 <= row < len(steps) - 1):
            return
        steps[row], steps[row + 1] = steps[row + 1], steps[row]
        self.changed(row + 1)

    def save(self):
        if not self.controller.check(self.station):
            return False
        try:
            write_recipe(self.path, self.recipe)
        except (OSError, ValueError) as exc:
            self.controller.status(self.station, "保存失败：" + str(exc))
            return False
        self.controller.dirty.discard(self.station)
        self.controller.status(self.station, f"已保存 · {self.path.name}")
        return True

    def import_recipe(self):
        path, _ = QFileDialog.getOpenFileName(self.controller.window, "导入到当前工位",
                                              str(self.path.parent), "执行步骤 (*.json)")
        if not path:
            return
        try:
            recipe = deepcopy(read_recipe(path))
        except (OSError, ValueError) as exc:
            self.controller.status(self.station, "导入失败：" + str(exc))
            return
        if not self.controller.confirm_replace(self.station):
            return
        recipe["station"] = self.station
        self.controller.recipes[self.station] = recipe
        self.show_recipe(0)
        self.controller.changed(self.station)

    def export_recipe(self):
        if not self.controller.check(self.station):
            return
        path, _ = QFileDialog.getSaveFileName(self.controller.window, "导出执行步骤",
                                              str(self.path), "执行步骤 (*.json)")
        if not path:
            return
        if not Path(path).suffix:
            path += ".json"
        try:
            write_recipe(path, self.recipe)
        except (OSError, ValueError) as exc:
            self.controller.status(self.station, "导出失败：" + str(exc))
            return
        self.controller.status(self.station, "已导出 · " + Path(path).name)
