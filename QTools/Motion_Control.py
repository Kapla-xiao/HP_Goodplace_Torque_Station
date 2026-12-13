"""UI binding for the station 1 motor/recipe worker; no startup PLC writes."""
from copy import deepcopy
from functools import partial
import time
from PySide6.QtCore import QTimer

from QThread.PLC_Motion_Thread import AUTO_TIGHTEN_TIME_LIMIT, PLC_Motion_Thread
from QTools.Force_Recipe import AUTO_TIGHTEN_ACTION, make_step, Z_DEFAULT_SPEED
from PLC.PLC_Lib.Transmitter_SDO import TORQUE_UNIT, weight_to_torque


class Motion_Control:
    def __init__(self, window):
        self.window = window
        self.worker = None
        self.started_at = time.monotonic()
        self.unit = TORQUE_UNIT
        self.step_context = None
        self.single_row = None
        self.run_recipe = None
        self.run_success = False
        self.stop_requested = False
        self.result_text = ""
        self.calibration_done = None
        self.pending_plot_break = True
        self.latest_plc_status = None
        self.last_render = 0.0
        self.runtime_timer = QTimer(window)
        self.runtime_timer.setInterval(100)
        self.runtime_timer.timeout.connect(self.update_runtime)

    def update_plc_status(self, status):
        self.latest_plc_status = status
        label = self.window.State_And_Result_1
        if status is None:
            label.setToolTip("PLC 状态读取失败；请查看日志")
        else:
            label.setToolTip("最近状态 · " + status.summary())

    @property
    def busy(self):
        reset = getattr(self.window, 'reset_controller', None)
        return self.worker is not None or bool(reset and reset.busy)

    def status(self, text):
        self.window.State_And_Result_1.setToolTip(text)
        self.window.plot_log_1.info(text)

    def set_state(self, summary, detail):
        label = self.window.State_And_Result_1
        label.setText(summary)
        label.setToolTip(detail)

    def lock(self, busy):
        w = self.window
        reset = getattr(w, 'reset_controller', None)
        busy = busy or bool(reset and reset.busy)
        if busy:
            w.recipe_controller.locked.add(1)
        else:
            w.recipe_controller.locked.discard(1)
        w.Import_Recipe_1.setEnabled(not busy)
        w.Export_Recipe_1.setEnabled(not busy)
        w.Save_Recipe_1.setEnabled(not busy)
        w.Add_Step_1.setEnabled(not busy)
        w.Duplicate_Step_1.setEnabled(not busy)
        w.Delete_Step_1.setEnabled(not busy)
        w.Move_Up_1.setEnabled(not busy)
        w.Move_Down_1.setEnabled(not busy)
        w.Run_Flow_1.setEnabled(not busy)
        w.Start_1.setEnabled(not busy)
        w.Run_Step_1.setEnabled(not busy)
        w.Recipe_Table_1.setEnabled(not busy)
        w.Torque_Min_1.setEnabled(not busy)
        w.Torque_Max_1.setEnabled(not busy)
        w.Tickpoint_Torque_Min_1.setEnabled(not busy)
        w.recipe_controller.select_step(1)
        if reset is not None:
            reset.update_start_permission()

    def start(self, single=False):
        if self.busy:
            return
        w = self.window
        calibration = getattr(w, "calibration_controller", None)
        if calibration is not None and (calibration.busy or calibration.dialog.isVisible()):
            self.status("请先结束变送器标定流程，再执行运动。")
            return
        if not w.recipe_controller.check(1):
            return
        recipe = deepcopy(w.recipe_controller.recipes[1])
        full_recipe = deepcopy(recipe)
        continuing = False
        baseline = 0.0
        nut_direction = 1
        if single:
            row = w.Recipe_Table_1.currentRow()
            if row < 0:
                self.status("请先选中要执行的步骤。")
                return
            continuing = (self.step_context is not None
                          and self.step_context["recipe"] == full_recipe
                          and self.step_context["next_row"] == row)
            if continuing:
                baseline = self.step_context["baseline"]
                nut_direction = self.step_context["nut_direction"]
            recipe["steps"] = [recipe["steps"][row]]
            row_offset = row
        else:
            row_offset = 0
        if not continuing:
            self.started_at = time.monotonic()
            self.update_measurement_timer(0.0)
            w.Run_Time_1.setText("0.0 s")
            w.plot_1_data.clear()
            w.plot_1_times.clear()
            w.plot_1_breaks.clear()
            w.plot_1_used.clear()
            w.Plot_Canvas_1.set_series([])
        # 分次点动之间保留停顿；应用点的筛选不再截断完整曲线。
        self.pending_plot_break = True
        w.render_station_plot(1, self.unit)
        self.step_context = None
        self.single_row = row_offset if single else None
        self.run_recipe = full_recipe
        last_measurement = max((index for index, step in enumerate(full_recipe["steps"])
                                if step["sample"] or step["action"] == AUTO_TIGHTEN_ACTION), default=-1)
        self.launch(recipe, row_offset=row_offset, initial_baseline=baseline,
                    release_after_measurement=not single or row_offset == last_measurement,
                    initial_nut_direction=nut_direction)


    def move_calibration_z(self, target, done):
        """Move the configured physical Z axis (K1), independent of saved recipes."""
        if self.busy:
            raise RuntimeError("请先停止运动，再进行标定。")
        self.step_context = None
        self.single_row = None
        self.calibration_done = done
        self.calibration_target = target
        recipe = {"version": 1, "station": 1, "name": "标定 Z 轴定位",
                  "steps": [make_step("z_move", target, Z_DEFAULT_SPEED, 0)]}
        try:
            self.launch(recipe)
        except Exception:
            self.calibration_done = None
            self.worker = None
            self.lock(False)
            raise

    def launch(self, recipe, stop_only=False, row_offset=0, initial_baseline=0.0,
               release_after_measurement=True, initial_nut_direction=1):
        w = self.window
        self.run_success = False
        self.stop_requested = stop_only
        self.result_text = ""
        worker = PLC_Motion_Thread(w.plc_modbus_thread_1.ip_address, recipe,
                                   stop_only=stop_only, parent=w,
                                   initial_baseline=initial_baseline,
                                   weight_scale_factory=w.read_sampling_weight_scale,
                                   release_after_measurement=release_after_measurement,
                                   initial_nut_direction=initial_nut_direction,
                                   initial_weight_scale=w.plc_modbus_thread_1.scale_1,
                                   report_part_result=self.single_row is None and self.calibration_done is None,
                                   port=w.plc_modbus_thread_1.port, device_id=w.plc_modbus_thread_1.device_id)
        self.worker = worker
        worker.progress.connect(partial(self.progress, row_offset=row_offset))
        worker.plot_sample.connect(self.sample)
        worker.auto_tighten_elapsed.connect(self.update_measurement_timer)
        worker.plc_status.connect(self.update_plc_status)
        worker.result.connect(self.result)
        worker.finished.connect(self.finished)
        self.lock(True)
        if stop_only:
            message = "正在请求工位 1 停止…"
        elif self.calibration_done is not None:
            message = f"标定定位：Z 轴正在移动到 {self.calibration_target:g}，等待到位确认…"
        elif self.single_row is not None:
            message = f"点动：准备执行第 {self.single_row + 1} 步，正在检查轴状态…"
        else:
            message = "连动：从第 1 步执行完整流程，正在检查轴状态…"
        self.status(message)
        self.latest_plc_status = None
        if not stop_only and self.calibration_done is None:
            self.update_runtime()
            self.runtime_timer.start()
        worker.start()

    def stop(self):
        self.step_context = None
        self.stop_requested = True
        reset = getattr(self.window, 'reset_controller', None)
        if reset is not None and reset.pending:
            reset.stop()
        if reset is not None and (reset.worker is not None or reset.physical_active):
            reset.stop()
            return
        if self.worker is not None:
            self.worker.request_stop()  # thread-safe Event; does not depend on Qt worker event loop
            self.status("已请求停止，正在等待 PLC 停止确认…")
        else:
            self.single_row = None
            self.launch(deepcopy(self.window.recipe_controller.recipes[1]), stop_only=True)

    def progress(self, row, text, row_offset=0):
        row += row_offset
        if self.calibration_done is not None:
            self.status("标定定位 · " + text)
            self.set_state(f"标定定位 · Z 轴 → {self.calibration_target:g}", text)
            return
        if self.single_row is not None:
            # The single-step worker numbers its one-element recipe from 1.
            text = text.replace("执行步骤 1：", f"执行步骤 {row + 1}：")
        text = ("点动 · " if self.single_row is not None else "连动 · ") + text
        self.window.Recipe_Table_1.selectRow(row)
        mode = "点动" if self.single_row is not None else "连动"
        self.set_state(f"{mode} · 第 {row + 1} 步执行中", text)
        self.status(text)

    def update_runtime(self):
        elapsed = max(0.0, time.monotonic() - self.started_at)
        self.window.Run_Time_1.setText(f"{elapsed:.1f} s")

    def update_measurement_timer(self, elapsed):
        self.window.Run_Time_Label_1.setText(f"测力计时：{elapsed:.1f} / {AUTO_TIGHTEN_TIME_LIMIT:g} s")

    def sample(self, value, used=True):
        w = self.window
        value = weight_to_torque(value)
        elapsed = time.monotonic() - self.started_at
        w.plot_1_data.append(value)
        w.plot_1_times.append(elapsed)
        w.plot_1_breaks.append(self.pending_plot_break)
        w.plot_1_used.append(used)
        self.pending_plot_break = False
        # 保存运行过程中的全部去零后力值；used 仅决定是否叠加应用力值线段。
        # 自动拧紧约 100 点/秒，每点都重绘会拖慢界面；最多每 50 ms 重绘一次，结束时再补画。
        now = time.monotonic()
        if now - self.last_render >= 0.05:
            self.last_render = now
            w.render_station_plot(1, self.unit)

    def result(self, success, text):
        self.run_success = success
        if self.single_row is not None and success:
            text = text.replace("运动流程完成", "步骤完成").replace("流程完成", "步骤完成")
        self.result_text = text
        self.window.render_station_plot(1, self.unit)
        self.status(text)
        self.set_state(("执行完成 · 零件异常" if "零件异常" in text else "执行完成")
                       if success else "执行未完成，请查看日志", text)

    def finished(self):
        if self.runtime_timer.isActive():
            self.update_runtime()
            self.runtime_timer.stop()
        worker, self.worker = self.worker, None
        if self.single_row is not None and self.run_success and not self.stop_requested:
            next_row = self.single_row + 1
            if next_row < len(self.run_recipe["steps"]):
                self.step_context = {
                    "recipe": self.run_recipe,
                    "next_row": next_row,
                    "baseline": worker.final_baseline,
                    "nut_direction": worker.last_nut_direction,
                }
                message = f"{self.result_text}；已选中第 {next_row + 1} 步，再次点击点动执行。"
            else:
                next_row = 0
                message = f"{self.result_text}；本轮点动完成，已回到第 1 步。"
            self.window.Recipe_Table_1.selectRow(next_row)
            self.status(message)
            self.set_state(f"第 {next_row + 1} 步待执行", message)
        self.single_row = None
        self.lock(False)
        if worker is not None:
            worker.deleteLater()
        done, self.calibration_done = self.calibration_done, None
        if done is not None:
            success = self.run_success and not self.stop_requested
            text = self.result_text or "未收到 Z 轴定位完成确认。"
            if self.stop_requested:
                text = "定位已取消；" + text
            done(success, text)
