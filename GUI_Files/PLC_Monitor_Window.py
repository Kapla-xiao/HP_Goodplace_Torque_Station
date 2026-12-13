import math

from PySide6.QtCore import QTimer
from PySide6.QtWidgets import QHBoxLayout, QLabel, QLineEdit, QMainWindow, QPushButton, QVBoxLayout, QWidget

from QThread.PLC_Modbus_Thread import FRAME_FIELDS, PLC_Modbus_Thread
from QTools.PLC_Data_Plot import DataPlotWidget


class MonitorWindow(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("PLC 状态 + 变送器数据")
        self.plc_thread = None
        self.mode = "sim"
        self.sim_t = 0.0

        self.ip_edit = QLineEdit("192.168.6.6")
        self.port_edit = QLineEdit("502")
        self.port_edit.setMaximumWidth(70)
        self.simulate_button = QPushButton("仿真")
        self.start_button = QPushButton("连接 PLC")
        self.stop_button = QPushButton("停止")
        self.status_label = QLabel("仿真模式")
        self.plot_widget = DataPlotWidget()

        toolbar = QHBoxLayout()
        toolbar.addWidget(QLabel("IP"))
        toolbar.addWidget(self.ip_edit)
        toolbar.addWidget(QLabel("端口"))
        toolbar.addWidget(self.port_edit)
        toolbar.addWidget(self.simulate_button)
        toolbar.addWidget(self.start_button)
        toolbar.addWidget(self.stop_button)
        toolbar.addStretch()

        central_widget = QWidget()
        layout = QVBoxLayout(central_widget)
        layout.addLayout(toolbar)
        layout.addWidget(self.status_label)
        layout.addWidget(self.plot_widget)
        self.setCentralWidget(central_widget)

        self.simulate_button.clicked.connect(self.start_simulation)
        self.start_button.clicked.connect(self.start_plc)
        self.stop_button.clicked.connect(self.stop_all)

        self.timer = QTimer(self)
        self.timer.timeout.connect(self.on_tick)
        self.start_simulation()

    def start_simulation(self):
        self.stop_plc()
        self.mode = "sim"
        self.sim_t = 0.0
        self.plot_widget.clear_data()
        self.status_label.setText("仿真模式")
        self.timer.start(50)

    def start_plc(self):
        self.stop_all()
        self.mode = "plc"
        self.plot_widget.clear_data()
        ip = self.ip_edit.text().strip() or "192.168.6.6"
        port = int(self.port_edit.text().strip() or 502)
        self.plc_thread = PLC_Modbus_Thread()
        self.plc_thread.ip_address = ip
        self.plc_thread.port = port
        self.plc_thread.frame_signal.connect(self.on_frame)
        self.plc_thread.error_signal.connect(
            lambda message: self.status_label.setText(f"采集停止：{message}"))
        self.plc_thread.if_running = True
        self.plc_thread.start()
        self.status_label.setText(f"PLC {ip}:{port} 采集中…")

    def stop_plc(self):
        thread = self.plc_thread
        self.plc_thread = None
        if thread is None:
            return
        thread.if_running = False
        thread.wait(3000)

    def on_frame(self, frame):
        values = dict(zip(FRAME_FIELDS, frame))
        self.plot_widget.append_data([values["torque"]])
        self.status_label.setText(
            f"可绘图: {values['can_plot']}    准备好: {values['ready']}    "
            f"测力轴 正/反: {values['force_forward']}/{values['force_reverse']}    "
            f"力值原始: {values['force_raw']}    扭矩: {values['torque']:.3f}    "
            f"螺母/Z/测力轴位置: {values['nut_position']}/"
            f"{values['z_position']}/{values['force_axis_position']}"
        )

    def stop_all(self):
        self.timer.stop()
        self.stop_plc()
        self.mode = "idle"
        self.status_label.setText("已停止")

    def on_tick(self):
        if self.mode == "sim":
            self.sim_t += 0.05
            value = math.sin(self.sim_t) * 10
            self.plot_widget.append_data([value])
            self.status_label.setText(
                f"仿真模式    点数: {len(self.plot_widget.values)}    最新: {value:.3f}"
            )
