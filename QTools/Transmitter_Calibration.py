"""Settings-page calibration wizard: Z positioning, dialog state and worker lifecycle."""
from PySide6.QtCore import QObject, QTimer

from PLC.PLC_Lib.Transmitter_SDO import CalibrationSettings
from QThread.Transmitter_Calibration_Thread import Transmitter_Calibration_Thread


class Calibration_Controller(QObject):
    """Bind the Settings wizard, Z positioning and calibration worker on the GUI thread."""

    def __init__(self, window, transport_factory=None):
        # The dialog imports protocol constants; defer this import to avoid a cycle.
        from GUI_Files.Calibration_Dialog import CalibrationDialog

        super().__init__(window)
        self.window = window
        self.factory = transport_factory
        self.worker = None
        self.session = None
        self.positioning = False
        self.returning = False
        self.return_required = False
        self.phase = "idle"
        self.message = ""
        self.entry_station = 1
        self.dialog = CalibrationDialog(window, self)
        w = self.dialog
        self.entry_buttons = {getattr(window, f"Calibration_Open_{station}"): station
                              for station in (1, 2, 3)}
        for button in self.entry_buttons:
            button.clicked.connect(self.open_dialog)
        self.dialog.finished.connect(self.dialog_finished)
        w.Calibration_Start.clicked.connect(self.start)
        w.Calibration_Connect.clicked.connect(self.probe)
        w.Calibration_Apply.clicked.connect(self.apply)
        w.Calibration_Read.clicked.connect(self.read)
        w.Calibration_Reset.clicked.connect(self.reset)
        w.Calibration_Unloaded.toggled.connect(self.update_controls)
        w.Calibration_Loaded.toggled.connect(self.update_controls)
        for name in ("Station", "Unit", "Division"):
            getattr(w, "Calibration_" + name).currentIndexChanged.connect(self.config_changed)
        w.Calibration_Capacity.valueChanged.connect(self.config_changed)
        w.Calibration_Weight.valueChanged.connect(self.update_controls)
        self.timer = QTimer(self)
        self.timer.setInterval(250)
        self.timer.timeout.connect(self.update_controls)
        self.timer.start()
        self.reset()

    def open_dialog(self):
        if self.positioning or self.returning:
            return
        if self.dialog.isVisible() or self.busy:
            self.show_dialog()
            return
        self.entry_station = self.entry_buttons.get(self.sender(), self.entry_station)
        if self.machine_busy():
            self.entry_status("请先停止运动，再进行标定。")
            return
        self._station_reset_interrupted = False
        motion = getattr(self.window, "motion_controller", None)
        if motion is None:
            self.entry_status("Z 轴运动通讯未配置，无法进行标定前定位。")
            return
        self.reset()
        self.dialog.Calibration_Station.setCurrentIndex(self.entry_station - 1)
        self.positioning = True
        self.entry_status("标定准备：Z 轴正在移动到 -2400，等待到位确认；可点击工位 1 的“停止工位”取消。")
        self.update_controls()
        try:
            motion.move_calibration_z(-2400, self.position_finished)
        except Exception as exc:
            self.position_finished(False, str(exc))

    def entry_status(self, text):
        getattr(self.window, f"Calibration_Open_{self.entry_station}").setToolTip(text)
        logs = getattr(self.window, "plot_logs", {})
        if self.entry_station in logs:
            logs[self.entry_station].info(text)
        self.status(text)

    def position_finished(self, success, text):
        if getattr(self, '_station_reset_interrupted', False):
            success, text = False, '工位1复位已中断标定定位。'
        self.positioning = False
        if success:
            self.return_required = True
            self.reset()
            self.entry_status("Z 轴已到达 -2400。" + self.message)
            self.show_dialog()
        else:
            self.entry_status("标定前定位未完成：" + text + " 未进入标定，请检查后重新点击“标定”。")
        self.update_controls()

    def dialog_finished(self, _result):
        self.reset()
        if not self.return_required:
            return
        self.return_required = False  # Each exit may launch at most one return move.
        self.returning = True
        self.entry_status("已退出标定：Z 轴正在回到 0，等待到位确认；可点击工位 1 的“停止工位”取消。")
        self.update_controls()
        try:
            self.window.motion_controller.move_calibration_z(0, self.return_finished)
        except Exception as exc:
            self.return_finished(False, str(exc))

    def return_finished(self, success, text):
        self.returning = False
        if success:
            self.entry_status("已退出标定，Z 轴已回到 0。")
        else:
            self.entry_status("已退出标定，但 Z 轴回到 0 未完成：" + text + " 请检查轴状态。")
        self.update_controls()

    def show_dialog(self):
        self.dialog.open()
        self.dialog.raise_()
        self.dialog.activateWindow()

    @property
    def busy(self):
        # Also reserve the machine while the user is loading the calibration weight.
        return self.positioning or self.returning or self.worker is not None or self.session is not None

    def set_transport_factory(self, factory):
        if self.busy:
            raise RuntimeError("请先结束当前标定流程。")
        self.factory = factory
        self.reset()

    def machine_busy(self):
        w = self.window
        motion = getattr(w, "motion_controller", None)
        return bool(motion and motion.busy)

    def settings(self):
        w = self.dialog
        return CalibrationSettings(w.Calibration_Station.currentIndex() + 1,
                                   w.Calibration_Unit.currentText(), w.Calibration_Division.currentText(),
                                   w.Calibration_Capacity.value())

    def status(self, text):
        self.message = text
        self.dialog.Calibration_Status.setText(text)

    def config_changed(self, *_):
        if self.busy:
            return
        w = self.dialog
        suffix = " " + w.Calibration_Unit.currentText()
        w.Calibration_Capacity.setSuffix(suffix)
        w.Calibration_Weight.setSuffix(suffix)
        w.Calibration_Reading.setText("设备读数：--")
        w.Calibration_Unloaded.setChecked(False)
        self.update_controls()

    def update_controls(self, *_):
        w = self.dialog
        reset = getattr(self.window,'reset_controller',None)
        if reset is not None:
            reset.update_start_permission()
        for name in ("Calibration_Open_1", "Calibration_Open_2", "Calibration_Open_3"):
            entry = getattr(self.window, name)
            entry.setEnabled(not (self.positioning or self.returning))
            entry.setText("回程中…" if self.returning else "定位中…" if self.positioning else "标定")
        available = self.factory is not None and not self.machine_busy()
        working = self.worker is not None
        w.Calibration_Config.setEnabled(not self.busy)
        w.Calibration_Unloaded.setEnabled(not self.busy)
        # The entry and first action remain usable without a transport so a click
        # explains the missing connection instead of leaving a silent disabled button.
        w.Calibration_Start.setEnabled(not self.busy and w.Calibration_Unloaded.isChecked())
        w.Calibration_Start.setToolTip("确认空载后执行零点标定；成功后进入挂砝码步骤。")
        loading = self.phase == "loading" and not working
        w.Calibration_Weight.setEnabled(loading)
        w.Calibration_Loaded.setEnabled(loading)
        w.Calibration_Apply.setEnabled(available and loading and w.Calibration_Loaded.isChecked()
                                       and w.Calibration_Weight.value() > 0)
        w.Calibration_Read.setEnabled(available and not working)
        w.Calibration_Reset.setEnabled(not working)
        w.Calibration_Close.setEnabled(not working)
        w.Calibration_Connect.setEnabled(not self.busy)
        w.Calibration_Status.setText(self.message)

    def reset(self):
        if self.worker is not None or self.positioning or self.returning:
            return
        self.session = None
        self.phase = "idle"
        self.dialog.show_step(0)
        self.dialog.Calibration_Loaded.setChecked(False)
        self.dialog.Calibration_Weight.setValue(0)
        self.config_changed()
        self.status("可先点击“检查连接”。确认空载后点击“下一步：标定零点”。" if self.factory else
                    "待接入标定通讯，暂不能执行设备标定。")
        self.update_controls()

    def start(self):
        if self.busy or not self.dialog.Calibration_Unloaded.isChecked():
            return
        try:
            settings = self.settings()
            settings.validate()
        except ValueError as exc:
            self.status(str(exc))
            return
        if self.launch("zero", settings):
            self.session = settings
            self.update_controls()

    def apply(self):
        if self.phase != "loading" or self.session is None or not self.dialog.Calibration_Loaded.isChecked():
            return
        weight = self.dialog.Calibration_Weight.value()
        try:
            self.session.validate(weight)
        except ValueError as exc:
            self.status(str(exc))
            return
        self.launch("gain", self.session, weight)

    def read(self):
        self.launch("read", self.session or self.settings())

    def probe(self):
        if not self.busy:
            self.launch("probe", self.settings())

    def launch(self, action, settings, weight=0):
        if self.worker is not None:
            return False
        if self.factory is None:
            self.status("标定通讯尚未接入，无法向设备写入参数。请接通标定通讯后重试；设备尚未清零。")
            return False
        if self.machine_busy():
            self.status("请先停止运动，再进行标定。")
            return False
        worker = Transmitter_Calibration_Thread(self.factory, settings, action, weight, parent=self)
        self.worker = worker
        worker.result.connect(self.result)
        worker.finished.connect(self.finished)
        self.status({"zero": "正在设置参数并标定零点…", "gain": "正在写入砝码值并标定…",
                     "read": "正在读取设备当前值…", "probe": "正在检查 PLC 与变送器通讯…"}[action])
        self.update_controls()
        worker.start()
        return True

    def result(self, success, message, reading):
        if getattr(self, '_station_reset_interrupted', False):
            self.phase = 'failed'
            self.session = None
            self.status('工位1复位已中断标定，请检查设备状态并重新开始标定。')
            return
        action = self.worker.action
        if success:
            if action == "zero":
                self.phase = "loading"
                settings = self.session
                self.dialog.Calibration_Load_Help.setText(
                    f"工位 {settings.station} 零点标定成功。请挂上砝码，等待稳定后输入砝码值（{settings.unit}）。\n"
                    f"最大称量：{settings.capacity:g} {settings.unit}，建议使用满量程 25% 以上的砝码。")
                self.dialog.show_step(1)
            elif action == "gain":
                self.phase = "complete"
                self.dialog.show_step(2)
            elif reading is not None:
                stability = "稳定" if reading.stable else "不稳定"
                self.dialog.Calibration_Reading.setText(
                    f"设备读数：{reading.value:.{reading.decimals}f} {reading.unit} · {stability}")
                if action == "probe":
                    message = (f"通讯正常 · 当前值 {reading.value:.{reading.decimals}f} {reading.unit} · {stability}。"
                               "确认空载后可进行零点标定。")
        elif action in ("read", "probe"):
            self.dialog.Calibration_Reading.setText("设备读数：读取失败")
            message = ("连接检查失败：" if action == "probe" else "读取失败：") + message
            if self.phase == "complete":
                message += " 本次标定已获设备确认，可点击“读取当前值”重试。"
        else:
            # Even after a timeout the device may have changed. Force a new zero cycle.
            self.phase = "failed"
            self.session = None
            self.dialog.Calibration_Unloaded.setChecked(False)
            self.dialog.Calibration_Loaded.setChecked(False)
            self.dialog.Calibration_Reading.setText("设备读数：--")
            self.dialog.show_step(0)
            message += " 请检查设备实际状态，卸载后重新开始；已写入参数不会自动恢复。"
        self.status(message)

    def finished(self):
        worker, self.worker = self.worker, None
        if worker is not None:
            worker.deleteLater()
        self.update_controls()
        if getattr(self, '_station_reset_interrupted', False):
            self.return_required = False
            self.dialog.reject()
            return
        if worker is not None and worker.action == "gain" and self.phase == "complete":
            self.read()

    def station_reset_interrupted(self):
        self._station_reset_interrupted = True
        self.return_required = False
        self.session = None
        self.phase = 'failed'
        self.entry_status('工位1复位已接管运动，标定中断；请待复位结束后重新标定。')
        if self.worker is None:
            self.dialog.reject()
