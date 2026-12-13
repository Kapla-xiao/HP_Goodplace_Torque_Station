import sys
from pathlib import Path

from GUI_Files.UI_Framework import UI_Framework
from PySide6.QtWidgets import QApplication, QWidget
from QTools.Plot_Template import PlotCanvas
from QTools.Plot_Log import PlotLog
from QTools.Force_Recipe import Recipe_Controller
from QTools.Recipe_Table import Recipe_Table
from QTools.Motion_Control import Motion_Control
from QTools.Station_Reset import Station_Reset
from QTools.Transmitter_Calibration import Calibration_Controller
from PLC.PLC_Lib.Transmitter_SDO import PLCSdoTransport, TORQUE_UNIT, read_weight_scale
from collections import deque
from PySide6.QtCore import QPointF, QTimer

from QThread.PLC_Modbus_Thread import FRAME_FIELDS, PLC_Modbus_Thread

PARAMETER_DIR = Path(__file__).resolve().parent / "Parameter"
PLC_MODBUS_RETRY_MS = 2000


class Torque_Adj_V3(UI_Framework):
    recipe_controller = None

    def __init__(self):
        super().__init__()

        # 参数定义
        self.parameter_definition()

        # 控件定义
        self.qtools_definition()

        # 表格定义
        self.table_definition()

        # 线程定义
        self.thread_definition()

        # 运动、标定、复位控制器定义
        self.controller_definition()

        # 按键和编辑事件定义
        self.recipe_button_definition()
        self.recipe_event_definition()
        self.motion_button_definition()

        self.station_reset.update_start_permission()

    # 参数定义
    def parameter_definition(self):
        self.recipe_controller = None
        self.motion_control = None
        self.calibration_controller = None
        self.station_reset = None
        self.Plot_Canvas_1 = None
        self.Plot_Canvas_2 = None
        self.Plot_Canvas_3 = None
        self.plot_canvas_list = []

        self.recipe_table_data_address_1 = PARAMETER_DIR / "Recipe_Table_1.json"
        self.recipe_table_data_address_2 = PARAMETER_DIR / "Recipe_Table_2.json"
        self.recipe_table_data_address_3 = PARAMETER_DIR / "Recipe_Table_3.json"

        # 关窗后不再自动重连采样线程；同一次断线只在日志里提示一次
        self.plc_modbus_closing = False
        self.plc_modbus_error_logged = False


    # 控件定义
    def qtools_definition(self):
        self.plot_definition()
        self.plot_log_definition()


    # 表格定义
    def table_definition(self):
        self.recipe_controller = Recipe_Controller(self)

        ###### 表格1 #########
        self.recipe_table_1 = Recipe_Table(self.recipe_controller, 1, self.recipe_table_data_address_1,
                                         self.Recipe_Table_1)
        self.recipe_table_1.load()

        ###### 表格2 #########
        self.recipe_table_2 = Recipe_Table(self.recipe_controller, 2, self.recipe_table_data_address_2,
                                         self.Recipe_Table_2)
        self.recipe_table_2.load()

        ###### 表格3 #########
        self.recipe_table_3 = Recipe_Table(self.recipe_controller, 3, self.recipe_table_data_address_3,
                                         self.Recipe_Table_3)
        self.recipe_table_3.load()


    # 线程定义及信号绑定
    def thread_definition(self):
        self.plc_modbus_thread_1 = PLC_Modbus_Thread(station=1)
        self.plc_modbus_thread_2 = PLC_Modbus_Thread(station=2)
        self.plc_modbus_thread_3 = PLC_Modbus_Thread(station=3)
        self.plc_modbus_threads = {1: self.plc_modbus_thread_1,
                                   2: self.plc_modbus_thread_2,
                                   3: self.plc_modbus_thread_3}

        # 工位 1 采样线程随软件常驻：只读 PLC 状态并每秒在控制台打印帧率，曲线仍由运动流程绘制。
        # 工位 2、3 尚未接入 PLC，线程只提供标定用的通讯参数，不启动。
        self.plc_modbus_thread_1.frame_signal.connect(self.plc_modbus_frame_1)
        self.plc_modbus_thread_1.error_signal.connect(self.plc_modbus_error_1)
        self.plc_modbus_thread_1.finished.connect(self.plc_modbus_finished_1)
        self.start_plc_modbus_thread_1()


    # 控制器定义
    def controller_definition(self):
        self.motion_control = Motion_Control(self)
        self.motion_controller = self.motion_control
        self.calibration_controller = Calibration_Controller(self, self.create_calibration_transport)
        self.station_reset = Station_Reset(self)
        self.reset_controller = self.station_reset


    # 配方按键定义
    def recipe_button_definition(self):
        self.Add_Step_1.clicked.connect(self.add_step_1_clicked)
        self.Duplicate_Step_1.clicked.connect(self.duplicate_step_1_clicked)
        self.Delete_Step_1.clicked.connect(self.delete_step_1_clicked)
        self.Move_Up_1.clicked.connect(self.move_up_1_clicked)
        self.Move_Down_1.clicked.connect(self.move_down_1_clicked)
        self.Import_Recipe_1.clicked.connect(self.import_recipe_1_clicked)
        self.Export_Recipe_1.clicked.connect(self.export_recipe_1_clicked)
        self.Save_Recipe_1.clicked.connect(self.save_recipe_1_clicked)

        self.Add_Step_2.clicked.connect(self.add_step_2_clicked)
        self.Duplicate_Step_2.clicked.connect(self.duplicate_step_2_clicked)
        self.Delete_Step_2.clicked.connect(self.delete_step_2_clicked)
        self.Move_Up_2.clicked.connect(self.move_up_2_clicked)
        self.Move_Down_2.clicked.connect(self.move_down_2_clicked)
        self.Import_Recipe_2.clicked.connect(self.import_recipe_2_clicked)
        self.Export_Recipe_2.clicked.connect(self.export_recipe_2_clicked)
        self.Save_Recipe_2.clicked.connect(self.save_recipe_2_clicked)

        self.Add_Step_3.clicked.connect(self.add_step_3_clicked)
        self.Duplicate_Step_3.clicked.connect(self.duplicate_step_3_clicked)
        self.Delete_Step_3.clicked.connect(self.delete_step_3_clicked)
        self.Move_Up_3.clicked.connect(self.move_up_3_clicked)
        self.Move_Down_3.clicked.connect(self.move_down_3_clicked)
        self.Import_Recipe_3.clicked.connect(self.import_recipe_3_clicked)
        self.Export_Recipe_3.clicked.connect(self.export_recipe_3_clicked)
        self.Save_Recipe_3.clicked.connect(self.save_recipe_3_clicked)


    # 配方编辑事件定义
    def recipe_event_definition(self):
        self.Torque_Min_1.valueChanged.connect(self.force_limits_1_changed)
        self.Torque_Max_1.valueChanged.connect(self.force_limits_1_changed)
        self.Tickpoint_Torque_Min_1.valueChanged.connect(self.force_limits_1_changed)
        self.Torque_Min_2.valueChanged.connect(self.force_limits_2_changed)
        self.Torque_Max_2.valueChanged.connect(self.force_limits_2_changed)
        self.Tickpoint_Torque_Min_2.valueChanged.connect(self.force_limits_2_changed)
        self.Torque_Min_3.valueChanged.connect(self.force_limits_3_changed)
        self.Torque_Max_3.valueChanged.connect(self.force_limits_3_changed)
        self.Tickpoint_Torque_Min_3.valueChanged.connect(self.force_limits_3_changed)
        self.Recipe_Table_1.itemSelectionChanged.connect(self.recipe_table_1_selection_changed)
        self.Step_Completion_1.currentIndexChanged.connect(self.step_completion_1_changed)
        self.Step_Action_1.currentIndexChanged.connect(self.step_1_changed)
        self.Step_Target_1.valueChanged.connect(self.step_1_changed)
        self.Step_Speed_1.valueChanged.connect(self.step_1_changed)
        self.Step_Force_Target_1.valueChanged.connect(self.step_1_changed)
        self.Step_Force_Speed_1.valueChanged.connect(self.step_1_changed)
        self.Step_Dwell_1.valueChanged.connect(self.step_1_changed)
        self.Step_Sample_1.toggled.connect(self.step_1_changed)
        self.Step_Note_1.textChanged.connect(self.step_1_changed)

        self.Recipe_Table_2.itemSelectionChanged.connect(self.recipe_table_2_selection_changed)
        self.Step_Completion_2.currentIndexChanged.connect(self.step_completion_2_changed)
        self.Step_Action_2.currentIndexChanged.connect(self.step_2_changed)
        self.Step_Target_2.valueChanged.connect(self.step_2_changed)
        self.Step_Speed_2.valueChanged.connect(self.step_2_changed)
        self.Step_Force_Target_2.valueChanged.connect(self.step_2_changed)
        self.Step_Force_Speed_2.valueChanged.connect(self.step_2_changed)
        self.Step_Dwell_2.valueChanged.connect(self.step_2_changed)
        self.Step_Sample_2.toggled.connect(self.step_2_changed)
        self.Step_Note_2.textChanged.connect(self.step_2_changed)

        self.Recipe_Table_3.itemSelectionChanged.connect(self.recipe_table_3_selection_changed)
        self.Step_Completion_3.currentIndexChanged.connect(self.step_completion_3_changed)
        self.Step_Action_3.currentIndexChanged.connect(self.step_3_changed)
        self.Step_Target_3.valueChanged.connect(self.step_3_changed)
        self.Step_Speed_3.valueChanged.connect(self.step_3_changed)
        self.Step_Force_Target_3.valueChanged.connect(self.step_3_changed)
        self.Step_Force_Speed_3.valueChanged.connect(self.step_3_changed)
        self.Step_Dwell_3.valueChanged.connect(self.step_3_changed)
        self.Step_Sample_3.toggled.connect(self.step_3_changed)
        self.Step_Note_3.textChanged.connect(self.step_3_changed)


    # 运动按键定义
    def motion_button_definition(self):
        self.Start_1.clicked.connect(self.run_flow_1_clicked)
        self.Reset_1.clicked.connect(self.station_reset.start)
        self.Stop_1.clicked.connect(self.stop_motion_1_clicked)
        self.Run_Step_1.clicked.connect(self.run_step_1_clicked)
        self.Run_Flow_1.clicked.connect(self.run_flow_1_clicked)
        self.Stop_Motion_1.clicked.connect(self.stop_motion_1_clicked)
        self.Run_Step_2.setEnabled(False)
        self.Run_Flow_2.setEnabled(False)
        self.Stop_Motion_2.setEnabled(False)
        self.Station_Reset_2.setEnabled(False)
        self.Station_Reset_2.setToolTip("该工位尚未接入 PLC")
        self.Run_Step_3.setEnabled(False)
        self.Run_Flow_3.setEnabled(False)
        self.Stop_Motion_3.setEnabled(False)
        self.Station_Reset_3.setEnabled(False)
        self.Station_Reset_3.setToolTip("该工位尚未接入 PLC")
        for station in (2, 3):
            for name in ("Start", "Reset", "Stop"):
                button = getattr(self, f"{name}_{station}")
                button.setEnabled(False)
                button.setToolTip("该工位尚未接入 PLC")


    # 曲线控件定义
    def plot_definition(self):
        self.Plot_Canvas_1 = self.create_plot_canvas(self.Plot_Graph_1)
        self.plot_1_data = deque(maxlen=20000)
        self.plot_1_times = deque(maxlen=20000)
        self.plot_1_breaks = deque(maxlen=20000)
        self.plot_1_used = deque(maxlen=20000)
        self.Run_Time_1.setText("0.0 s")
        self.State_And_Result_1.setText("待机")

        ###### 工位2 #########
        self.Plot_Canvas_2 = self.create_plot_canvas(self.Plot_Graph_2)
        self.plot_2_data = deque(maxlen=20000)
        self.plot_2_times = deque(maxlen=20000)
        self.Run_Time_2.setText("0.0 s")
        self.State_And_Result_2.setText("待机")

        ###### 工位3 #########
        self.Plot_Canvas_3 = self.create_plot_canvas(self.Plot_Graph_3)
        self.plot_3_data = deque(maxlen=20000)
        self.plot_3_times = deque(maxlen=20000)
        self.Run_Time_3.setText("0.0 s")
        self.State_And_Result_3.setText("待机")


    # 日志控件定义
    def plot_log_definition(self):
        self.plot_log_1 = PlotLog(self.Plot_Log_1)
        self.plot_log_2 = PlotLog(self.Plot_Log_2)
        self.plot_log_3 = PlotLog(self.Plot_Log_3)
        self.plot_logs = {1: self.plot_log_1, 2: self.plot_log_2, 3: self.plot_log_3}


    def create_calibration_transport(self, station):
        # Invoked only in a worker after a user action. Each SDO
        # session owns its socket; sampling's pymodbus client is never shared.
        thread = self.plc_modbus_threads[station]
        return PLCSdoTransport(thread.ip_address, station, port=thread.port,
                               device_id=thread.device_id)

    def read_sampling_weight_scale(self, station):
        return read_weight_scale(self.create_calibration_transport, station)

    # 启动和断线重连共用
    def start_plc_modbus_thread_1(self):
        if self.plc_modbus_closing or self.plc_modbus_thread_1.isRunning():
            return
        self.plc_modbus_thread_1.if_running = True
        self.plc_modbus_thread_1.start()


    def create_plot_canvas(self, host):
        canvas = PlotCanvas(host)
        canvas.set_show_points(False)
        canvas.set_axis_labels("t (s)", f"T ({TORQUE_UNIT})")
        host.layout().addWidget(canvas)
        return canvas


    def render_station_plot(self, station, unit=TORQUE_UNIT):
        """Publish the same trace format for independent sampling and motion sampling."""
        if station == 1:
            points = [QPointF(float(t), float(value)) for t, value in zip(self.plot_1_times, self.plot_1_data)]
            series = {"name": f"全部力值 ({unit})", "points": points,
                      "show_points": len(points) == 1,
                      "breaks": {i for i, flag in enumerate(self.plot_1_breaks) if flag}}
            used_points = []
            used_breaks = set()
            previous_used = False
            for point, applied, interrupted in zip(points, self.plot_1_used, self.plot_1_breaks):
                if applied:
                    if used_points and (not previous_used or interrupted):
                        used_breaks.add(len(used_points))
                    used_points.append(point)
                previous_used = applied
            used = {"name": "应用力值", "points": used_points, "breaks": used_breaks,
                    "show_lines": True, "show_points": False, "color_role": "used"}
            self.Plot_Canvas_1.set_series([series, used])
        elif station == 2:
            points = [QPointF(float(t), float(value)) for t, value in zip(self.plot_2_times, self.plot_2_data)]
            series = {"name": f"工位 2 扭矩 ({unit})", "points": points}
            self.Plot_Canvas_2.set_series([series])
        elif station == 3:
            points = [QPointF(float(t), float(value)) for t, value in zip(self.plot_3_times, self.plot_3_data)]
            series = {"name": f"工位 3 扭矩 ({unit})", "points": points}
            self.Plot_Canvas_3.set_series([series])


    #######################################################
    ########################按键定义########################
    #######################################################

    def add_step_1_clicked(self):
        self.recipe_table_1.add_step()

    def duplicate_step_1_clicked(self):
        self.recipe_table_1.duplicate_step()

    def delete_step_1_clicked(self):
        self.recipe_table_1.delete_step()

    def move_up_1_clicked(self):
        self.recipe_table_1.move_up()

    def move_down_1_clicked(self):
        self.recipe_table_1.move_down()

    def import_recipe_1_clicked(self):
        self.recipe_table_1.import_recipe()

    def export_recipe_1_clicked(self):
        self.recipe_table_1.export_recipe()

    def force_limits_1_changed(self):
        self.recipe_controller.update_limits(1)

    def force_limits_2_changed(self):
        self.recipe_controller.update_limits(2)

    def force_limits_3_changed(self):
        self.recipe_controller.update_limits(3)

    def save_recipe_1_clicked(self):
        self.recipe_table_1.save()

    def recipe_table_1_selection_changed(self):
        self.recipe_controller.select_step(1)

    def step_completion_1_changed(self):
        self.recipe_controller.edit_completion(1)

    def step_1_changed(self):
        self.recipe_controller.edit_step(1)

    def add_step_2_clicked(self):
        self.recipe_table_2.add_step()

    def duplicate_step_2_clicked(self):
        self.recipe_table_2.duplicate_step()

    def delete_step_2_clicked(self):
        self.recipe_table_2.delete_step()

    def move_up_2_clicked(self):
        self.recipe_table_2.move_up()

    def move_down_2_clicked(self):
        self.recipe_table_2.move_down()

    def import_recipe_2_clicked(self):
        self.recipe_table_2.import_recipe()

    def export_recipe_2_clicked(self):
        self.recipe_table_2.export_recipe()

    def save_recipe_2_clicked(self):
        self.recipe_table_2.save()

    def recipe_table_2_selection_changed(self):
        self.recipe_controller.select_step(2)

    def step_completion_2_changed(self):
        self.recipe_controller.edit_completion(2)

    def step_2_changed(self):
        self.recipe_controller.edit_step(2)

    def add_step_3_clicked(self):
        self.recipe_table_3.add_step()

    def duplicate_step_3_clicked(self):
        self.recipe_table_3.duplicate_step()

    def delete_step_3_clicked(self):
        self.recipe_table_3.delete_step()

    def move_up_3_clicked(self):
        self.recipe_table_3.move_up()

    def move_down_3_clicked(self):
        self.recipe_table_3.move_down()

    def import_recipe_3_clicked(self):
        self.recipe_table_3.import_recipe()

    def export_recipe_3_clicked(self):
        self.recipe_table_3.export_recipe()

    def save_recipe_3_clicked(self):
        self.recipe_table_3.save()

    def recipe_table_3_selection_changed(self):
        self.recipe_controller.select_step(3)

    def step_completion_3_changed(self):
        self.recipe_controller.edit_completion(3)

    def step_3_changed(self):
        self.recipe_controller.edit_step(3)

    def run_step_1_clicked(self):
        self.motion_control.start(single=True)

    def run_flow_1_clicked(self):
        self.motion_control.start()

    def stop_motion_1_clicked(self):
        self.motion_control.stop()

    def plc_modbus_frame_1(self, frame):
        self.plc_modbus_error_logged = False
        self.Current_F_1.setText(f"当前力值：{frame[FRAME_FIELDS.index('torque')]:.3f} {TORQUE_UNIT}")

    def plc_modbus_error_1(self, message):
        self.Current_F_1.setText(f"当前力值：-- {TORQUE_UNIT}")
        if not self.plc_modbus_error_logged:
            self.plc_modbus_error_logged = True
            self.plot_log_1.error(f"{message} 采样线程将每 {PLC_MODBUS_RETRY_MS / 1000:g} 秒自动重连。")

    def plc_modbus_finished_1(self):
        if not self.plc_modbus_closing:
            QTimer.singleShot(PLC_MODBUS_RETRY_MS, self.start_plc_modbus_thread_1)

    def switch_language(self, language_code):
        # retranslateUi 会恢复 Designer 默认文字，重绘时不能写回配方数据。
        controller = self.recipe_controller
        if controller is None:
            super().switch_language(language_code)
            return
        live_labels = {}
        enabled_controls = {widget: widget.isEnabled() for widget in self.findChildren(QWidget)}
        for station in (1, 2, 3):
            for name in ("Current_F", "Run_Time_Label", "Run_Time", "State_And_Result"):
                label = getattr(self, f"{name}_{station}")
                live_labels[label] = label.text()
        controller.loading = True
        try:
            super().switch_language(language_code)
        finally:
            controller.loading = False
            for widget, enabled in enabled_controls.items():
                widget.setEnabled(enabled)
        self.recipe_table_1.show_recipe()
        self.recipe_table_2.show_recipe()
        self.recipe_table_3.show_recipe()
        for station in (1, 2, 3):
            controller.status(station, controller.status_messages[station])
        for label, text in live_labels.items():
            label.setText(text)

    def closeEvent(self, event):
        # 设备运动或标定未结束时不允许直接关窗：先让 Z 轴回零 / 停止运动，等用户确认后再关。
        calibration = self.calibration_controller
        if calibration.dialog.isVisible():
            calibration.dialog.close()
            event.ignore()
            return
        if self.motion_control.busy:
            self.motion_control.stop()
            event.ignore()
            return
        self.plc_modbus_closing = True
        for thread in self.plc_modbus_threads.values():
            thread.if_running = False
        self.station_reset.monitor.set_start_enabled(False)
        self.station_reset.monitor.cancel.set()
        self.station_reset.monitor.wait(1000)
        for thread in self.plc_modbus_threads.values():
            thread.wait(3000)
        super().closeEvent(event)


if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = Torque_Adj_V3()
    window.show()
    sys.exit(app.exec())
