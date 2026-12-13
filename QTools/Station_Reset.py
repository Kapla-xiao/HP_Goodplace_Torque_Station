"""Station 1 Setting reset and physical X4 reset/X1 full-flow integration."""
from PySide6.QtCore import QTimer
from QThread.PLC_Reset_Thread import PLC_Reset_Thread
from PLC.PLC_Lib.PLC_Status import RESET_STATES


class Station_Reset:
    def __init__(self, window):
        self.window=window
        self.worker=None
        self.pending=False
        self.physical_active=False
        self.last_event=None
        window.Station_Reset_1.clicked.connect(self.start)
        endpoint=window.plc_modbus_thread_1
        self.monitor=PLC_Reset_Thread(endpoint.ip_address,port=endpoint.port,device_id=endpoint.device_id,
                                      parent=window,monitor_only=True)
        self.monitor.status.connect(self.observed)
        self.monitor.start_pressed.connect(self.external_start)
        self.monitor.start()

    def update_start_permission(self):
        w=self.window
        calibration=w.calibration_controller
        enabled=(not self.monitor.cancel.is_set() and not self.busy and w.motion_control.worker is None
                 and not (calibration and (calibration.busy or calibration.dialog.isVisible())))
        self.monitor.set_start_enabled(enabled)
        w.Start_1.setEnabled(enabled)

    def update_reset_buttons(self):
        self.window.Reset_1.setEnabled(not self.busy)
        self.window.Station_Reset_1.setEnabled(not self.busy)

    def external_start(self,status,epoch):
        # Consume each event immediately. Busy/old queued events are discarded, never deferred.
        self.update_start_permission()
        if self.monitor.start_permission()!=(True,epoch) or not status.ready or status.resetting:
            return
        self.window.plot_log_1.info('收到实体 X1 启动：执行工位1连动（全流程）一轮。')
        self.window.run_flow_1_clicked()

    @property
    def busy(self):
        return self.pending or self.worker is not None or self.physical_active

    def message(self,text):
        self.window.Station_Reset_1.setToolTip(text)
        self.window.Reset_1.setToolTip(text)
        if self.busy:
            self.window.State_And_Result_1.setText('复位中')
            self.window.State_And_Result_1.setToolTip(text)

    def observed(self,status):
        if status is None:
            self.message('工位1复位状态读取失败，请检查 PLC 连接。')
            return  # do not unlock a possibly active reset on communication loss
        changed=self.last_event is not None and status.reset_event!=self.last_event
        self.last_event=status.reset_event
        was_active=self.physical_active
        self.physical_active=status.resetting
        self.message('工位1 · '+RESET_STATES[status.reset_stage]+f'（原因码 {status.reset_error}）')
        if was_active and not status.resetting:
            self.window.State_And_Result_1.setText(RESET_STATES[status.reset_stage])
            self.window.State_And_Result_1.setToolTip(self.window.Station_Reset_1.toolTip())
        if status.resetting or changed:
            w=self.window
            w.motion_control.step_context=None
            if w.motion_control.worker is not None:
                w.motion_control.worker.request_reset_handoff()
            calibration=w.calibration_controller
            if calibration is not None and (calibration.busy or calibration.dialog.isVisible()):
                calibration.station_reset_interrupted()
        self.update_reset_buttons()
        if status.resetting or was_active:
            self.window.motion_control.lock(self.busy or self.window.motion_control.worker is not None)
        self.update_start_permission()

    def start(self):
        if self.busy:return
        w=self.window
        calibration=w.calibration_controller
        if calibration is not None and (calibration.busy or calibration.dialog.isVisible()):
            self.message('请先退出标定，再复位工位1。')
            return
        self.pending=True
        self.update_start_permission()
        self.update_reset_buttons()
        w.motion_control.step_context=None
        if w.motion_control.worker is not None:
            w.motion_control.stop_requested=True
            w.motion_control.worker.request_stop()
        self.message('工位1 · 正在结束当前流程，随后请求 PLC 复位…')
        self._launch_when_idle()

    def _launch_when_idle(self):
        if not self.pending:return
        w=self.window
        if w.motion_control.worker is not None:
            QTimer.singleShot(30,self._launch_when_idle)
            return
        self.pending=False
        self.launch()

    def launch(self,cancel_only=False):
        w=self.window
        endpoint=w.plc_modbus_thread_1
        self.worker=PLC_Reset_Thread(endpoint.ip_address,port=endpoint.port,device_id=endpoint.device_id,
                                       parent=w,cancel_only=cancel_only)
        self.worker.status.connect(self.observed)
        self.worker.result.connect(self.result)
        self.worker.finished.connect(self.finished)
        w.motion_control.lock(True)
        self.update_reset_buttons()
        self.worker.start()

    def stop(self):
        self.pending=False
        if self.worker is not None:self.worker.cancel.set()
        elif self.physical_active:self.launch(cancel_only=True)
        elif self.window.motion_control.worker is None:
            self.window.motion_control.lock(False)
            self.update_reset_buttons()

    def result(self,success,text):
        self.message('工位1 · '+text)
        self.window.State_And_Result_1.setText('复位完成' if success else '复位未完成')
        self.window.State_And_Result_1.setToolTip(text)
        self.window.plot_log_1.info(text) if success else self.window.plot_log_1.error(text)

    def finished(self):
        worker,self.worker=self.worker,None
        if worker is not None:worker.deleteLater()
        self.window.motion_control.lock(self.busy)
        self.update_reset_buttons()
