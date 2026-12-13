"""Station 1 XDH motion, based on PLC/车间测力机.xdp.

Reference: reference/motion_manual.pdf, PDF pp. 85-90 (A_STOP/A_MOVEA).
FP64 occupies four WORDs, least-significant WORD first. M and D use their
numeric index as Modbus address; HD uses 0xA080 + index. No auto-enable,
auto-reset, automatic trigger retry, or station 2/3 address extrapolation.
"""
from copy import deepcopy
import math
import struct
import threading
import time

from pymodbus.client import ModbusTcpClient
from PySide6.QtCore import QThread, Signal

from PLC.PLC_Lib.Transmitter_SDO import weight_to_torque
from QTools.Force_Recipe import AUTO_TIGHTEN_ACTION, POINT_FORCE_MIN, validate_recipe
from PLC.PLC_Lib.PLC_Status import read_motion_status
from PLC.PLC_Lib.Part_Result import (PART_RESULT_REQUEST, PART_RESULT_STATUS, PART_RESULT_IDENTITY,
                                    PART_RESULT_SIGNATURE, PART_RESULT_VERSION,
                                    PART_RESULT_CLEAR, PART_RESULT_PASS, PART_RESULT_FAIL)

HD_BASE = 0xA080
# Current EtherCAT IOMapInfoLst: servo slaves 0/1/2 occupy HD5000..HD5059;
# loadcell slaves 3/4/5 start at HD5060/HD5164/HD5268 respectively.
# 0x6000:01 is CH1_Force_Gross; 0x7000:01 starts the transmitter command block.
FORCE_HD_REGISTERS = {1: 5072, 2: 5176, 3: 5280}
TRANSMITTER_HD_BASES = {1: 5060, 2: 5164, 3: 5268}
AUTO_TIGHTEN_TARGET_MIN = 24.0
AUTO_TIGHTEN_TARGET_MAX = 28.0
# (力值绝对值上限, 正转角度)；恰好等于上限时归入该档。
AUTO_TIGHTEN_FORWARD_STEPS = ((10.0, 20.0), (15.0, 10.0), (20.0, 5.0), (30.0, 2.0))
AUTO_TIGHTEN_STEP = 2.0
AUTO_TIGHTEN_HIGH_FORCE_MIN = 30.0
AUTO_TIGHTEN_HIGH_FORCE_REVERSE_STEP = 10.0
AUTO_TIGHTEN_SPEED = 360.0
NUT_STRESS_RELEASE_ANGLE = 2.0
NUT_BACKLASH_ANGLE = 8.0
# 平面力每 20 点一组，组内每点都在组均值 ±4 kgf·cm 内才有效；连续 5 组均值达标即完成。
AUTO_TIGHTEN_GROUP_SIZE = 20
AUTO_TIGHTEN_GROUP_SPREAD = 4.0
AUTO_TIGHTEN_TARGET_GROUPS = 5
AUTO_TIGHTEN_TIME_LIMIT = 45.0
AUTO_TIGHTEN_MEASURE_START = -38.0
AUTO_TIGHTEN_MEASURE_END = -72.0
AUTO_TIGHTEN_RETURN_START = -52.0
AUTO_TIGHTEN_RETURN_END = -18.0
AUTO_TIGHTEN_MEASURE_SPEED = 15.0
PLANE_FORCE_ANGLE_MIN = -90.0
PLANE_FORCE_ANGLE_MAX = -30.0
POINT_FORCE_ANGLE_MIN = -18.0
POINT_FORCE_ANGLE_MAX = -8.0

AXES = {
    "nut": {"name": "螺母轴", "number": 0, "enable_status": 1100,
            "move_trigger": 410, "move_parameter": HD_BASE + 2600, "move_error": HD_BASE + 2650, "move_status": 2700,
            "home_trigger": 330, "home_parameter": HD_BASE + 2000, "home_error": HD_BASE + 2050, "home_status": 2100,
            "stop_trigger": 500, "stop_parameter": 4000, "stop_error": 4050, "stop_status": 4100},
    # The PLC source uses D2850 here, NOT HD2850.
    "z": {"name": "Z 轴", "number": 1, "enable_status": 1200,
          "move_trigger": 420, "move_parameter": HD_BASE + 2800, "move_error": 2850, "move_status": 2900,
          "home_trigger": 340, "home_parameter": HD_BASE + 2200, "home_error": HD_BASE + 2250, "home_status": 2300,
          "stop_trigger": 510, "stop_parameter": 4200, "stop_error": 4250, "stop_status": 4300},
    "force": {"name": "测力轴", "number": 2, "enable_status": 1300,
              "move_trigger": 430, "move_parameter": HD_BASE + 3000, "move_error": HD_BASE + 3050, "move_status": 3100,
              "home_trigger": 350, "home_parameter": HD_BASE + 2400, "home_error": HD_BASE + 2450, "home_status": 2500,
              "stop_trigger": 520, "stop_parameter": 4400, "stop_error": 4450, "stop_status": 4500},
}


