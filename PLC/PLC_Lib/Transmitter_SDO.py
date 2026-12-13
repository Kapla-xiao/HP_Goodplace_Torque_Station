"""TDA-E01C SDO calibration (manual printed pp. 42-49 / PDF pp. 45-52).

AUTODA EtherCAT protocol V4.05: p. 11 defines 0x8120 calibration parameter
readback; p. 13 defines channel status; pp. 14-18 define command/return flow.

PLCSdoTransport provides the Modbus -> CoE transport for the generated project
PLC/车间测力机_含SDO标定.xdp. Do NOT send commands 50-52 to the PDO block
at 0x7000 or treat object indices as Modbus addresses.
The transport factory(station) returns a connected object with:
  read(index, subindex, size) -> unsigned integer
  write(index, subindex, value, size) -> None
  close() -> None
It must perform acknowledged CoE SDO transfers, raise on abort/connection
errors, have bounded I/O timeouts and never automatically retry writes.
The factory selects the actual slave; the local project has loadcell slaves
3/4/5 for stations 1/2/3, each using sensor channel 1.

The XDH-60T4 project copy adds EC_SDORD/EC_SDOWR ladder logic. It must be
compiled/downloaded on site. See reference/motion_manual.pdf PDF
pp. 457-461 (printed pp. 450-454). Each transfer needs the slave ID, index,
subindex, data buffer, status and completion flag; writes also need byte size.
Completion alone is not success: PLC status must be 2. The completion flag
does not reset itself, and SDO transfers must run sequentially. Mailbox
allocation and handshake are implemented in this module and PLC/SDO_Bridge.il.
"""
import threading
import time

from pymodbus.client import ModbusTcpClient

from PLC.PLC_Lib.CalibrationEngine import CalibrationEngine
from PLC.PLC_Lib.CalibrationSettings import CalibrationSettings
from PLC.PLC_Lib.CalibrationReading import CalibrationReading
from PLC.PLC_Lib.SdoBridgeError import SdoBridgeError
from PLC.PLC_Lib.Transmitter_Constants import (
    CALIBRATION_ARM_CM, CHALLENGE, DIVISIONS, DONE, ECHO, ERRORS, IDENTITY,
    MAGIC, PARAMETER, PROTOCOL_DIVISIONS, READ_OBJECTS, READ_TRIGGER,
    SLAVE_IDS, STATUS, TORQUE_UNIT, UNITS, VERSION, WRITE_TRIGGER,
)

# 原模块继续导出协议类型和常量，保留现有导入路径。
_SCALE_READ_LOCK = threading.Lock()


def weight_to_torque(weight_kg):
    return weight_kg * CALIBRATION_ARM_CM


def read_weight_scale(factory, station):
    """Read actual device decimal places once before sampling; never recalibrate."""
    # Stations may start together; their short SDO sessions share one PLC mailbox.
    with _SCALE_READ_LOCK:
        transport = factory(station)
        try:
            reading = CalibrationEngine(transport).reading()
            if reading.unit != "kg":
                raise ValueError("力矩换算要求变送器标定单位为 kg，请检查设备单位。")
            return 10.0 ** -reading.decimals
        finally:
            transport.close()


_MAILBOX_LOCK = threading.Lock()


