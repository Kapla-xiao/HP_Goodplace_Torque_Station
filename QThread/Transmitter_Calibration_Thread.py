"""Run one transmitter calibration action (zero / gain / read / probe) off the GUI thread."""
from PySide6.QtCore import QThread, Signal

from PLC.PLC_Lib.Transmitter_SDO import CalibrationEngine


class Transmitter_Calibration_Thread(QThread):
    result = Signal(bool, str, object)

    def __init__(self, factory, settings, action, weight=0, parent=None):
        super().__init__(parent)
        self.factory, self.settings, self.action, self.weight = factory, settings, action, weight

    def run(self):
        transport = None
        try:
            transport = self.factory(self.settings.station)
            engine = CalibrationEngine(transport)
            if self.action == "zero":
                engine.zero(self.settings)
                message = "零点标定成功。请挂上砝码，输入砝码值并等待稳定。"
            elif self.action == "gain":
                engine.gain(self.settings, self.weight)
                message = "变送器已确认增益标定成功。请读取当前值，并卸载、重新加载砝码复核。"
            elif self.action in ("read", "probe"):
                self.result.emit(True, "已读取设备当前值。", engine.reading())
                return
            else:
                raise ValueError("未知标定操作。")
            # A read failure after a confirmed calibration must not disguise its outcome.
            self.result.emit(True, message, None)
        except Exception as exc:
            self.result.emit(False, str(exc), None)
        finally:
            if transport is not None:
                try:
                    transport.close()
                except Exception:
                    pass
