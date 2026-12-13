from decimal import Decimal
import time

from PLC.PLC_Lib.Transmitter_Constants import UNITS, PROTOCOL_DIVISIONS
from PLC.PLC_Lib.CalibrationReading import CalibrationReading

class CalibrationEngine:
    def __init__(self, transport, timeout=5.0, clock=time.monotonic, sleep=time.sleep):
        self.transport = transport
        self.timeout, self.clock, self.sleep = timeout, clock, sleep

    def _wait_result(self, cleared=False):
        deadline = self.clock() + self.timeout
        while self.clock() < deadline:
            # Return1 low nibble is channel 1. A stale success is cleared first.
            result = self.transport.read(0x8000, 6, 4) & 0xF
            if cleared:
                if result == 0:
                    return
            elif result == 2:
                return
            elif result != 0:
                raise RuntimeError(f"变送器拒绝标定指令（返回状态 {result}），请检查载荷和参数。")
            self.sleep(0.05)
        raise TimeoutError("等待变送器回执超时；设备可能已执行，请检查设备后重新开始。")

    def command(self, command, para1=0, para2=0, para3=0):
        # Clear the previous result and observe zero before sending the next command.
        self.transport.write(0x8000, 1, 1, 4)
        self.transport.write(0x8000, 5, 30, 4)
        self._wait_result(cleared=True)
        for subindex, value in enumerate((para1, para2, para3), start=2):
            self.transport.write(0x8000, subindex, value & 0xFFFFFFFF, 4)
        self.transport.write(0x8000, 5, command, 4)
        self._wait_result()

    def status(self, stable=False):
        status = self.transport.read(0x9020, 5, 2)
        if status & ((1 << 9) | (1 << 6)):
            raise RuntimeError("变送器报告超载或溢出，请检查传感器。")
        if stable and status & (1 << 5):
            raise RuntimeError("当前读数不稳定，请等待稳定后操作。")
        if (status & 7) > 4:
            raise RuntimeError("变送器返回的小数位无效。")
        return status

    def reading(self):
        unit, division, _ = self.parameters()
        decimals = max(0, -Decimal(PROTOCOL_DIVISIONS[division]).as_tuple().exponent)
        status = self.status()
        if (status & 7) != decimals:
            raise RuntimeError("设备分度与读数的小数位不一致，请重新读取。")
        raw = self.transport.read(0x6000, 1, 4)
        if raw >= 0x80000000:
            raw -= 0x100000000
        unit_name = {0: "无单位", **{value: key for key, value in UNITS.items()}}[unit]
        return CalibrationReading(raw / (10 ** decimals), unit_name, decimals, not bool(status & 32))

    def parameters(self):
        """Read channel 1's actual unit, division and encoded capacity (V4.05 p.11)."""
        unit = self.transport.read(0x8120, 1, 1)
        division = self.transport.read(0x8120, 2, 1)
        capacity = self.transport.read(0x8120, 3, 4)
        if unit not in (0, *UNITS.values()) or not 0 <= division < len(PROTOCOL_DIVISIONS) or not 0 <= capacity <= 8000000:
            raise RuntimeError("设备返回的标定参数无效，请检查通讯或设备配置。")
        return unit, division, capacity

    def verify_parameters(self, settings):
        expected = (UNITS[settings.unit], PROTOCOL_DIVISIONS.index(settings.division), settings.encode(settings.capacity))
        if self.parameters() != expected:
            raise RuntimeError("设备单位、分度或量程与本次设置不一致，请检查设备后重新开始标定。")

    def zero(self, settings):
        settings.validate()
        self.status(stable=True)
        self.command(50, UNITS[settings.unit], PROTOCOL_DIVISIONS.index(settings.division), settings.encode(settings.capacity))
        self.verify_parameters(settings)
        self.status(stable=True)
        self.command(51)

    def gain(self, settings, weight):
        settings.validate(weight)
        status = self.status(stable=True)
        if (status & 7) != settings.decimals:
            raise RuntimeError("设备分度已发生变化，请重新开始标定。")
        self.verify_parameters(settings)
        self.command(52, settings.encode(weight))
