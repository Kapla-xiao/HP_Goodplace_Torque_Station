import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
GUI_DIR = Path(__file__).resolve().parent
for import_path in (ROOT, GUI_DIR):
    if str(import_path) not in sys.path:
        sys.path.insert(0, str(import_path))

try:
    from .XXY_UI import Ui_Torque_Measure_Main_UI
except ImportError:
    from XXY_UI import Ui_Torque_Measure_Main_UI
from License.license_manager import LicenseManager
from PySide6.QtCore import QCoreApplication, QEasingCurve, QPoint, QPropertyAnimation, Qt, QTranslator
from PySide6.QtGui import QMovie
from PySide6.QtWidgets import (
    QApplication,
    QFileDialog,
    QInputDialog,
    QMainWindow,
    QMessageBox,
    QWidget,
)


class UI_Framework(Ui_Torque_Measure_Main_UI, QMainWindow):
    def __init__(self):
        super().__init__()
        self.setupUi(self)
        ### 无边框设置
        self.setWindowFlags(Qt.WindowType.FramelessWindowHint)
        self._window_animation = None
        self._window_normal_geometry = self.geometry()

        ### GIF 初始化
        professional_gif = GUI_DIR / "gif" / "This_Is_Professional.gif"
        if hasattr(self, "Professional_GIF") and professional_gif.exists():
            self._professional_movie = QMovie(str(professional_gif))
            self._professional_movie.setCacheMode(QMovie.CacheMode.CacheAll)
            self.Professional_GIF.setMovie(self._professional_movie)
            self._professional_movie.start()

        ### 设置窗口拖动
        self.if_window_max = False
        self._window_drag_active = False
        self._window_drag_pos = QPoint()
        self._window_drag_ratio = 0.0
        self._window_drag_title_y = 0
        self._window_drag_restored_from_max = False

        def isAtScreenTop(global_pos):
            screen = QApplication.screenAt(global_pos) or self.screen()
            if screen is None:
                return global_pos.y() <= 8
            return global_pos.y() <= screen.availableGeometry().top() + 8

        def maximizeFromDrag():
            self._window_drag_active = False
            self.showMaximized()
            self.if_window_max = True
            self.Button_Maximize.setToolTip("Restore")

        ####  鼠标拖动窗口
        def startWindowDrag(event):
            if event.button() == Qt.MouseButton.LeftButton:
                self._window_drag_active = True
                self._window_drag_restored_from_max = self.if_window_max or self.isMaximized()
                global_pos = event.globalPosition().toPoint()
                frame_geometry = self.frameGeometry()
                frame_width = max(1, frame_geometry.width())
                self._window_drag_pos = global_pos - frame_geometry.topLeft()
                self._window_drag_ratio = (global_pos.x() - frame_geometry.left()) / frame_width
                self._window_drag_ratio = max(0.0, min(1.0, self._window_drag_ratio))
                self._window_drag_title_y = int(event.position().y())
                event.accept()

        def moveWindow(event):
            if not self._window_drag_active:
                return
            if event.buttons() != Qt.MouseButton.LeftButton:
                self._window_drag_active = False
                return

            global_pos = event.globalPosition().toPoint()
            if self.if_window_max or self.isMaximized():
                normal_geometry = self.normalGeometry()
                normal_width = normal_geometry.width() if normal_geometry.isValid() else self.width()
                normal_width = max(1, normal_width)
                self.showNormal()
                self.if_window_max = False
                self.Button_Maximize.setToolTip("Maximize")
                top_left = QPoint(
                    global_pos.x() - int(normal_width * self._window_drag_ratio),
                    global_pos.y() - self._window_drag_title_y,
                )
                self.move(top_left)
                self._window_drag_pos = global_pos - top_left

            if not self._window_drag_restored_from_max and isAtScreenTop(global_pos):
                maximizeFromDrag()
                event.accept()
                return

            self.move(global_pos - self._window_drag_pos)
            event.accept()

        def stopWindowDrag(event):
            global_pos = event.globalPosition().toPoint()
            if self._window_drag_active and isAtScreenTop(global_pos):
                maximizeFromDrag()
            self._window_drag_active = False
            self._window_drag_restored_from_max = False
            event.accept()

        def toggleWindowSize(event):
            if event.button() == Qt.MouseButton.LeftButton:
                self.maximize_restore()
                event.accept()

        self.titleRightInfo.mousePressEvent = startWindowDrag
        self.titleRightInfo.mouseMoveEvent = moveWindow
        self.titleRightInfo.mouseReleaseEvent = stopWindowDrag
        self.titleRightInfo.mouseDoubleClickEvent = toggleWindowSize

        ### 按键初始化
        self.Button_Minimize.clicked.connect(self.animated_minimize)
        # MAXIMIZE/RESTORE
        self.Button_Maximize.clicked.connect(self.maximize_restore)
        # CLOSE APPLICATION
        self.Button_Close.clicked.connect(self.close_event)
        # Author Page
        self.Button_Author_Info.clicked.connect(self.button_clicked)
        # # Home Page
        self.Button_Home.clicked.connect(self.button_clicked)
        # # PLC Page
        self.Button_Workstation_1.clicked.connect(self.button_clicked)
        self.Button_Workstation_2.clicked.connect(self.button_clicked)
        self.Button_Workstation_3.clicked.connect(self.button_clicked)
        # Activate
        self.Activate_Button.clicked.connect(self.activate_event)
        self.navigation_pages = {
            self.Button_Home: self.Home_Page,
            self.Button_Workstation_1: self.Station_Page_1,
            self.Button_Workstation_2: self.Station_Page_2,
            self.Button_Workstation_3: self.Station_Page_3,
            self.Button_Author_Info: self.Author_Page,
        }
        self.stackedWidget.currentChanged.connect(self.sync_navigation)
        self.sync_navigation(self.stackedWidget.currentIndex())

        ### 语言切换初始化
        self._language_translator = QTranslator(self)
        self._current_language = "zh_CN"
        self._language_options = (
            ("zh_CN", "中文", "app_zh_CN.qm"),
            ("en_US", "English", "app_en_US.qm"),
            ("de_DE", "Deutsch", "app_de_DE.qm"),
        )

        ### 授权和试用期检查
        self.license_manager = LicenseManager()
        self.license_protected_buttons = [
            self.Button_Workstation_1,
            self.Button_Workstation_2,
            self.Button_Workstation_3,
        ]
        self.license_unlocked_controls = {
            self.Activate_Button,
            self.Button_Minimize,
            self.Button_Maximize,
            self.Button_Close,
        }
        self.license_original_enabled = {
            widget: widget.isEnabled()
            for widget in self.findChildren(QWidget)
        }
        self.license_protected_button_names = {
            button.objectName()
            for button in self.license_protected_buttons
        }
        self.license_status = self.license_manager.check()
        ### 临时屏蔽授权功能：强制放行所有控件（恢复授权检查时删除下面这一行即可）
        self.license_status.is_allowed = True
        self.apply_license_status(show_warning=not self.license_status.is_allowed)


    def switch_language(self, language_code):
        language_files = {
            code: filename
            for code, _, filename in self._language_options
        }
        if language_code not in language_files:
            return

        app = QCoreApplication.instance()
        if app is None:
            return

        app.removeTranslator(self._language_translator)
        language_path = ROOT / "language" / language_files[language_code]
        if language_path.exists() and self._language_translator.load(str(language_path)):
            app.installTranslator(self._language_translator)

        self._current_language = language_code
        self.retranslateUi(self)
        if hasattr(self, "license_status"):
            self.apply_license_status()

    def apply_license_status(self, show_warning=False):
        is_unlocked = self.license_status.is_allowed
        unlocked_controls = set(getattr(self, "license_unlocked_controls", set()))
        unlocked_ancestors = set()
        for control in unlocked_controls:
            parent = control.parentWidget()
            while parent is not None and parent is not self:
                unlocked_ancestors.add(parent)
                parent = parent.parentWidget()

        original_enabled_map = getattr(self, "license_original_enabled", {})
        for widget in self.findChildren(QWidget):
            if widget in unlocked_controls or widget in unlocked_ancestors:
                widget.setEnabled(True)
                continue

            original_enabled = original_enabled_map.get(widget, True)
            widget.setEnabled(is_unlocked and original_enabled)

        for control in unlocked_controls:
            control.setEnabled(True)

        if self.license_status.is_activated and self.license_status.license_type == "full":
            self.Activate_Button.setText("Activated")
            self.Activate_Button.setToolTip("永久许可证已激活")
        elif self.license_status.is_activated and self.license_status.license_type == "trial":
            self.Activate_Button.setText(f"Trial {self.license_status.days_remaining}d")
            self.Activate_Button.setToolTip(self.license_status.message)
        else:
            self.Activate_Button.setText("Activate")
            self.Activate_Button.setToolTip(self.license_status.message)

        if show_warning:
            QMessageBox.warning(
                self,
                "需要激活",
                f"{self.license_status.message}\n\n机器码：\n{self.license_status.machine_id}",
            )


    def activate_event(self):
        message_box = QMessageBox(self)
        message_box.setWindowTitle("软件激活")
        message_box.setText("请将本机机器码发送给授权管理员，并导入或输入激活码。")
        message_box.setInformativeText(
            f"当前状态：{self.license_status.message}\n\n"
            f"机器码：\n{self.license_status.machine_id}"
        )
        copy_button = message_box.addButton("复制机器码", QMessageBox.ButtonRole.ActionRole)
        code_button = message_box.addButton("输入激活码", QMessageBox.ButtonRole.ActionRole)
        import_button = message_box.addButton("导入激活文件", QMessageBox.ButtonRole.AcceptRole)
        message_box.addButton("取消", QMessageBox.ButtonRole.RejectRole)
        message_box.exec()

        clicked_button = message_box.clickedButton()
        if clicked_button == copy_button:
            QApplication.clipboard().setText(self.license_status.machine_id)
            QMessageBox.information(self, "机器码已复制", "机器码已经复制到剪贴板。")
            return

        if clicked_button == code_button:
            activation_code, accepted = QInputDialog.getMultiLineText(
                self,
                "输入激活码",
                "请粘贴授权管理员提供的激活码：",
            )
            if not accepted or not activation_code.strip():
                return

            ok, message = self.license_manager.install_activation_code(activation_code)
            if not ok:
                QMessageBox.warning(self, "激活失败", message)
                return

            self.license_status = self.license_manager.check()
            self.apply_license_status()
            QMessageBox.information(self, "激活成功", "软件已成功激活。")
            return

        if clicked_button != import_button:
            return

        license_path, _ = QFileDialog.getOpenFileName(
            self,
            "选择激活文件",
            "",
            "License Files (*.json *.lic *.txt);;All Files (*)",
        )
        if not license_path:
            return

        ok, message = self.license_manager.install_license_file(license_path)
        if not ok:
            QMessageBox.warning(self, "激活失败", message)
            return

        self.license_status = self.license_manager.check()
        self.apply_license_status()
        QMessageBox.information(self, "激活成功", "软件已成功激活。")

    def close_event(self):
        # 弹出询问是否保存的对话框
        message_box = QMessageBox(self)
        message_box.setWindowTitle("退出确认")
        message_box.setText("文件是否已保存？")
        message_box.setStandardButtons(QMessageBox.Yes | QMessageBox.Cancel)
        message_box.setDefaultButton(QMessageBox.Cancel)
        reply = message_box.exec()
        if reply == QMessageBox.Yes:
            self.close()
        # else:
        #     pass

    ### 右上角窗口最大化和还原
    def animated_minimize(self):
        if self._window_animation is not None:
            self._window_animation.stop()
        self._window_animation = QPropertyAnimation(self, b"windowOpacity")
        self._window_animation.setDuration(120)
        self._window_animation.setStartValue(1.0)
        self._window_animation.setEndValue(0.0)
        self._window_animation.setEasingCurve(QEasingCurve.Type.InOutQuad)

        def finish_minimize():
            self.showMinimized()
            self.setWindowOpacity(1.0)
            self._window_animation = None

        self._window_animation.finished.connect(finish_minimize)
        self._window_animation.start()

    def maximize_restore(self):
        if self._window_animation is not None:
            self._window_animation.stop()

        if self.if_window_max or self.isMaximized():
            screen = QApplication.screenAt(self.frameGeometry().center()) or self.screen()
            start_geometry = (
                screen.availableGeometry()
                if screen is not None
                else self.frameGeometry()
            )
            end_geometry = self._window_normal_geometry
            self.showNormal()
            self.setGeometry(start_geometry)
            self.if_window_max = False
            self.Button_Maximize.setToolTip("Maximize")

        else:
            self._window_normal_geometry = self.geometry()
            screen = QApplication.screenAt(self.frameGeometry().center()) or self.screen()
            start_geometry = self.geometry()
            end_geometry = (
                screen.availableGeometry()
                if screen is not None
                else self.frameGeometry()
            )
            self.if_window_max = True
            self.Button_Maximize.setToolTip("Restore")

        self._window_animation = QPropertyAnimation(self, b"geometry")
        self._window_animation.setDuration(180)
        self._window_animation.setStartValue(start_geometry)
        self._window_animation.setEndValue(end_geometry)
        self._window_animation.setEasingCurve(QEasingCurve.Type.InOutCubic)

        def finish_geometry_animation():
            self.setGeometry(end_geometry)
            self._window_animation = None

        self._window_animation.finished.connect(finish_geometry_animation)
        self._window_animation.start()

    def sync_navigation(self, index):
        page = self.stackedWidget.widget(index)
        for button, target in self.navigation_pages.items():
            if target is page:
                button.setChecked(True)
                break

    def button_clicked(self):
        button = self.sender()
        if button.objectName() in self.license_protected_button_names and not self.license_status.is_allowed:
            self.sync_navigation(self.stackedWidget.currentIndex())
            QMessageBox.warning(
                self,
                "需要激活",
                f"{self.license_status.message}\n\n请点击底部 Activate 按钮导入许可证。",
            )
            return
        self.stackedWidget.setCurrentWidget(self.navigation_pages[button])


XXY_UI = UI_Framework


if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = UI_Framework()
    window.show()
    sys.exit(app.exec())
