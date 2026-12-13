"""Modbus TCP acquisition thread; its monitor window is in GUI_Files.

Run this file directly to open the test window::

    python -m QThread.PLC_Modbus_Thread

The window starts in simulation mode, so the chart can be checked without a PLC.
"""

from __future__ import annotations

import sys
import time

from PySide6.QtCore import QThread, Signal

from pymodbus.client import ModbusTcpClient
from PLC.PLC_Lib.Transmitter_SDO import weight_to_torque


# frame_signal 每帧列表的字段顺序。
FRAME_FIELDS = (
    "time",
    # D6100～D6110
    "nut_moving", "nut_stopped", "nut_forward", "nut_reverse",
    "force_moving", "force_stopped", "force_forward", "force_reverse",
    "can_plot", "ready", "can_calculate",
    # D6160～D6163
    "reset_stage", "reset_event", "reset_source", "reset_error",
    # D6170～D6171
    "start_event", "start_session",
    # D6172～D6179（PLC 从 HD5012/HD5032/HD5052/HD5072 复制）
    "nut_position", "z_position", "force_axis_position",
    "force_raw", "torque",
)
SAMPLE_RATE_PRINT_INTERVAL = 1.0


class PLC_Modbus_Thread(QThread):
    """Read PLC status and transmitter data without blocking the Qt GUI thread."""

    frame_signal = Signal(list)
    error_signal = Signal(str)

    def __init__(self, station=1):
        super().__init__()
        self.station = station
        self.ip_address = "192.168.6.6"
        self.port = 502
        self.device_id = 1
        self.if_running = True
        self.client = None

        # 变送器原始值 → kg 的倍率；设置 weight_scale_factory 后启动时按 SDO 小数位读取。
        self.scale_1 = 0.01
        self.weight_scale_factory = None

        self.latest_frame = []

        self.if_rotate_positive_1 = False
        self.if_rotate_negative_1 = False
        self.if_rotate_motor_moving_1 = False
        self.if_plot_data_1 = False
        self.if_calculate_1 = False
        self.if_ready_rotate_1 = False

        self.sensor_value_1 = 0
        self.rotate_motor_value_1 = 0
        self.tighten_motor_value_1 = 0

    def run(self):
        # 工位 2、3 尚未接入 PLC 地址：不连接 PLC，只发全 0 的空帧。
        if self.station != 1:
            while self.if_running:
                frame = [time.perf_counter()] + [0] * (len(FRAME_FIELDS) - 1)
                self.latest_frame = frame
                self.frame_signal.emit(frame)
                self.msleep(10)
            return

        print("Modbus 工位 1 采样线程已启动。", flush=True)
        # 工位 1 每次开始采样时通过 SDO 读取变送器真实小数位；读取失败返回 None。
        if self.weight_scale_factory is not None:
            self.scale_1 = self.weight_scale_factory(self.station)
            if self.scale_1 is None:
                self.if_running = False
                print("Modbus 采样未启动：读取变送器分度倍率失败。", flush=True)
                return
        self.client = ModbusTcpClient(self.ip_address, port=self.port)
        rate_window_started = None
        rate_window_frames = 0
        try:
            if not self.client.connect():
                self.if_running = False
                message = f"PLC {self.ip_address}:{self.port} 连接失败。"
                print(f"Modbus 采样失败：{message}", flush=True)
                self.error_signal.emit(message)
                return

            print("Modbus 已连接；开始连续采样（无等待），帧率每秒打印一次。", flush=True)
            rate_window_started = time.perf_counter()
            while self.if_running:
                # 每帧一次 FC03 读 D6100～D6179（80 字）：运动信号 D6100～D6110、复位 D6160～D6163、
                # 启动 D6170～D6171，以及 PLC 每扫描从 HD5012/5032/5052/5072 复制到 D6172～D6179 的位置与力值。
                reply = self.client.read_holding_registers(6100, count=80, device_id=self.device_id)
                if reply is None or reply.isError():
                    self.if_running = False
                    message = f"PLC 读取失败：{reply}"
                    print(f"Modbus 采样失败：{message}", flush=True)
                    self.error_signal.emit(message)
                    break
                words = list(reply.registers)
                motion, reset, start = words[0:11], words[60:64], words[70:72]

                values = []
                # D6172 螺母轴、D6174 Z 轴、D6176 测力轴位置、D6178 变送器力值，均为低字在前的 32 位有符号数
                for offset in (72, 74, 76, 78):
                    raw = ((words[offset + 1] & 0xFFFF) << 16) | (words[offset] & 0xFFFF)
                    if raw >= 0x8000_0000:
                        raw -= 0x1_0000_0000
                    values.append(raw)
                nut_position, z_position, force_axis_position, force_raw = values
                torque = weight_to_torque(force_raw * self.scale_1)

                frame_time = time.perf_counter()
                frame = [
                    frame_time,
                    *motion, *reset, *start,
                    nut_position, z_position, force_axis_position,
                    force_raw, torque,
                ]

                self.if_rotate_motor_moving_1 = bool(motion[4])
                self.if_rotate_positive_1 = bool(motion[6])
                self.if_rotate_negative_1 = bool(motion[7])
                self.if_plot_data_1 = bool(motion[8])
                self.if_ready_rotate_1 = bool(motion[9])
                self.if_calculate_1 = bool(motion[10])
                self.sensor_value_1 = torque
                self.rotate_motor_value_1 = force_axis_position
                self.tighten_motor_value_1 = nut_position
                self.latest_frame = frame

                self.frame_signal.emit(frame)
                rate_window_frames += 1
                now = time.perf_counter()
                elapsed = now - rate_window_started
                if elapsed >= SAMPLE_RATE_PRINT_INTERVAL:
                    print(f"Modbus 实际采样率：{rate_window_frames / elapsed:.1f} 帧/秒。", flush=True)
                    rate_window_started = now
                    rate_window_frames = 0
        except Exception as exc:
            # pymodbus 断线等情况会直接抛异常；必须上报界面，否则线程静默退出。
            self.if_running = False
            print(f"Modbus 通讯异常：{exc}", flush=True)
            self.error_signal.emit(f"PLC 通讯异常：{exc}")
        finally:
            if rate_window_started is not None and rate_window_frames:
                elapsed = time.perf_counter() - rate_window_started
                if elapsed > 0:
                    print(f"Modbus 实际采样率：{rate_window_frames / elapsed:.1f} 帧/秒。", flush=True)
            self.client.close()


if __name__ == "__main__":
    from PySide6.QtWidgets import QApplication
    from GUI_Files.PLC_Monitor_Window import MonitorWindow

    app = QApplication(sys.argv)
    window = MonitorWindow()
    app.aboutToQuit.connect(window.stop_all)
    window.resize(1000, 560)
    window.show()
    sys.exit(app.exec())