class PLCSdoTransport:
    """Single-client Modbus-to-CoE bridge paired with PLC/SDO_Bridge.il.

    Mailbox addresses are allocated by tools/build_sdo_bridge.py.
    Do not share this mailbox with another HMI/application.
    Network operations begin only when a worker constructs the transport.
    """

    def __init__(self, host, station, port=502, device_id=1, *, client=None,
                 timeout=5.0, clock=time.monotonic, sleep=time.sleep):
        if station not in SLAVE_IDS:
            raise ValueError("未知标定工位。")
        if not _MAILBOX_LOCK.acquire(blocking=False):
            raise SdoBridgeError("另一标定通讯正在使用 PLC，请稍后重试。")
        self._locked = True
        self.client = None
        self.closed = False
        self.failed = False
        self.slave = SLAVE_IDS[station]
        self.device_id = device_id
        self.timeout, self.clock, self.sleep = timeout, clock, sleep
        try:
            self.client = client if client is not None else ModbusTcpClient(
                host, port=port, timeout=0.7, retries=0)
            if not self.client.connect():
                raise SdoBridgeError(f"无法连接 PLC {host}:{port}，请检查网络与 PLC 状态。")
            self._check_identity()
            self._scan_handshake()
            self._idle(recover_completed=True)
        except Exception:
            self.close()
            raise

    def _call(self, method, *args, **kwargs):
        try:
            response = getattr(self.client, method)(*args, device_id=self.device_id, **kwargs)
        except Exception as exc:
            raise SdoBridgeError(f"PLC 通讯失败（{method}）：{exc}") from exc
        if response is None or response.isError():
            raise SdoBridgeError(f"PLC 通讯错误（{method}）：{response}")
        return response

    def _words(self, address, count):
        data = self._call("read_holding_registers", address, count=count).registers
        if len(data) != count:
            raise SdoBridgeError("PLC 返回的寄存器数量不正确。")
        return list(data)

    def _flags(self):
        bits = self._call("read_coils", READ_TRIGGER, count=3).bits
        if len(bits) < 3:
            raise SdoBridgeError("PLC 返回的状态位数量不正确。")
        return list(bits[:3])

    def _coil(self, address, value):
        self._call("write_coil", address, value)

    def _check_identity(self):
        if self._words(IDENTITY, 2) != [MAGIC, VERSION]:
            raise SdoBridgeError(
                "PLC 尚未运行配套的标定通讯程序。请在信捷软件中编译并下载 "
                "PLC/车间测力机_含SDO标定.xdp，然后将 PLC 切换为 RUN。")

    def _scan_handshake(self):
        self._check_identity()
        previous = self._words(CHALLENGE, 2)
        # Different from BOTH previous request and response, including a stale echo.
        token = (previous[1] + 1) & 0xFFFF
        if token == previous[0]:
            token = (token + 1) & 0xFFFF
        self._call("write_registers", CHALLENGE, [token])
        deadline = self.clock() + self.timeout
        while self.clock() < deadline:
            if self._words(ECHO, 1)[0] == token:
                return
            self.sleep(0.02)
        raise SdoBridgeError("PLC 扫描握手超时，请确认 PLC 已处于 RUN 且标定通讯程序正在执行。")

    def _idle(self, recover_completed=False):
        read, write, done = self._flags()
        status = self._words(STATUS, 1)[0]
        if read and write:
            raise SdoBridgeError("PLC 同时存在读写请求，请检查其他通讯客户端。")
        if status in (0, 1) or ((read or write) and not done):
            raise SdoBridgeError("PLC 上一次 SDO 请求尚未结束，请等待完成后重试；不会重复发送。")
        if read or write:
            if not recover_completed:
                raise SdoBridgeError("PLC 标定通讯区被其他请求占用。")
            # A previous disconnected transaction has finished. Release its edge,
            # but do not reuse its result or resend its SDO command.
            self._coil(READ_TRIGGER if read else WRITE_TRIGGER, False)
            self._scan_handshake()
            if any(self._flags()[:2]):
                raise SdoBridgeError("PLC 旧请求未释放。")


    def _transfer(self, index, subindex, size, value=None):
        if value is None:
            if READ_OBJECTS.get((index, subindex)) != size:
                raise ValueError("不支持的标定读取对象或数据长度。")
        else:
            if index != 0x8000 or subindex not in range(1, 6) or size != 4:
                raise ValueError("仅允许写入标定 SDO 指令对象。")
            if type(value) is not int or not 0 <= value <= 0xFFFFFFFF:
                raise ValueError("SDO 写入值必须为 32 位无符号整数。")
            if subindex == 1 and value != 1:
                raise ValueError("标定只允许操作当前变送器的通道 1。")
            if subindex == 5 and value not in (30, 50, 51, 52):
                raise ValueError("不支持的标定指令。")
        if self.closed or self.failed:
            raise SdoBridgeError("本次通讯已结束或失败，请检查设备后重新开始。")
        try:
            self._scan_handshake()
            self._idle()
            self._coil(DONE, False)
            if self._flags()[2]:
                raise SdoBridgeError("PLC 的旧完成标志未清除。")
            data = 0 if value is None else value
            words = [self.slave, index, subindex, size, data & 0xFFFF, data >> 16]
            self._call("write_registers", PARAMETER, words)
            if self._words(PARAMETER, 6) != words:
                raise SdoBridgeError("PLC 请求参数回读不一致，未触发 SDO。")
            trigger = READ_TRIGGER if value is None else WRITE_TRIGGER
            self._coil(trigger, True)  # A lost acknowledgement must NEVER be retried.
            deadline = self.clock() + self.timeout
            while self.clock() < deadline:
                flags = self._flags()
                if flags[2]:
                    result = self._words(PARAMETER, 7)
                    if result[:4] != words[:4] or flags[:2] != [trigger == READ_TRIGGER, trigger == WRITE_TRIGGER]:
                        raise SdoBridgeError("PLC 请求参数被更改，无法确认本次 SDO 结果。")
                    self._coil(trigger, False)
                    # The low state must be seen by a scan before another edge.
                    self._scan_handshake()
                    if any(self._flags()[:2]):
                        raise SdoBridgeError("PLC 请求位未复位。")
                    if result[6] != 2:
                        raise SdoBridgeError(f"SDO 执行失败：{ERRORS.get(result[6], '未知状态')}（{result[6]}）。")
                    return (result[4] | (result[5] << 16)) & ((1 << (size * 8)) - 1)
                self.sleep(0.02)
            raise SdoBridgeError("等待 PLC 的 SDO 完成回执超时；设备可能已执行，未自动重发，请检查后重试。")
        except Exception:
            self.failed = True
            # Leave an in-flight trigger alone. Clearing it here could allow a
            # second operation to reuse the shared data while the first is running.
            raise

    def read(self, index, subindex, size):
        return self._transfer(index, subindex, size)

    def write(self, index, subindex, value, size):
        self._transfer(index, subindex, size, value)

    def close(self):
        if self.closed:
            return
        self.closed = True
        try:
            if self.client is not None:
                self.client.close()
        finally:
            if self._locked:
                self._locked = False
                _MAILBOX_LOCK.release()
