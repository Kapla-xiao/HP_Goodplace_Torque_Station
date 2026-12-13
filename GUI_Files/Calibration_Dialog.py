"""Compact, modal three-step transmitter calibration dialog."""
from PySide6.QtCore import Qt
from PySide6.QtWidgets import (QCheckBox, QComboBox, QDialog, QDoubleSpinBox,
                              QFormLayout, QGroupBox, QHBoxLayout, QLabel,
                              QPushButton, QStackedWidget, QVBoxLayout, QWidget)

from PLC.PLC_Lib.Transmitter_SDO import DIVISIONS, UNITS


class CalibrationDialog(QDialog):
    def __init__(self, parent, controller):
        super().__init__(parent)
        self.controller = controller
        self.setObjectName("Calibration_Dialog")
        self.setWindowTitle("变送器标定")
        self.setWindowModality(Qt.WindowModality.WindowModal)
        self.setModal(True)
        self.setFont(parent.Station_Page_1.font())
        self.resize(620, 490)
        body = QVBoxLayout(self)
        body.setContentsMargins(24, 20, 24, 20)
        body.setSpacing(14)
        self.Calibration_Step = QLabel()
        heading_font = self.font()
        heading_font.setPointSize(16)
        heading_font.setBold(True)
        self.Calibration_Step.setFont(heading_font)
        body.addWidget(self.Calibration_Step)
        self.Calibration_Steps = QStackedWidget()
        body.addWidget(self.Calibration_Steps, 1)

        first = QWidget()
        first_layout = QVBoxLayout(first)
        first_layout.setContentsMargins(0, 0, 0, 0)
        intro = QLabel("卸下砝码，保持传感器空载。确认参数和读数稳定后，进行零点标定。")
        intro.setWordWrap(True)
        first_layout.addWidget(intro)
        self.Calibration_Config = QGroupBox("标定参数")
        form = QFormLayout(self.Calibration_Config)
        self.Calibration_Station = QComboBox()
        self.Calibration_Station.addItems(["工位 1", "工位 2", "工位 3"])
        self.Calibration_Unit = QComboBox()
        self.Calibration_Unit.addItems(list(UNITS))
        self.Calibration_Unit.setCurrentText("kg")
        self.Calibration_Division = QComboBox()
        self.Calibration_Division.addItems(DIVISIONS)
        self.Calibration_Division.setCurrentText("0.01")
        self.Calibration_Capacity = self.spin(20)
        self.Calibration_Capacity.setMinimum(0.0001)
        for label, control in (("工位", self.Calibration_Station), ("显示单位", self.Calibration_Unit),
                               ("分度", self.Calibration_Division), ("最大称量", self.Calibration_Capacity)):
            form.addRow(label, control)
        first_layout.addWidget(self.Calibration_Config)
        note = QLabel("以上参数会随零点标定写入设备。选择 N 时，砝码值应填写对应的力值。")
        note.setWordWrap(True)
        first_layout.addWidget(note)
        self.Calibration_Connect = QPushButton("检查连接")
        first_layout.addWidget(self.Calibration_Connect)
        self.Calibration_Unloaded = QCheckBox("已确认空载，读数稳定")
        first_layout.addWidget(self.Calibration_Unloaded)
        self.Calibration_Start = QPushButton("下一步：标定零点")
        first_layout.addWidget(self.Calibration_Start)
        first_layout.addStretch()
        self.Calibration_Steps.addWidget(first)

        second = QWidget()
        second_layout = QVBoxLayout(second)
        second_layout.setContentsMargins(0, 0, 0, 0)
        self.Calibration_Load_Help = QLabel()
        self.Calibration_Load_Help.setWordWrap(True)
        second_layout.addWidget(self.Calibration_Load_Help)
        weight_form = QFormLayout()
        self.Calibration_Weight = self.spin(0)
        weight_form.addRow("砝码值", self.Calibration_Weight)
        second_layout.addLayout(weight_form)
        self.Calibration_Loaded = QCheckBox("已挂好砝码，读数稳定")
        second_layout.addWidget(self.Calibration_Loaded)
        self.Calibration_Apply = QPushButton("下一步：确认砝码并标定")
        second_layout.addWidget(self.Calibration_Apply)
        second_layout.addStretch()
        self.Calibration_Steps.addWidget(second)

        third = QWidget()
        third_layout = QVBoxLayout(third)
        third_layout.setContentsMargins(0, 0, 0, 0)
        note = QLabel("设备已确认标定成功。请核对显示值，再卸载检查零点，重新加载砝码复核。")
        note.setWordWrap(True)
        third_layout.addWidget(note)
        self.Calibration_Reading = QLabel("设备读数：--")
        self.Calibration_Reading.setFont(heading_font)
        self.Calibration_Reading.setWordWrap(True)
        third_layout.addWidget(self.Calibration_Reading)
        self.Calibration_Read = QPushButton("读取当前值")
        third_layout.addWidget(self.Calibration_Read)
        third_layout.addStretch()
        self.Calibration_Steps.addWidget(third)

        self.Calibration_Status = QLabel()
        self.Calibration_Status.setWordWrap(True)
        self.Calibration_Status.setMinimumHeight(48)
        body.addWidget(self.Calibration_Status)
        note = QLabel("退出标定后 Z 轴自动回到 0。取消或重新开始不会恢复已写入设备的参数。")
        note.setWordWrap(True)
        note.setWordWrap(True)
        body.addWidget(note)
        footer = QHBoxLayout()
        self.Calibration_Reset = QPushButton("重新开始")
        footer.addWidget(self.Calibration_Reset)
        footer.addStretch()
        self.Calibration_Close = QPushButton("取消")
        self.Calibration_Close.clicked.connect(self.reject)
        footer.addWidget(self.Calibration_Close)
        body.addLayout(footer)
        # Enter must not accidentally trigger a calibration while editing a number.
        for button in self.findChildren(QPushButton):
            button.setAutoDefault(False)
            button.setMinimumHeight(34)

    @staticmethod
    def spin(value):
        control = QDoubleSpinBox()
        control.setDecimals(4)
        control.setRange(0, 8000000)
        control.setValue(value)
        control.setKeyboardTracking(False)
        return control

    def show_step(self, index):
        self.Calibration_Steps.setCurrentIndex(index)
        self.Calibration_Step.setText(("1 / 3  ·  空载与零点", "2 / 3  ·  挂砝码", "3 / 3  ·  标定结果")[index])
        self.Calibration_Close.setText("完成" if index == 2 else "取消")
        self.Calibration_Reset.setVisible(index != 0)

    def can_close(self):
        if self.controller.worker is not None:
            self.controller.status("正在等待设备执行结果，请待通讯结束后再关闭。")
            return False
        return True

    def done(self, result):
        if self.can_close():
            super().done(result)

    def reject(self):
        if self.can_close():
            super().reject()

    def accept(self):
        if self.can_close():
            super().accept()

    def closeEvent(self, event):
        if not self.can_close():
            event.ignore()
            return
        super().closeEvent(event)