class PLC_Motion_Thread(QThread):
    progress = Signal(int, str)
    force_sample = Signal(float)
    plot_sample = Signal(float, bool)
    result = Signal(bool, str)
    plc_status = Signal(object)
    sample_gap = Signal()
    auto_tighten_elapsed = Signal(float)

    def __init__(self, host, recipe, timeout=60, stop_only=False, parent=None, port=502, device_id=1,
                 initial_baseline=0.0, weight_scale_factory=None, release_after_measurement=True,
                 initial_nut_direction=1, report_part_result=True, initial_weight_scale=1.0):
        super().__init__(parent)
        self.host = host
        self.port = port
        self.device_id = device_id
        self.recipe = deepcopy(recipe)
        self.timeout = float(timeout)
        self.stop_only = stop_only
        self.cancel = threading.Event()
        self.reset_handoff = threading.Event()
        self.initial_baseline = initial_baseline
        self.final_baseline = initial_baseline
        self.weight_scale_factory = weight_scale_factory
        self.release_after_measurement = release_after_measurement
        self.last_nut_direction = initial_nut_direction
        self.report_part_result = report_part_result

        self.client = None
        self.baseline = initial_baseline
        self.weight_scale = initial_weight_scale
        self.motion_started = False
        self.sample_count = 0
        self.current_row = 0
        self.acquiring = False
        self.last_status = None
        self.reset_event = None
        # PLC 复位接管运动后，主机不得再发停止指令与复位抢控制权。
        self.reset_taken = False
        self.part_issues = []

    def request_reset_handoff(self):
        self.reset_handoff.set()

    def request_stop(self):
        self.cancel.set()

    @staticmethod
    def classify_measurement_angle(actual_angle, point_angle, point_tolerance,
                                   plane_start=PLANE_FORCE_ANGLE_MIN,
                                   plane_end=PLANE_FORCE_ANGLE_MAX):
        """按测力轴反馈角度区分平面力、过点力；区间外返回 None。"""
        for label, value in (("过点角度", point_angle),
                             ("过点角度容差", point_tolerance),
                             ("平面起始角度", plane_start),
                             ("平面结束角度", plane_end)):
            if type(value) not in (int, float) or not math.isfinite(value):
                raise ValueError(f"{label}必须是有限数值。")
        if point_tolerance <= 0:
            raise ValueError("过点角度容差必须大于 0。")
        if plane_start >= plane_end:
            raise ValueError("平面起始角度必须小于结束角度。")
        if point_angle - point_tolerance <= plane_end and point_angle + point_tolerance >= plane_start:
            raise ValueError("过点测量区间不能与平面测量区间重叠。")
        if type(actual_angle) not in (int, float) or not math.isfinite(actual_angle):
            raise ValueError("测力轴反馈角度必须是有限数值。")
        if abs(actual_angle - point_angle) <= point_tolerance:
            return "point"
        if plane_start <= actual_angle <= plane_end:
            return "plane"
        return None

    @staticmethod
    def is_plane_force_angle(actual_angle):
        if type(actual_angle) not in (int, float) or not math.isfinite(actual_angle):
            raise ValueError("测力轴反馈角度必须是有限数值。")
        return PLANE_FORCE_ANGLE_MIN <= actual_angle <= PLANE_FORCE_ANGLE_MAX

    @staticmethod
    def assess_dual_force(plane_force, point_force, plane_min, plane_max, point_min, point_max):
        """返回原始读数及两项判定；平面力、过点力都合格才通过。"""
        for label, lower, upper in (("平面力", plane_min, plane_max),
                                    ("过点力", point_min, point_max)):
            for suffix, value in (("下限", lower), ("上限", upper)):
                if type(value) not in (int, float) or not math.isfinite(value):
                    raise ValueError(f"{label}{suffix}必须是有限数值。")
            if lower > upper:
                raise ValueError(f"{label}下限不能大于上限。")
        for label, value in (("平面力读数", plane_force), ("过点力读数", point_force)):
            if type(value) not in (int, float) or not math.isfinite(value):
                raise ValueError(f"{label}必须是有限数值。")
        plane_passed = plane_min <= plane_force <= plane_max
        point_passed = point_min <= point_force <= point_max
        return {
            "plane_force": plane_force, "point_force": point_force,
            "plane_passed": plane_passed, "point_passed": point_passed,
            "passed": plane_passed and point_passed,
        }

    @staticmethod
    def auto_tighten_group_decision(samples, target_min=AUTO_TIGHTEN_TARGET_MIN,
                                   target_max=AUTO_TIGHTEN_TARGET_MAX):
        """20 点一组：任一点偏离组均值超过 ±4 时整组无效，返回 (None, 均值)。"""
        if len(samples) != AUTO_TIGHTEN_GROUP_SIZE:
            raise ValueError(f"自动拧紧每组必须是 {AUTO_TIGHTEN_GROUP_SIZE} 个力值。")
        for value in samples:
            if type(value) not in (int, float) or not math.isfinite(value):
                raise ValueError("自动拧紧力值必须是有限数值。")
        average = sum(samples) / AUTO_TIGHTEN_GROUP_SIZE
        if any(abs(value - average) > AUTO_TIGHTEN_GROUP_SPREAD for value in samples):
            return None, average
        magnitude = abs(average)
        if magnitude < target_min:
            return "tighten", average
        if magnitude > target_max:
            return "loosen", average
        return "target", average

    def auto_tighten_force_sample(self):
        value = self.raw_force() - self.baseline
        torque = weight_to_torque(value)
        self.sample_count += 1
        self.acquiring = True
        self.force_sample.emit(value)
        self.plot_sample.emit(value, True)
        return torque

    def plot_unused_force(self):
        self.plot_sample.emit(self.raw_force() - self.baseline, False)

    def force_axis_angle(self):
        address = 20000 + 200 * AXES["force"]["number"] + 44
        angle = self.decode_double(self.words(address, 4))
        if not math.isfinite(angle):
            raise RuntimeError("测力轴反馈角度不是有限数值，无法判定当前力值类型。")
        return angle

    def record_nut_direction(self, target):
        position = self.decode_double(self.words(20044, 4))
        if not math.isfinite(position):
            raise RuntimeError("螺母轴反馈位置不是有限数值，无法确定运动方向。")
        if target != position:
            self.last_nut_direction = 1 if target > position else -1

    def nut_adjustment_target(self, position, delta):
        """按有效调整量计算轴目标，换向时加上空行程补偿。"""
        direction = 1 if delta > 0 else -1
        compensation = NUT_BACKLASH_ANGLE if delta and direction != self.last_nut_direction else 0.0
        if compensation:
            self.progress.emit(self.current_row, f"螺母轴换向：先消除 {compensation:g}° 空行程，"
                                                 f"再有效调整 {abs(delta):g}°，总行程 {abs(delta) + compensation:g}°。")
        return position + delta + direction * compensation

    def start_auto_axis(self, axis, target, speed, require_ready=True):
        """写入目标并触发一次 A_MOVEA，返回本次运动的超时时刻。

        require_ready=False 用于另一轴仍在运动时启动本轴：D6109 准备好要求三轴都静止，
        此时只检查复位状态和本轴使能、静止、无错误。
        """
        if require_ready:
            self.preflight()
        else:
            self.interrupted()
            self.read_status(contiguous=True)
            if not self.bits(axis["enable_status"])[0]:
                raise RuntimeError(f"{axis['name']}未使能；请在 PLC 侧处理。")
            state, error = self.words(20000 + 200 * axis["number"], 2)
            if state != 1 or error:
                raise RuntimeError(f"{axis['name']}不是使能静止状态（状态 {state}，错误码 {error}）。")
        values = self.words(axis["move_parameter"], 23)
        values[:4] = self.encode_double(target)
        values[4:8] = self.encode_double(speed)
        values[20:23] = [0, 0, 0]
        decoded = [self.decode_double(values[n:n+4]) for n in range(0, 20, 4)]
        if not all(math.isfinite(value) for value in decoded):
            raise RuntimeError(f"{axis['name']}运动参数包含无效浮点数。")
        if decoded[1] <= 0 or any(value < 0 for value in decoded[2:]):
            raise RuntimeError(f"{axis['name']}速度必须大于 0，加速度/减速度/Jerk 不得小于 0。")
        self.checked_write(axis["move_parameter"], values)
        self.coil(axis["move_trigger"], False)
        self.pause(0.05)
        self.coil(axis["move_status"], False)
        if self.bits(axis["move_status"])[0]:
            raise RuntimeError(f"{axis['name']}旧完成信号未清除，拒绝重新触发。")
        self.interrupted()
        if require_ready:
            self.wait_ready()
        if axis == AXES["nut"]:
            self.record_nut_direction(target)
        self.motion_started = True
        try:
            self.coil(axis["move_trigger"], True)
            self.pause(0.05)
        finally:
            self.coil(axis["move_trigger"], False)
        return time.monotonic() + self.timeout

    def run_auto_tighten(self):
        started_at = time.monotonic()
        next_report = started_at
        self.auto_tighten_elapsed.emit(0.0)
        target_min = self.recipe.get("torque_min", AUTO_TIGHTEN_TARGET_MIN)
        target_max = self.recipe.get("torque_max", AUTO_TIGHTEN_TARGET_MAX)
        nut_axis = AXES["nut"]
        force_axis = AXES["force"]
        start = AUTO_TIGHTEN_MEASURE_START
        end = AUTO_TIGHTEN_MEASURE_END
        speed = AUTO_TIGHTEN_MEASURE_SPEED
        self.progress.emit(self.current_row, "自动拧紧：顺时针采集 -38°～-72°，逆时针采集 -52°～-18°，每 20 点一组；"
                           "逆时针 -72°→-52°、后续顺时针 -18°→-38° 为空行程，不采集；"
                           "两个方向有效组均可调整螺母；仅逆时针有效组累计连续 5 组达标，达标后停止，最终还需验证过点力。")
        self.progress.emit(self.current_row, f"本件目标力值绝对值 {target_min:g}～{target_max:g} kgf·cm；限时 45 秒。")

        # 不在起点时先回到起点，这一段不采样。
        collecting = abs(self.force_axis_angle() - start) <= 0.5
        force_target = end if collecting else start
        deadlines = {"force": self.start_auto_axis(force_axis, force_target, speed)}
        group = []
        passed_averages = []
        while True:
            self.interrupted()
            elapsed = time.monotonic() - started_at
            if elapsed >= AUTO_TIGHTEN_TIME_LIMIT:
                self.auto_tighten_elapsed.emit(elapsed)
                self.end_acquisition()
                self.stop_all()
                self.wait_ready()
                message = f"零件异常：自动测力用时 {elapsed:.1f} 秒，45 秒内逆时针平面力未连续 5 组达标；已确认停止，继续后续步骤。"
                self.part_issues.append(message)
                self.progress.emit(self.current_row, message)
                return
            if time.monotonic() >= next_report:
                self.auto_tighten_elapsed.emit(elapsed)
                self.progress.emit(self.current_row, f"自动测力计时 {elapsed:.1f} / 45 秒；逆时针连续达标 {len(passed_averages)}/5 组。")
                next_report = time.monotonic() + 1.0
            finished = []
            for name, deadline in list(deadlines.items()):
                axis = AXES[name]
                done, busy, active, aborted, fault = self.bits(axis["move_status"], 5)
                if fault or aborted:
                    code = self.words(axis["move_error"], 1)[0]
                    raise RuntimeError(f"{axis['name']}运动{'故障' if fault else '中断'}，错误码 {code}。")
                if not self.bits(axis["enable_status"])[0]:
                    raise RuntimeError(f"{axis['name']}运动中使能丢失。")
                if done and not busy and not active:
                    if self.words(20000 + 200 * axis["number"], 1)[0] != 1:
                        raise RuntimeError(f"{axis['name']}完成信号与轴状态不一致。")
                    del deadlines[name]
                    finished.append(name)
                elif time.monotonic() >= deadline:
                    raise RuntimeError(f"自动拧紧过程中{axis['name']}单次运动超过 {self.timeout:g} 秒。")
            self.read_status(contiguous=True)

            if time.monotonic() - started_at >= AUTO_TIGHTEN_TIME_LIMIT:
                continue

            if collecting:
                angle = self.force_axis_angle()
                # 按本趟运动方向筛选；回程空行程、顺时针进入 -38° 前均为干扰力。
                in_measurement = (end <= angle <= start if force_target == end else
                                  AUTO_TIGHTEN_RETURN_START <= angle <= AUTO_TIGHTEN_RETURN_END)
                # 螺母转动期间（含刚停下这一点）只绘图，不计入判定；中断时清空残组。
                if "nut" in deadlines or "nut" in finished or not in_measurement:
                    group.clear()
                    self.end_acquisition()
                    self.plot_unused_force()
                else:
                    group.append(self.auto_tighten_force_sample())
                if time.monotonic() - started_at >= AUTO_TIGHTEN_TIME_LIMIT:
                    continue
                if len(group) == AUTO_TIGHTEN_GROUP_SIZE:
                    decision, average = self.auto_tighten_group_decision(group, target_min, target_max)
                    group.clear()
                    if force_target == end:
                        self.progress.emit(self.current_row, f"顺时针参考：本组 20 点均值 {average:.2f} kgf·cm，"
                                                             "可用于调整螺母，不参与合格判定。")
                    if decision is None:
                        self.progress.emit(self.current_row, f"本组 20 点有点偏离均值 {average:.2f} 超过 ±4 kgf·cm，"
                                                             "丢弃本组，螺母轴不调整。")
                    if decision in ("tighten", "loosen") or (force_target != end and decision is None):
                        passed_averages.clear()
                    if force_target != end and decision == "target":
                        passed_averages.append(average)
                        self.progress.emit(self.current_row, f"逆时针本组 20 点均值 {average:.2f} kgf·cm 达标，"
                                                             f"连续 {len(passed_averages)}/{AUTO_TIGHTEN_TARGET_GROUPS} 组。")
                        if len(passed_averages) >= AUTO_TIGHTEN_TARGET_GROUPS:
                            self.auto_tighten_elapsed.emit(time.monotonic() - started_at)
                            self.end_acquisition()
                            self.stop_all()
                            self.wait_ready()
                            text = "/".join(f"{value:.2f}" for value in passed_averages)
                            self.progress.emit(self.current_row, f"平面力调整完成：逆时针平面力连续 5 组均值 {text} kgf·cm，已确认停止，等待最终过点力验证。")
                            return
                    elif decision in ("tighten", "loosen"):
                        position_address = 20000 + 200 * nut_axis["number"] + 44
                        current_position = self.decode_double(self.words(position_address, 4))
                        if not math.isfinite(current_position):
                            raise RuntimeError("螺母轴反馈位置不是有限数值，拒绝继续自动拧紧。")
                        magnitude = abs(average)
                        if decision == "loosen":
                            step_size = (AUTO_TIGHTEN_HIGH_FORCE_REVERSE_STEP
                                         if magnitude > AUTO_TIGHTEN_HIGH_FORCE_MIN else AUTO_TIGHTEN_STEP)
                        else:
                            step_size = next((step for upper, step in AUTO_TIGHTEN_FORWARD_STEPS
                                              if magnitude <= upper), AUTO_TIGHTEN_STEP)
                        delta = step_size if decision == "tighten" else -step_size
                        target = self.nut_adjustment_target(current_position, delta)
                        deadlines["nut"] = self.start_auto_axis(nut_axis, target,
                                                                AUTO_TIGHTEN_SPEED, require_ready=False)
                        direction_text = "正转拧紧" if decision == "tighten" else "反转松开"
                        self.progress.emit(self.current_row, f"本组 20 点均值 {average:.2f} kgf·cm；"
                                                             f"测力轴继续扫描，螺母轴{direction_text}有效调整 {step_size:g}°。")

            else:
                self.plot_unused_force()

            if "force" in finished:
                self.end_acquisition()
                force_target = AUTO_TIGHTEN_RETURN_END if force_target == end else end
                collecting = True
                # 换向只清空残组；逆时针达标组跨趟累计，任一方向调整螺母都会清零计数。
                group.clear()
                deadlines["force"] = self.start_auto_axis(force_axis, force_target, speed,
                                                          require_ready="nut" not in deadlines)
            if not collecting:
                self.pause(0.03)

    def run(self):
        self.client = ModbusTcpClient(self.host, port=self.port, timeout=0.5, retries=0)
        try:
            if not math.isfinite(self.timeout) or not 1 <= self.timeout <= 600:
                raise RuntimeError("单步超时必须在 1～600 秒之间。")
            recipe = self.recipe
            if not self.stop_only:
                validate_recipe(recipe)
                if recipe["station"] != 1:
                    raise RuntimeError("只有工位 1 已确认 PLC 轴映射。")
                needs_auto_tighten = any(step["action"] == AUTO_TIGHTEN_ACTION for step in recipe["steps"])
                needs_weight = (needs_auto_tighten or
                                any(step["sample"] or step["action"] == "zero" for step in recipe["steps"]))
                if needs_auto_tighten and self.weight_scale_factory is None:
                    raise RuntimeError("自动拧紧需要读取变送器分度倍率；未配置标定读取接口，拒绝执行。")
                if needs_weight and self.weight_scale_factory is not None:
                    self.weight_scale = self.weight_scale_factory(recipe["station"])
            if not self.client.connect():
                raise RuntimeError("PLC 连接失败，未下发运动指令。")

            if self.stop_only:
                self.stop_all()
                try:
                    self.read_status()
                except RuntimeError:
                    pass  # stopping must work even without the new status interface
                message = "工位 1 三轴已确认停止"
            else:
                measuring = any(step["sample"] for step in recipe["steps"])
                last_measurement = max((index for index, step in enumerate(recipe["steps"])
                                        if step["sample"] or step["action"] == AUTO_TIGHTEN_ACTION), default=-1)
                self.preflight()
                reporting = self.report_part_result and needs_auto_tighten
                lamp_message = ""
                if reporting:
                    self.publish_part_result(PART_RESULT_CLEAR)
                for index, step in enumerate(recipe["steps"]):
                    self.interrupted()
                    self.current_row = index
                    self.progress.emit(index, f"执行步骤 {index+1}：{step['action']}")
                    action = step["action"]
                    if action.startswith(("z_", "nut_", "force_")):
                        self.preflight()
                        axis = AXES[action.split("_")[0]]
                        home = action.endswith("_home")
                        parameter = axis["home_parameter"] if home else axis["move_parameter"]
                        trigger = axis["home_trigger"] if home else axis["move_trigger"]
                        status_bits = axis["home_status"] if home else axis["move_status"]
                        error = axis["home_error"] if home else axis["move_error"]
                        values = self.words(parameter, 23)
                        if not home:
                            values[:4] = self.encode_double(step["target"])
                            values[4:8] = self.encode_double(step["speed"])
                        # Keep commissioned acceleration/deceleration/jerk; disable continuous
                        # update and buffering. Direction=0: direction follows absolute target.
                        values[20:23] = [0, 0, 0]
                        decoded = [self.decode_double(values[n:n+4]) for n in range(0, 20, 4)]
                        if not all(math.isfinite(value) for value in decoded):
                            raise RuntimeError("PLC 运动参数包含无效浮点数。")
                        if decoded[1] <= 0 or any(value < 0 for value in decoded[2:]):
                            raise RuntimeError("PLC 速度必须大于 0，加速度/减速度/Jerk 不得小于 0。")
                        target, speed = decoded[0], decoded[1]
                        initial, snapshot = self.position_snapshot(axis)
                        travel_hint = ""
                        if axis["number"] == 1 and initial is not None:
                            minimum_time = abs(target - initial) / speed
                            if minimum_time > self.timeout:
                                travel_hint = (f"按当前速度行程至少需要 {minimum_time:g} 秒（不含加减速），"
                                               f"超过单步超时 {self.timeout:g} 秒；请核对定位速度与超时设置。")
                        self.checked_write(parameter, values)
                        self.progress.emit(self.current_row, f"{axis['name']}参数已回读确认：目标={target:g}，"
                                           f"速度={speed:g}；{snapshot}。{travel_hint}")

                        self.coil(trigger, False)
                        self.pause(0.05)  # leave at least several PLC scans between rising edges
                        self.coil(status_bits, False)  # discard previous latched Done, never write Busy/Error
                        if self.bits(status_bits)[0]:
                            raise RuntimeError("旧完成信号未清除，拒绝重新触发。")
                        self.interrupted()
                        self.wait_ready()  # fresh permission immediately before the rising edge
                        if axis == AXES["nut"]:
                            self.record_nut_direction(target)
                        self.motion_started = True  # even a lost write reply may have started motion
                        try:
                            self.coil(trigger, True)
                            self.pause(0.05)
                        finally:
                            self.coil(trigger, False)

                        deadline = time.monotonic() + self.timeout
                        next_report = 0.0
                        while True:
                            self.interrupted()
                            done, busy, active, aborted, fault = self.bits(status_bits, 5)
                            if fault or aborted:
                                code = self.words(error, 1)[0]
                                raise RuntimeError(f"{axis['name']}运动{'故障' if fault else '中断'}，错误码 {code}。")
                            if not self.bits(axis["enable_status"])[0]:
                                raise RuntimeError(f"{axis['name']}运动中使能丢失。")
                            motion_status = self.read_status()
                            self.acquire(motion_status, enabled=step["sample"])
                            if done and not busy and not active:
                                if self.words(20000 + 200 * axis["number"], 1)[0] != 1:
                                    raise RuntimeError(f"{axis['name']}完成信号与轴状态不一致。")
                                self.end_acquisition()
                                self.wait_ready(deadline)
                                break
                            now = time.monotonic()
                            timed_out = now >= deadline
                            if now >= next_report or timed_out:
                                _, snapshot = self.position_snapshot(axis)
                                state_text = (f"M{status_bits}起状态：Done={int(done)}，Busy={int(busy)}，"
                                              f"Active={int(active)}，Abort={int(aborted)}，Error={int(fault)}")
                                detail = (f"目标={target:g}，速度={speed:g}；已发送 M{trigger} 触发；"
                                          f"{state_text}；{snapshot}")
                                if timed_out:
                                    raise RuntimeError(f"{axis['name']}运动超过 {self.timeout:g} 秒。"
                                                       f"{detail}。{travel_hint}")
                                self.progress.emit(self.current_row,
                                                   f"{axis['name']}运行监视：{detail}。{travel_hint}")
                                next_report = time.monotonic() + 1.0
                            self.pause(0.03)
                    elif action == AUTO_TIGHTEN_ACTION:
                        self.preflight()
                        self.run_auto_tighten()
                    elif action == "dual_rotate":
                        self.preflight()
                        axes = (
                            (AXES["nut"], step["target"], step["speed"]),
                            (AXES["force"], step["force_target"], step["force_speed"]),
                        )
                        for axis, target, speed in axes:
                            values = self.words(axis["move_parameter"], 23)
                            values[:4] = self.encode_double(target)
                            values[4:8] = self.encode_double(speed)
                            values[20:23] = [0, 0, 0]
                            decoded = [self.decode_double(values[offset:offset+4])
                                       for offset in range(0, 20, 4)]
                            if not all(math.isfinite(value) for value in decoded):
                                raise RuntimeError(f"{axis['name']}运动参数包含无效浮点数。")
                            if decoded[1] <= 0 or any(value < 0 for value in decoded[2:]):
                                raise RuntimeError(f"{axis['name']}速度必须大于 0，加速度/减速度/Jerk 不得小于 0。")
                            self.checked_write(axis["move_parameter"], values)

                        for axis, _, _ in axes:
                            self.coil(axis["move_trigger"], False)
                            self.pause(0.05)
                            self.coil(axis["move_status"], False)
                            if self.bits(axis["move_status"])[0]:
                                raise RuntimeError(f"{axis['name']}旧完成信号未清除，拒绝双轴启动。")
                        self.interrupted()
                        self.wait_ready()
                        self.record_nut_direction(step["target"])
                        self.motion_started = True
                        try:
                            for axis, _, _ in axes:
                                self.coil(axis["move_trigger"], True)
                            self.pause(0.05)
                        finally:
                            for axis, _, _ in axes:
                                self.coil(axis["move_trigger"], False)
                        self.progress.emit(index, "螺母轴与测力轴已同步启动。")

                        deadline = time.monotonic() + self.timeout
                        pending_axes = list(axes)
                        while pending_axes:
                            self.interrupted()
                            motion_status = self.read_status()
                            for axis, target, speed in pending_axes[:]:
                                done, busy, active, aborted, fault = self.bits(axis["move_status"], 5)
                                if fault or aborted:
                                    code = self.words(axis["move_error"], 1)[0]
                                    raise RuntimeError(f"{axis['name']}运动{'故障' if fault else '中断'}，错误码 {code}。")
                                if not self.bits(axis["enable_status"])[0]:
                                    raise RuntimeError(f"{axis['name']}运动中使能丢失。")
                                if done and not busy and not active:
                                    if self.words(20000 + 200 * axis["number"], 1)[0] != 1:
                                        raise RuntimeError(f"{axis['name']}完成信号与轴状态不一致。")
                                    pending_axes.remove((axis, target, speed))
                            self.acquire(motion_status, enabled=step["sample"])
                            if not pending_axes:
                                self.end_acquisition()
                                self.wait_ready(deadline)
                                break
                            if time.monotonic() >= deadline:
                                names = "、".join(axis["name"] for axis, _, _ in pending_axes)
                                raise RuntimeError(f"双轴同步运动超过 {self.timeout:g} 秒，未完成：{names}。")
                            self.pause(0.03)
                    else:
                        self.preflight()
                        if action == "zero":
                            # Tare is allowed at rest; plotting permission only gates samples.
                            self.baseline = self.raw_force()
                            self.plot_sample.emit(0.0, False)
                            self.progress.emit(index, "力值软件归零完成（不修改变送器 PDO）")
                    dwell_deadline = time.monotonic() + step["dwell"]
                    while time.monotonic() < dwell_deadline:
                        self.interrupted()
                        status = self.read_status()
                        self.acquire(status, enabled=step["sample"])
                        self.pause(min(0.05, max(0, dwell_deadline - time.monotonic())))
                    self.end_acquisition()
                    if needs_auto_tighten and index == last_measurement and not self.part_issues:
                        # 最终验证在卸力前执行；定位到窗口起点后单独扫描，早先的力值不能代替本次验证。
                        axis = AXES["force"]
                        point_peak = None
                        point_min = recipe.get("tickpoint_torque_min", POINT_FORCE_MIN)
                        self.progress.emit(index, "最终过点力验证：测力轴从 -18° 扫描至 -8°，"
                                                  f"区间内至少一个力值须严格大于 {point_min:g} kgf·cm。")
                        for target in (POINT_FORCE_ANGLE_MIN, POINT_FORCE_ANGLE_MAX):
                            deadline = self.start_auto_axis(axis, target, AUTO_TIGHTEN_MEASURE_SPEED)
                            while True:
                                self.interrupted()
                                done, busy, active, aborted, fault = self.bits(axis["move_status"], 5)
                                if fault or aborted:
                                    code = self.words(axis["move_error"], 1)[0]
                                    raise RuntimeError(f"过点力验证测力轴运动{'故障' if fault else '中断'}，错误码 {code}。")
                                if not self.bits(axis["enable_status"])[0]:
                                    raise RuntimeError("过点力验证中测力轴使能丢失。")
                                self.read_status(contiguous=True)
                                completed = done and not busy and not active
                                if completed and self.words(20000 + 200 * axis["number"], 1)[0] != 1:
                                    raise RuntimeError("过点力验证测力轴完成信号与轴状态不一致。")
                                # 起点到位时也采一个点，两个角度边界均包含；定位途中的点不计入。
                                if target == POINT_FORCE_ANGLE_MAX or completed:
                                    angle = self.force_axis_angle()
                                    if POINT_FORCE_ANGLE_MIN <= angle <= POINT_FORCE_ANGLE_MAX:
                                        value = self.auto_tighten_force_sample()
                                        point_peak = value if point_peak is None else max(point_peak, value)
                                    else:
                                        self.end_acquisition()
                                        self.plot_unused_force()
                                else:
                                    self.plot_unused_force()
                                if completed:
                                    self.end_acquisition()
                                    self.wait_ready(deadline)
                                    break
                                if time.monotonic() >= deadline:
                                    raise RuntimeError(f"过点力验证测力轴运动超过 {self.timeout:g} 秒。")
                                if target == POINT_FORCE_ANGLE_MIN:
                                    self.pause(0.03)
                        if point_peak is not None and point_peak > point_min:
                            self.progress.emit(index, f"过点力验证合格：-18°～-8° 内最大力值 {point_peak:.2f} kgf·cm > {point_min:g}。")
                        else:
                            detail = "未采到有效力值" if point_peak is None else f"最大力值 {point_peak:.2f} kgf·cm"
                            issue = f"零件不合格：过点力验证失败，-18°～-8° 内{detail}，要求至少一个点严格大于 {point_min:g} kgf·cm。"
                            self.part_issues.append(issue)
                            self.progress.emit(index, issue)
                    if reporting and index == last_measurement and (not measuring or self.sample_count):
                        self.publish_part_result(PART_RESULT_FAIL if self.part_issues else PART_RESULT_PASS)
                        lamp_message = "零件不合格，红灯亮" if self.part_issues else "零件合格，绿灯亮"
                        self.progress.emit(index, lamp_message)
                    if self.release_after_measurement and index == last_measurement:
                        # 最后一个测力步骤结束后先卸力，再允许执行退轴、抬升等后续步骤。
                        self.preflight()
                        axis = AXES["nut"]
                        address = 20000 + 200 * axis["number"] + 44
                        position = self.decode_double(self.words(address, 4))
                        if not math.isfinite(position):
                            raise RuntimeError("螺母轴反馈位置不是有限数值，拒绝执行卸力。")
                        direction_text = "逆时针" if self.last_nut_direction > 0 else "顺时针"
                        self.progress.emit(index, f"测力结束：螺母轴{direction_text}有效调整 {NUT_STRESS_RELEASE_ANGLE:g}° 卸力，等待到位后继续。")
                        target = self.nut_adjustment_target(position, -self.last_nut_direction * NUT_STRESS_RELEASE_ANGLE)
                        deadline = self.start_auto_axis(axis, target, AUTO_TIGHTEN_SPEED)
                        while True:
                            self.interrupted()
                            done, busy, active, aborted, fault = self.bits(axis["move_status"], 5)
                            if fault or aborted:
                                code = self.words(axis["move_error"], 1)[0]
                                raise RuntimeError(f"螺母轴卸力{'故障' if fault else '中断'}，错误码 {code}。")
                            if not self.bits(axis["enable_status"])[0]:
                                raise RuntimeError("螺母轴卸力中使能丢失。")
                            self.read_status()
                            self.plot_unused_force()
                            if done and not busy and not active:
                                if self.words(20000 + 200 * axis["number"], 1)[0] != 1:
                                    raise RuntimeError("螺母轴卸力完成信号与轴状态不一致。")
                                self.wait_ready(deadline)
                                break
                            if time.monotonic() >= deadline:
                                raise RuntimeError(f"螺母轴卸力超过 {self.timeout:g} 秒。")
                            self.pause(0.03)
                        self.progress.emit(index, f"螺母轴{direction_text}有效调整 {NUT_STRESS_RELEASE_ANGLE:g}° 卸力完成。")
                if measuring and not self.sample_count:
                    raise RuntimeError("本流程未获得力值样本：采样步骤内 PLC 可绘图信号 D6108 未允许记录。")
                message = (f"流程完成；已采集 {self.sample_count} 个力值样本" if self.sample_count
                           else "运动流程完成")
                if self.part_issues:
                    message += "；" + "；".join(self.part_issues)
                if lamp_message:
                    message += "；" + lamp_message
            self.final_baseline = self.baseline
            self.result.emit(True, message)
        except Exception as exc:
            self.plc_status.emit(None)
            message = str(exc)
            if not self.reset_taken and (self.motion_started or self.cancel.is_set()):
                try:
                    self.stop_all()
                    message += "；工位 1 三轴已确认停止"
                    try:
                        self.read_status()
                    except RuntimeError:
                        pass
                except Exception as stop_error:
                    message += "；" + str(stop_error)
            self.result.emit(False, message)
        finally:
            self.client.close()

    def publish_part_result(self, value):
        self.interrupted()
        self.read_status()
        if self.words(PART_RESULT_IDENTITY, 2) != [PART_RESULT_SIGNATURE, PART_RESULT_VERSION]:
            raise RuntimeError("PLC 零件结果指示灯接口未就绪，请下载配套 PLC 工程。")
        self.checked_write(PART_RESULT_REQUEST, [value])
        deadline = time.monotonic() + 1.0
        while True:
            self.interrupted()
            self.read_status()
            if self.words(PART_RESULT_STATUS, 1) == [value]:
                return
            if time.monotonic() >= deadline:
                raise RuntimeError("PLC 零件结果指示灯状态未确认。")
            self.pause(0.03)

    @staticmethod
    def encode_double(value):
        if not math.isfinite(value):
            raise RuntimeError("运动参数不是有限数值。")
        return list(struct.unpack("<4H", struct.pack("<d", value)))

    @staticmethod
    def decode_double(words):
        if len(words) != 4:
            raise RuntimeError("FP64 数据长度错误。")
        return struct.unpack("<d", struct.pack("<4H", *words))[0]

    def reply(self, result, name):
        if result is None or result.isError():
            raise RuntimeError(f"{name} 失败：{result}")
        return result

    def words(self, address, count):
        result = self.client.read_holding_registers(address, count=count, device_id=self.device_id)
        data = self.reply(result, "read_holding_registers").registers
        if len(data) != count:
            raise RuntimeError(f"寄存器 {address} 返回长度错误。")
        return list(data)

    def bits(self, address, count=1):
        result = self.client.read_coils(address, count=count, device_id=self.device_id)
        data = self.reply(result, "read_coils").bits
        if len(data) < count:
            raise RuntimeError(f"线圈 {address} 返回长度错误。")
        return list(data[:count])

    def coil(self, address, value):
        self.reply(self.client.write_coil(address, value, device_id=self.device_id), "write_coil")

    def checked_write(self, address, values):
        self.reply(self.client.write_registers(address, values, device_id=self.device_id), "write_registers")
        if self.words(address, len(values)) != values:
            raise RuntimeError(f"参数回读不一致，地址 {address}；未触发运动。")

    def interrupted(self):
        if self.reset_handoff.is_set():
            self.reset_taken = True
            raise RuntimeError("工位1复位已接管运动，原流程已终止。")
        if self.cancel.is_set():
            raise RuntimeError("用户请求停止")

    def pause(self, seconds):
        if self.cancel.wait(seconds):
            self.interrupted()

    def read_status(self, contiguous=False):
        try:
            status = read_motion_status(self.client, self.device_id, include_reset=True, contiguous=contiguous)
        except Exception as exc:
            self.last_status = None
            self.plc_status.emit(None)
            raise RuntimeError(str(exc)) from exc
        # Always read fresh PLC permission; only suppress redundant GUI notifications.
        if status != self.last_status:
            self.plc_status.emit(status)
            self.last_status = status
        if status.resetting or (self.reset_event is not None and status.reset_event != self.reset_event):
            self.reset_taken = True
            raise RuntimeError("工位1复位已接管运动，原流程已终止，不会自动续跑。")
        self.reset_event = status.reset_event
        return status

    def wait_ready(self, deadline=None):
        deadline = time.monotonic() + self.timeout if deadline is None else deadline
        reported = False
        while True:
            self.interrupted()
            status = self.read_status()
            if status.ready:
                return
            if not reported:
                self.progress.emit(self.current_row, "等待 PLC 准备好（D6109=1），暂不执行下一步。")
                reported = True
            for axis in AXES.values():
                if not self.bits(axis["enable_status"])[0]:
                    raise RuntimeError(f"等待准备好时{axis['name']}使能丢失。")
                state, error = self.words(20000 + 200 * axis["number"], 2)
                if state == 7 or error:
                    raise RuntimeError(f"等待准备好时{axis['name']}故障，轴状态={state}，错误码={error}。")
            if time.monotonic() >= deadline:
                raise RuntimeError(f"等待 PLC 准备好超过 {self.timeout:g} 秒（D6109=0）；"
                                   "未执行下一步，请确认新版 PLC 工程已下载并检查三轴状态。")
            self.pause(0.05)

    def preflight(self):
        self.interrupted()
        self.read_status()
        if any(self.bits(400, 2)):
            raise RuntimeError("PLC 上电回零尚未结束（M400/M401），禁止启动流程。")
        for axis in AXES.values():
            if not self.bits(axis["enable_status"])[0]:
                raise RuntimeError(f"{axis['name']}未使能；请在 PLC 侧处理。")
            state = self.words(20000 + 200 * axis["number"], 1)[0]
            if state != 1:
                raise RuntimeError(f"{axis['name']}不是使能静止状态（状态 {state}）。")
            for status in (axis["move_status"], axis["home_status"]):
                bits = self.bits(status, 5)
                if bits[1] or bits[2]:
                    raise RuntimeError(f"{axis['name']}存在未完成或已缓存的运动。")
        self.wait_ready()

    def position_snapshot(self, axis):
        """Read diagnostic positions only; never infer brake state from enable."""
        address = 20000 + 200 * axis["number"]
        try:
            words = self.words(address, 48)
            commanded = self.decode_double(words[16:20])
            actual = self.decode_double(words[44:48])
            if not math.isfinite(commanded) or not math.isfinite(actual):
                raise RuntimeError("位置不是有限数值")
            return commanded, (
                f"轴状态 D{address}={words[0]}，轴错误 D{address+1}={words[1]}，"
                f"给定位置 D{address+16}={commanded:g}，反馈位置 D{address+44}={actual:g}"
            )
        except Exception as exc:
            # Supplementary diagnostics must not obscure the original motion result.
            return None, f"位置诊断读取失败：{exc}"

    def raw_force(self):
        low, high = self.words(HD_BASE + FORCE_HD_REGISTERS[1], 2)
        return struct.unpack("<i", struct.pack("<2H", low, high))[0] * self.weight_scale

    def acquire(self, status, enabled=True):
        value = self.raw_force() - self.baseline
        used = enabled and status.can_plot
        self.plot_sample.emit(value, used)
        if not used:
            self.end_acquisition()
            return
        self.sample_count += 1
        self.acquiring = True
        self.force_sample.emit(value)

    def end_acquisition(self):
        if self.acquiring:
            self.sample_gap.emit()
            self.acquiring = False

    def stop_all(self):
        """Issue all three stops before polling any; never claim success on I/O failure."""
        pending, failures = [], []
        for axis in AXES.values():
            try:
                if self.reset_handoff.is_set():
                    self.reset_taken = True
                    raise RuntimeError("PLC 复位已接管停止与回零。")
                values = self.words(axis["stop_parameter"], 9)
                for offset in (0, 4):
                    value = self.decode_double(values[offset:offset+4])
                    if not math.isfinite(value) or value < 0:
                        raise RuntimeError("停止减速度/Jerk 无效")
                values[8] = 0  # controlled deceleration, using PLC commissioned values
                self.checked_write(axis["stop_parameter"], values)
                self.coil(axis["stop_trigger"], False)
                time.sleep(0.05)
                self.coil(axis["stop_status"], False)
                if self.bits(axis["stop_status"])[0]:
                    raise RuntimeError("停止旧完成信号未清除")
                try:
                    self.coil(axis["stop_trigger"], True)
                    time.sleep(0.05)
                finally:
                    self.coil(axis["stop_trigger"], False)
                pending.append(axis)
            except Exception as exc:
                if self.reset_taken:
                    raise
                failures.append(f"{axis['name']}: {exc}")
        deadline = time.monotonic() + min(self.timeout, 10)
        while pending and time.monotonic() < deadline:
            for axis in pending[:]:
                try:
                    done, busy, aborted, error = self.bits(axis["stop_status"], 4)
                    if aborted or error:
                        code = self.words(axis["stop_error"], 1)[0]
                        raise RuntimeError(f"停止指令异常，错误码 {code}")
                    if done and not busy:
                        if self.words(20000 + 200 * axis["number"], 1)[0] not in (0, 1):
                            raise RuntimeError("停止完成但轴仍非静止状态")
                        pending.remove(axis)
                except Exception as exc:
                    failures.append(f"{axis['name']}: {exc}")
                    pending.remove(axis)
            if pending:
                time.sleep(0.03)
        failures.extend(f"{axis['name']}: 停止确认超时" for axis in pending)
        if failures:
            raise RuntimeError("无法确认设备停止；请使用现场停止装置。" + " / ".join(failures))
