# -*- coding: utf-8 -*-

################################################################################
## Form generated from reading UI file 'XXY_UI.ui'
##
## Created by: Qt User Interface Compiler version 6.11.2
##
## WARNING! All changes made in this file will be lost when recompiling UI file!
################################################################################

from PySide6.QtCore import (QCoreApplication, QDate, QDateTime, QLocale,
    QMetaObject, QObject, QPoint, QRect,
    QSize, QTime, QUrl, Qt)
from PySide6.QtGui import (QBrush, QColor, QConicalGradient, QCursor,
    QFont, QFontDatabase, QGradient, QIcon,
    QImage, QKeySequence, QLinearGradient, QPainter,
    QPalette, QPixmap, QRadialGradient, QTransform)
from PySide6.QtWidgets import (QAbstractItemView, QApplication, QButtonGroup, QCheckBox,
    QComboBox, QDoubleSpinBox, QFrame, QGridLayout,
    QHBoxLayout, QHeaderView, QLabel, QLayout,
    QLineEdit, QMainWindow, QPushButton, QSizePolicy,
    QSpacerItem, QStackedWidget, QTableWidget, QTableWidgetItem,
    QTextBrowser, QVBoxLayout, QWidget)
import resources_rc

class Ui_Torque_Measure_Main_UI(object):
    def setupUi(self, Torque_Measure_Main_UI):
        if not Torque_Measure_Main_UI.objectName():
            Torque_Measure_Main_UI.setObjectName(u"Torque_Measure_Main_UI")
        Torque_Measure_Main_UI.setWindowModality(Qt.WindowModality.NonModal)
        Torque_Measure_Main_UI.resize(1920, 1080)
        Torque_Measure_Main_UI.setMinimumSize(QSize(1400, 35))
        Torque_Measure_Main_UI.setMaximumSize(QSize(5000, 4000))
        font = QFont()
        font.setPointSize(24)
        Torque_Measure_Main_UI.setFont(font)
        icon = QIcon()
        icon.addFile(u":/Icons/icons/Stronkin_Germany_LOGO_Blue.png", QSize(), QIcon.Mode.Normal, QIcon.State.Off)
        Torque_Measure_Main_UI.setWindowIcon(icon)
        self.styleSheet = QWidget(Torque_Measure_Main_UI)
        self.styleSheet.setObjectName(u"styleSheet")
        font1 = QFont()
        font1.setFamilies([u"Segoe UI"])
        font1.setPointSize(10)
        font1.setBold(False)
        font1.setItalic(False)
        self.styleSheet.setFont(font1)
        self.styleSheet.setStyleSheet(u"/*\n"
" * Frameless Window\n"
" */\n"
"\n"
"#windowFrame {\n"
"  border-radius: 5px 5px 5px 5px;\n"
"  background-color: palette(Window);\n"
"}\n"
"\n"
"#titleBar {\n"
"  border: 0px none palette(base);\n"
"  border-top-left-radius: 5px;\n"
"  border-top-right-radius: 5px;\n"
"  background-color: palette(Window);\n"
"  height: 24px;\n"
"}\n"
"\n"
"\n"
"/*\n"
" * QGroupBox\n"
" */\n"
"\n"
"QGroupBox {\n"
"  background-color: palette(alternate-base);\n"
"  border: 1px solid palette(midlight);\n"
"  margin-top: 25px;\n"
"}\n"
"\n"
"QGroupBox::title {\n"
"    background-color: transparent;\n"
"}\n"
"\n"
"/*\n"
" * QToolBar\n"
" */\n"
"\n"
"QToolBar {\n"
"  border: none;\n"
"}\n"
"\n"
"/*\n"
" * QTabBar\n"
" */\n"
"\n"
"QTabBar{\n"
"  background-color: transparent;\n"
"}\n"
"\n"
"QTabBar::tab{\n"
"  padding: 4px 6px;\n"
"  background-color: transparent;\n"
"  border-bottom: 2px solid transparent;\n"
"}\n"
"\n"
"QTabBar::tab:selected, QTabBar::tab:hover {\n"
"  color: palette(text);\n"
"  border-bottom: 2px solid pa"
                        "lette(highlight);\n"
"}\n"
"\n"
"QTabBar::tab:selected:disabled {\n"
"  border-bottom: 2px solid palette(light);\n"
"}\n"
"\n"
"/*\n"
" * QScrollBar\n"
" */\n"
"\n"
"QScrollBar:vertical {\n"
"  background: palette(base);\n"
"  border-top-right-radius: 2px;\n"
"  border-bottom-right-radius: 2px;\n"
"  width: 16px;\n"
"  margin: 0px;\n"
"}\n"
"\n"
"QScrollBar::handle:vertical {\n"
"  background-color: palette(midlight);\n"
"  border-radius: 2px;\n"
"  min-height: 20px;\n"
"  margin: 2px 4px 2px 4px;\n"
"}\n"
"\n"
"QScrollBar::handle:vertical:hover, QScrollBar::handle:horizontal:hover, QScrollBar::handle:vertical:pressed, QScrollBar::handle:horizontal:pressed {\n"
"  background-color:palette(highlight);\n"
"}\n"
"\n"
"QScrollBar::add-line:vertical {\n"
"  background: none;\n"
"  height: 0px;\n"
"  subcontrol-position: right;\n"
"  subcontrol-origin: margin;\n"
"}\n"
"\n"
"QScrollBar::sub-line:vertical {\n"
"  background: none;\n"
"  height: 0px;\n"
"  subcontrol-position: left;\n"
"  subcontrol-origin: margin;\n"
""
                        "}\n"
"\n"
"QScrollBar:horizontal{\n"
"  background: palette(base);\n"
"  height: 16px;\n"
"  margin: 0px;\n"
"}\n"
"\n"
"QScrollBar::handle:horizontal {\n"
"  background-color: palette(midlight);\n"
"  border-radius: 2px;\n"
"  min-width: 20px;\n"
"  margin: 4px 2px 4px 2px;\n"
"}\n"
"\n"
"\n"
"QScrollBar::add-line:horizontal {\n"
"  background: none;\n"
"  width: 0px;\n"
"  subcontrol-position: bottom;\n"
"  subcontrol-origin: margin;\n"
"}\n"
"\n"
"QScrollBar::sub-line:horizontal {\n"
"  background: none;\n"
"  width: 0px;\n"
"  subcontrol-position: top;\n"
"  subcontrol-origin: margin;\n"
"}\n"
"\n"
"/*\n"
" * QScrollArea\n"
" */\n"
"\n"
"QScrollArea {\n"
"  border-style: none;\n"
"}\n"
"\n"
"QScrollArea > QWidget > QWidget {\n"
"  background-color: palette(alternate-base);\n"
"}\n"
"\n"
"\n"
"\n"
"/*\n"
" * QSlider\n"
" */\n"
"QSlider::groove:horizontal {\n"
"  height: 6px;\n"
"  border-radius: 3px;\n"
"  background-color: rgba(255, 255, 255, 35);\n"
"}\n"
"QSlider::sub-page:horizontal {\n"
"  height: 6px;"
                        "\n"
"  border-radius: 3px;\n"
"  background-color: #3D8BFF;\n"
"}\n"
"QSlider::add-page:horizontal {\n"
"  height: 6px;\n"
"  border-radius: 3px;\n"
"  background-color: rgba(255, 255, 255, 28);\n"
"}\n"
"QSlider::handle:horizontal {\n"
"  width: 16px;\n"
"  height: 16px;\n"
"  margin: -5px 0;\n"
"  border-radius: 8px;\n"
"  background-color: #F4F7FB;\n"
"  border: 2px solid #3D8BFF;\n"
"}\n"
"QSlider::handle:horizontal:hover {\n"
"  background-color: #FFFFFF;\n"
"  border: 2px solid #6EA8FF;\n"
"}\n"
"QSlider::handle:horizontal:pressed {\n"
"  background-color: #DCEBFF;\n"
"  border: 2px solid #2F75D6;\n"
"}\n"
"QSlider::groove:horizontal:disabled {\n"
"  background-color: rgba(255, 255, 255, 18);\n"
"}\n"
"QSlider::sub-page:horizontal:disabled {\n"
"  background-color: rgba(255, 255, 255, 35);\n"
"}\n"
"QSlider::handle:horizontal:disabled {\n"
"  background-color: rgba(255, 255, 255, 65);\n"
"  border: 2px solid rgba(255, 255, 255, 25);\n"
"}\n"
"\n"
"/*\n"
" * QCheckBox / QRadioButton\n"
" * qtmodern \u98ce"
                        "\u683c\uff1aFusion + palette \u9a71\u52a8\u7684\u7b80\u6d01 indicator\n"
" */\n"
"\n"
"QCheckBox,\n"
"QRadioButton {\n"
"  color: #D7DEE9;\n"
"  spacing: 8px;\n"
"}\n"
"\n"
"QCheckBox:disabled,\n"
"QRadioButton:disabled {\n"
"  color: rgba(215, 222, 233, 95);\n"
"}\n"
"\n"
"QCheckBox::indicator {\n"
"  width: 15px;\n"
"  height: 15px;\n"
"  border-radius: 3px;\n"
"  border: 1px solid rgba(215, 222, 233, 110);\n"
"  background-color: #252A33;\n"
"}\n"
"\n"
"QCheckBox::indicator:hover {\n"
"  border: 1px solid #6EA8FF;\n"
"  background-color: rgba(61, 139, 255, 45);\n"
"}\n"
"\n"
"QCheckBox::indicator:pressed {\n"
"  border: 1px solid #2F75D6;\n"
"  background-color: rgba(61, 139, 255, 80);\n"
"}\n"
"\n"
"QCheckBox::indicator:checked {\n"
"  border: 1px solid #3D8BFF;\n"
"  background-color: #3D8BFF;\n"
"}\n"
"\n"
"QCheckBox::indicator:indeterminate {\n"
"  border: 1px solid #6EA8FF;\n"
"  background-color: rgba(61, 139, 255, 120);\n"
"}\n"
"\n"
"QCheckBox::indicator:disabled {\n"
"  border: 1px solid rgba(215, "
                        "222, 233, 45);\n"
"  background-color: rgba(215, 222, 233, 18);\n"
"}\n"
"\n"
"QRadioButton::indicator {\n"
"  width: 15px;\n"
"  height: 15px;\n"
"  border-radius: 8px;\n"
"  border: 1px solid rgba(215, 222, 233, 110);\n"
"  background-color: #252A33;\n"
"}\n"
"\n"
"QRadioButton::indicator:hover {\n"
"  border: 1px solid #6EA8FF;\n"
"  background-color: rgba(61, 139, 255, 45);\n"
"}\n"
"\n"
"QRadioButton::indicator:pressed {\n"
"  border: 1px solid #2F75D6;\n"
"  background-color: rgba(61, 139, 255, 80);\n"
"}\n"
"\n"
"QRadioButton::indicator:checked {\n"
"  border: 1px solid #6EA8FF;\n"
"  background-color: qradialgradient(\n"
"    cx: 0.5, cy: 0.5, radius: 0.55,\n"
"    fx: 0.5, fy: 0.5,\n"
"    stop: 0 #3D8BFF,\n"
"    stop: 0.48 #3D8BFF,\n"
"    stop: 0.52 #252A33,\n"
"    stop: 1 #252A33\n"
"  );\n"
"}\n"
"\n"
"QRadioButton::indicator:disabled {\n"
"  border: 1px solid rgba(215, 222, 233, 45);\n"
"  background-color: rgba(215, 222, 233, 18);\n"
"}\n"
"\n"
"\n"
"\n"
"")
        self.gridLayout_2 = QGridLayout(self.styleSheet)
        self.gridLayout_2.setObjectName(u"gridLayout_2")
        self.gridLayout_2.setContentsMargins(0, 0, 0, 0)
        self.bgApp = QFrame(self.styleSheet)
        self.bgApp.setObjectName(u"bgApp")
        self.bgApp.setStyleSheet(u"")
        self.bgApp.setFrameShape(QFrame.Shape.NoFrame)
        self.bgApp.setFrameShadow(QFrame.Shadow.Raised)
        self.appLayout = QHBoxLayout(self.bgApp)
        self.appLayout.setSpacing(0)
        self.appLayout.setObjectName(u"appLayout")
        self.appLayout.setContentsMargins(0, 0, 0, 0)
        self.leftMenuBg = QFrame(self.bgApp)
        self.leftMenuBg.setObjectName(u"leftMenuBg")
        self.leftMenuBg.setMinimumSize(QSize(0, 0))
        self.leftMenuBg.setMaximumSize(QSize(60, 16777215))
        self.leftMenuBg.setCursor(QCursor(Qt.CursorShape.ArrowCursor))
        self.leftMenuBg.setContextMenuPolicy(Qt.ContextMenuPolicy.ActionsContextMenu)
        self.leftMenuBg.setFrameShape(QFrame.Shape.NoFrame)
        self.leftMenuBg.setFrameShadow(QFrame.Shadow.Raised)
        self.verticalLayout_3 = QVBoxLayout(self.leftMenuBg)
        self.verticalLayout_3.setSpacing(0)
        self.verticalLayout_3.setObjectName(u"verticalLayout_3")
        self.verticalLayout_3.setContentsMargins(5, 0, 0, 0)
        self.topLogoInfo = QFrame(self.leftMenuBg)
        self.topLogoInfo.setObjectName(u"topLogoInfo")
        self.topLogoInfo.setMinimumSize(QSize(50, 50))
        self.topLogoInfo.setMaximumSize(QSize(50, 50))
        font2 = QFont()
        font2.setFamilies([u"Segoe UI"])
        font2.setPointSize(10)
        font2.setBold(False)
        font2.setItalic(False)
        font2.setStyleStrategy(QFont.PreferAntialias)
        self.topLogoInfo.setFont(font2)
        self.topLogoInfo.setFrameShape(QFrame.Shape.NoFrame)
        self.topLogoInfo.setFrameShadow(QFrame.Shadow.Raised)
        self.label_44 = QLabel(self.topLogoInfo)
        self.label_44.setObjectName(u"label_44")
        self.label_44.setGeometry(QRect(5, 5, 42, 42))
        self.label_44.setMinimumSize(QSize(42, 42))
        self.label_44.setMaximumSize(QSize(45, 45))
        self.label_44.setPixmap(QPixmap(u":/Icons/icons/Stronkin_Germany_LOGO_Blue.png"))
        self.label_44.setScaledContents(True)

        self.verticalLayout_3.addWidget(self.topLogoInfo)

        self.leftMenuFrame = QFrame(self.leftMenuBg)
        self.leftMenuFrame.setObjectName(u"leftMenuFrame")
        self.leftMenuFrame.setAutoFillBackground(False)
        self.leftMenuFrame.setFrameShape(QFrame.Shape.NoFrame)
        self.leftMenuFrame.setFrameShadow(QFrame.Shadow.Raised)
        self.verticalMenuLayout = QVBoxLayout(self.leftMenuFrame)
        self.verticalMenuLayout.setSpacing(0)
        self.verticalMenuLayout.setObjectName(u"verticalMenuLayout")
        self.verticalMenuLayout.setSizeConstraint(QLayout.SizeConstraint.SetDefaultConstraint)
        self.verticalMenuLayout.setContentsMargins(5, 0, 9, 0)
        self.verticalSpacer_3 = QSpacerItem(20, 10, QSizePolicy.Policy.Minimum, QSizePolicy.Policy.Fixed)

        self.verticalMenuLayout.addItem(self.verticalSpacer_3)

        self.Button_Home = QPushButton(self.leftMenuFrame)
        self.Navigation_Buttons = QButtonGroup(Torque_Measure_Main_UI)
        self.Navigation_Buttons.setObjectName(u"Navigation_Buttons")
        self.Navigation_Buttons.addButton(self.Button_Home)
        self.Button_Home.setObjectName(u"Button_Home")
        sizePolicy = QSizePolicy(QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Fixed)
        sizePolicy.setHorizontalStretch(0)
        sizePolicy.setVerticalStretch(0)
        sizePolicy.setHeightForWidth(self.Button_Home.sizePolicy().hasHeightForWidth())
        self.Button_Home.setSizePolicy(sizePolicy)
        self.Button_Home.setMinimumSize(QSize(48, 50))
        self.Button_Home.setMaximumSize(QSize(48, 50))
        self.Button_Home.setFont(font1)
        self.Button_Home.setCursor(QCursor(Qt.CursorShape.PointingHandCursor))
        self.Button_Home.setLayoutDirection(Qt.LayoutDirection.LeftToRight)
        self.Button_Home.setStyleSheet(u"QPushButton {\n"
"    border: none;\n"
"    background-color: transparent;\n"
"    border-radius: 10px;\n"
"}\n"
"\n"
"QPushButton:hover {\n"
"    background-color: rgba(255, 255, 255, 40);\n"
"}\n"
"\n"
"QPushButton:pressed {\n"
"    background-color: rgba(255, 255, 255, 70);\n"
"}\n"
"\n"
"QPushButton:checked {\n"
"    background-color: rgba(255, 255, 255, 40);\n"
"}")
        icon1 = QIcon()
        icon1.addFile(u":/Icons/icons/cil-home.png", QSize(), QIcon.Mode.Normal, QIcon.State.Off)
        self.Button_Home.setIcon(icon1)
        self.Button_Home.setCheckable(True)

        self.verticalMenuLayout.addWidget(self.Button_Home)

        self.verticalSpacer_4 = QSpacerItem(20, 10, QSizePolicy.Policy.Minimum, QSizePolicy.Policy.Fixed)

        self.verticalMenuLayout.addItem(self.verticalSpacer_4)

        self.verticalSpacer_5 = QSpacerItem(20, 10, QSizePolicy.Policy.Minimum, QSizePolicy.Policy.Fixed)

        self.verticalMenuLayout.addItem(self.verticalSpacer_5)

        self.Button_Workstation_1 = QPushButton(self.leftMenuFrame)
        self.Navigation_Buttons.addButton(self.Button_Workstation_1)
        self.Button_Workstation_1.setObjectName(u"Button_Workstation_1")
        self.Button_Workstation_1.setMinimumSize(QSize(48, 50))
        self.Button_Workstation_1.setMaximumSize(QSize(48, 50))
        self.Button_Workstation_1.setCursor(QCursor(Qt.CursorShape.PointingHandCursor))
        self.Button_Workstation_1.setStyleSheet(u"QPushButton {\n"
"    border: none;\n"
"    background-color: transparent;\n"
"    border-radius: 10px;\n"
"}\n"
"\n"
"QPushButton:hover {\n"
"    background-color: rgba(255, 255, 255, 40);\n"
"}\n"
"\n"
"QPushButton:pressed {\n"
"    background-color: rgba(255, 255, 255, 70);\n"
"}\n"
"\n"
"QPushButton:checked {\n"
"    background-color: rgba(255, 255, 255, 40);\n"
"}")
        icon2 = QIcon()
        icon2.addFile(u":/Icons/icons/Robot1.png", QSize(), QIcon.Mode.Normal, QIcon.State.Off)
        self.Button_Workstation_1.setIcon(icon2)
        self.Button_Workstation_1.setIconSize(QSize(20, 20))
        self.Button_Workstation_1.setCheckable(True)

        self.verticalMenuLayout.addWidget(self.Button_Workstation_1)

        self.verticalSpacer_6 = QSpacerItem(20, 10, QSizePolicy.Policy.Minimum, QSizePolicy.Policy.Fixed)

        self.verticalMenuLayout.addItem(self.verticalSpacer_6)

        self.Button_Workstation_2 = QPushButton(self.leftMenuFrame)
        self.Navigation_Buttons.addButton(self.Button_Workstation_2)
        self.Button_Workstation_2.setObjectName(u"Button_Workstation_2")
        self.Button_Workstation_2.setMinimumSize(QSize(48, 50))
        self.Button_Workstation_2.setMaximumSize(QSize(48, 50))
        self.Button_Workstation_2.setCursor(QCursor(Qt.CursorShape.PointingHandCursor))
        self.Button_Workstation_2.setStyleSheet(u"QPushButton {\n"
"    border: none;\n"
"    background-color: transparent;\n"
"    border-radius: 10px;\n"
"}\n"
"\n"
"QPushButton:hover {\n"
"    background-color: rgba(255, 255, 255, 40);\n"
"}\n"
"\n"
"QPushButton:pressed {\n"
"    background-color: rgba(255, 255, 255, 70);\n"
"}\n"
"\n"
"QPushButton:checked {\n"
"    background-color: rgba(255, 255, 255, 40);\n"
"}")
        icon3 = QIcon()
        icon3.addFile(u":/Icons/icons/Robot2.png", QSize(), QIcon.Mode.Normal, QIcon.State.Off)
        self.Button_Workstation_2.setIcon(icon3)
        self.Button_Workstation_2.setIconSize(QSize(20, 20))
        self.Button_Workstation_2.setCheckable(True)

        self.verticalMenuLayout.addWidget(self.Button_Workstation_2)

        self.verticalSpacer_13 = QSpacerItem(20, 10, QSizePolicy.Policy.Minimum, QSizePolicy.Policy.Fixed)

        self.verticalMenuLayout.addItem(self.verticalSpacer_13)

        self.Button_Workstation_3 = QPushButton(self.leftMenuFrame)
        self.Navigation_Buttons.addButton(self.Button_Workstation_3)
        self.Button_Workstation_3.setObjectName(u"Button_Workstation_3")
        self.Button_Workstation_3.setMinimumSize(QSize(48, 50))
        self.Button_Workstation_3.setMaximumSize(QSize(48, 50))
        self.Button_Workstation_3.setCursor(QCursor(Qt.CursorShape.PointingHandCursor))
        self.Button_Workstation_3.setStyleSheet(u"QPushButton {\n"
"    border: none;\n"
"    background-color: transparent;\n"
"    border-radius: 10px;\n"
"}\n"
"\n"
"QPushButton:hover {\n"
"    background-color: rgba(255, 255, 255, 40);\n"
"}\n"
"\n"
"QPushButton:pressed {\n"
"    background-color: rgba(255, 255, 255, 70);\n"
"}\n"
"\n"
"QPushButton:checked {\n"
"    background-color: rgba(255, 255, 255, 40);\n"
"}")
        icon4 = QIcon()
        icon4.addFile(u":/Icons/icons/Robot3.png", QSize(), QIcon.Mode.Normal, QIcon.State.Off)
        self.Button_Workstation_3.setIcon(icon4)
        self.Button_Workstation_3.setIconSize(QSize(20, 20))
        self.Button_Workstation_3.setCheckable(True)
        self.Button_Workstation_3.setChecked(True)

        self.verticalMenuLayout.addWidget(self.Button_Workstation_3)

        self.verticalSpacer = QSpacerItem(20, 40, QSizePolicy.Policy.Minimum, QSizePolicy.Policy.Expanding)

        self.verticalMenuLayout.addItem(self.verticalSpacer)

        self.horizontalLayout_6 = QHBoxLayout()
        self.horizontalLayout_6.setSpacing(0)
        self.horizontalLayout_6.setObjectName(u"horizontalLayout_6")
        self.Button_Theme = QPushButton(self.leftMenuFrame)
        self.Button_Theme.setObjectName(u"Button_Theme")
        self.Button_Theme.setEnabled(False)
        sizePolicy.setHeightForWidth(self.Button_Theme.sizePolicy().hasHeightForWidth())
        self.Button_Theme.setSizePolicy(sizePolicy)
        self.Button_Theme.setMinimumSize(QSize(25, 25))
        self.Button_Theme.setMaximumSize(QSize(25, 25))
        self.Button_Theme.setFont(font1)
        self.Button_Theme.setCursor(QCursor(Qt.CursorShape.PointingHandCursor))
        self.Button_Theme.setLayoutDirection(Qt.LayoutDirection.LeftToRight)
        self.Button_Theme.setStyleSheet(u"QPushButton {\n"
"    border: none;\n"
"    background-color: transparent;\n"
"    border-radius: 10px;\n"
"}\n"
"\n"
"QPushButton:hover {\n"
"    background-color: rgba(255, 255, 255, 40);\n"
"}\n"
"\n"
"QPushButton:pressed {\n"
"    background-color: rgba(255, 255, 255, 70);\n"
"}")
        icon5 = QIcon()
        icon5.addFile(u":/Icons/icons/Theme_Dark_Logo.png", QSize(), QIcon.Mode.Normal, QIcon.State.Off)
        self.Button_Theme.setIcon(icon5)
        self.Button_Theme.setIconSize(QSize(25, 25))

        self.horizontalLayout_6.addWidget(self.Button_Theme)

        self.horizontalSpacer_3 = QSpacerItem(0, 5, QSizePolicy.Policy.Fixed, QSizePolicy.Policy.Minimum)

        self.horizontalLayout_6.addItem(self.horizontalSpacer_3)


        self.verticalMenuLayout.addLayout(self.horizontalLayout_6)

        self.verticalSpacer_7 = QSpacerItem(20, 10, QSizePolicy.Policy.Minimum, QSizePolicy.Policy.Fixed)

        self.verticalMenuLayout.addItem(self.verticalSpacer_7)

        self.Button_Author_Info = QPushButton(self.leftMenuFrame)
        self.Navigation_Buttons.addButton(self.Button_Author_Info)
        self.Button_Author_Info.setObjectName(u"Button_Author_Info")
        sizePolicy.setHeightForWidth(self.Button_Author_Info.sizePolicy().hasHeightForWidth())
        self.Button_Author_Info.setSizePolicy(sizePolicy)
        self.Button_Author_Info.setMinimumSize(QSize(48, 50))
        self.Button_Author_Info.setMaximumSize(QSize(48, 50))
        self.Button_Author_Info.setFont(font1)
        self.Button_Author_Info.setCursor(QCursor(Qt.CursorShape.PointingHandCursor))
        self.Button_Author_Info.setLayoutDirection(Qt.LayoutDirection.LeftToRight)
        self.Button_Author_Info.setStyleSheet(u"QPushButton {\n"
"    border: none;\n"
"    background-color: transparent;\n"
"    border-radius: 10px;\n"
"}\n"
"\n"
"QPushButton:hover {\n"
"    background-color: rgba(255, 255, 255, 40);\n"
"}\n"
"\n"
"QPushButton:pressed {\n"
"    background-color: rgba(255, 255, 255, 70);\n"
"}\n"
"\n"
"QPushButton:checked {\n"
"    background-color: rgba(255, 255, 255, 40);\n"
"}")
        icon6 = QIcon()
        icon6.addFile(u":/Icons/icons/cil-people.png", QSize(), QIcon.Mode.Normal, QIcon.State.Off)
        self.Button_Author_Info.setIcon(icon6)
        self.Button_Author_Info.setCheckable(True)

        self.verticalMenuLayout.addWidget(self.Button_Author_Info)

        self.verticalSpacer_2 = QSpacerItem(20, 5, QSizePolicy.Policy.Minimum, QSizePolicy.Policy.Fixed)

        self.verticalMenuLayout.addItem(self.verticalSpacer_2)


        self.verticalLayout_3.addWidget(self.leftMenuFrame)


        self.appLayout.addWidget(self.leftMenuBg)

        self.contentBox = QFrame(self.bgApp)
        self.contentBox.setObjectName(u"contentBox")
        self.contentBox.setMinimumSize(QSize(0, 0))
        self.contentBox.setFrameShape(QFrame.Shape.NoFrame)
        self.contentBox.setFrameShadow(QFrame.Shadow.Raised)
        self.verticalLayout_2 = QVBoxLayout(self.contentBox)
        self.verticalLayout_2.setSpacing(0)
        self.verticalLayout_2.setObjectName(u"verticalLayout_2")
        self.verticalLayout_2.setContentsMargins(0, 0, 0, 0)
        self.contentTopBg = QFrame(self.contentBox)
        self.contentTopBg.setObjectName(u"contentTopBg")
        self.contentTopBg.setMinimumSize(QSize(0, 50))
        self.contentTopBg.setMaximumSize(QSize(16777215, 50))
        self.contentTopBg.setFrameShape(QFrame.Shape.NoFrame)
        self.contentTopBg.setFrameShadow(QFrame.Shadow.Raised)
        self.horizontalLayout = QHBoxLayout(self.contentTopBg)
        self.horizontalLayout.setSpacing(0)
        self.horizontalLayout.setObjectName(u"horizontalLayout")
        self.horizontalLayout.setContentsMargins(0, 0, 5, 0)
        self.leftBox = QFrame(self.contentTopBg)
        self.leftBox.setObjectName(u"leftBox")
        sizePolicy1 = QSizePolicy(QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Preferred)
        sizePolicy1.setHorizontalStretch(0)
        sizePolicy1.setVerticalStretch(0)
        sizePolicy1.setHeightForWidth(self.leftBox.sizePolicy().hasHeightForWidth())
        self.leftBox.setSizePolicy(sizePolicy1)
        self.leftBox.setFrameShape(QFrame.Shape.NoFrame)
        self.leftBox.setFrameShadow(QFrame.Shadow.Raised)
        self.horizontalLayout_3 = QHBoxLayout(self.leftBox)
        self.horizontalLayout_3.setSpacing(0)
        self.horizontalLayout_3.setObjectName(u"horizontalLayout_3")
        self.horizontalLayout_3.setContentsMargins(0, 0, 0, 0)
        self.titleRightInfo = QLabel(self.leftBox)
        self.titleRightInfo.setObjectName(u"titleRightInfo")
        sizePolicy2 = QSizePolicy(QSizePolicy.Policy.Preferred, QSizePolicy.Policy.Expanding)
        sizePolicy2.setHorizontalStretch(0)
        sizePolicy2.setVerticalStretch(0)
        sizePolicy2.setHeightForWidth(self.titleRightInfo.sizePolicy().hasHeightForWidth())
        self.titleRightInfo.setSizePolicy(sizePolicy2)
        self.titleRightInfo.setMaximumSize(QSize(16777215, 45))
        font3 = QFont()
        font3.setFamilies([u"Segoe UI"])
        font3.setPointSize(12)
        font3.setBold(False)
        font3.setItalic(False)
        self.titleRightInfo.setFont(font3)
        self.titleRightInfo.setContextMenuPolicy(Qt.ContextMenuPolicy.NoContextMenu)
        self.titleRightInfo.setStyleSheet(u"font: 12pt \"Segoe UI\";")
        self.titleRightInfo.setFrameShape(QFrame.Shape.NoFrame)
        self.titleRightInfo.setAlignment(Qt.AlignmentFlag.AlignCenter)

        self.horizontalLayout_3.addWidget(self.titleRightInfo)


        self.horizontalLayout.addWidget(self.leftBox)

        self.rightButtons = QFrame(self.contentTopBg)
        self.rightButtons.setObjectName(u"rightButtons")
        self.rightButtons.setMinimumSize(QSize(0, 28))
        self.rightButtons.setFrameShape(QFrame.Shape.NoFrame)
        self.rightButtons.setFrameShadow(QFrame.Shadow.Raised)
        self.horizontalLayout_2 = QHBoxLayout(self.rightButtons)
        self.horizontalLayout_2.setSpacing(5)
        self.horizontalLayout_2.setObjectName(u"horizontalLayout_2")
        self.horizontalLayout_2.setContentsMargins(0, 0, 0, 0)
        self.Button_Minimize = QPushButton(self.rightButtons)
        self.Button_Minimize.setObjectName(u"Button_Minimize")
        self.Button_Minimize.setMinimumSize(QSize(20, 20))
        self.Button_Minimize.setMaximumSize(QSize(20, 20))
        self.Button_Minimize.setCursor(QCursor(Qt.CursorShape.PointingHandCursor))
        self.Button_Minimize.setStyleSheet(u"    background-color: green;\n"
"    border: none;\n"
"    border-radius: 10px;\n"
"    min-width: 20px;\n"
"    max-width: 20px;\n"
"    min-height: 20px;\n"
"    max-height: 20px;\n"
"    padding: 0px;")
        self.Button_Minimize.setIconSize(QSize(20, 20))

        self.horizontalLayout_2.addWidget(self.Button_Minimize)

        self.Button_Maximize = QPushButton(self.rightButtons)
        self.Button_Maximize.setObjectName(u"Button_Maximize")
        self.Button_Maximize.setMinimumSize(QSize(20, 20))
        self.Button_Maximize.setMaximumSize(QSize(20, 20))
        font4 = QFont()
        font4.setFamilies([u"Segoe UI"])
        font4.setPointSize(10)
        font4.setBold(False)
        font4.setItalic(False)
        font4.setStyleStrategy(QFont.PreferDefault)
        self.Button_Maximize.setFont(font4)
        self.Button_Maximize.setCursor(QCursor(Qt.CursorShape.PointingHandCursor))
        self.Button_Maximize.setStyleSheet(u"    background-color: yellow;\n"
"    border: none;\n"
"    border-radius: 10px;\n"
"    min-width: 20px;\n"
"    max-width: 20px;\n"
"    min-height: 20px;\n"
"    max-height: 20px;\n"
"    padding: 0px;")
        self.Button_Maximize.setIconSize(QSize(20, 20))

        self.horizontalLayout_2.addWidget(self.Button_Maximize)

        self.Button_Close = QPushButton(self.rightButtons)
        self.Button_Close.setObjectName(u"Button_Close")
        self.Button_Close.setMinimumSize(QSize(20, 20))
        self.Button_Close.setMaximumSize(QSize(20, 20))
        self.Button_Close.setCursor(QCursor(Qt.CursorShape.PointingHandCursor))
        self.Button_Close.setStyleSheet(u"    background-color: red;\n"
"    border: none;\n"
"    border-radius: 10px;\n"
"    min-width: 20px;\n"
"    max-width: 20px;\n"
"    min-height: 20px;\n"
"    max-height: 20px;\n"
"    padding: 0px;")
        self.Button_Close.setIconSize(QSize(20, 20))

        self.horizontalLayout_2.addWidget(self.Button_Close)


        self.horizontalLayout.addWidget(self.rightButtons)


        self.verticalLayout_2.addWidget(self.contentTopBg)

        self.contentBottom = QFrame(self.contentBox)
        self.contentBottom.setObjectName(u"contentBottom")
        self.contentBottom.setFrameShape(QFrame.Shape.NoFrame)
        self.contentBottom.setFrameShadow(QFrame.Shadow.Raised)
        self.verticalLayout_6 = QVBoxLayout(self.contentBottom)
        self.verticalLayout_6.setSpacing(0)
        self.verticalLayout_6.setObjectName(u"verticalLayout_6")
        self.verticalLayout_6.setContentsMargins(0, 0, 0, 0)
        self.content = QFrame(self.contentBottom)
        self.content.setObjectName(u"content")
        self.content.setMinimumSize(QSize(0, 0))
        self.content.setFrameShape(QFrame.Shape.NoFrame)
        self.content.setFrameShadow(QFrame.Shadow.Raised)
        self.horizontalLayout_4 = QHBoxLayout(self.content)
        self.horizontalLayout_4.setSpacing(0)
        self.horizontalLayout_4.setObjectName(u"horizontalLayout_4")
        self.horizontalLayout_4.setContentsMargins(0, 0, 0, 0)
        self.pagesContainer = QFrame(self.content)
        self.pagesContainer.setObjectName(u"pagesContainer")
        sizePolicy1.setHeightForWidth(self.pagesContainer.sizePolicy().hasHeightForWidth())
        self.pagesContainer.setSizePolicy(sizePolicy1)
        self.pagesContainer.setMinimumSize(QSize(0, 0))
        self.pagesContainer.setStyleSheet(u"")
        self.pagesContainer.setFrameShape(QFrame.Shape.NoFrame)
        self.pagesContainer.setFrameShadow(QFrame.Shadow.Raised)
        self.horizontalLayout_23 = QHBoxLayout(self.pagesContainer)
        self.horizontalLayout_23.setSpacing(0)
        self.horizontalLayout_23.setObjectName(u"horizontalLayout_23")
        self.horizontalLayout_23.setContentsMargins(0, 0, 0, 0)
        self.stackedWidget = QStackedWidget(self.pagesContainer)
        self.stackedWidget.setObjectName(u"stackedWidget")
        self.stackedWidget.setStyleSheet(u"background: transparent;")
        self.stackedWidget.setFrameShape(QFrame.Shape.NoFrame)
        self.Station_Page_1 = QWidget()
        self.Station_Page_1.setObjectName(u"Station_Page_1")
        font5 = QFont()
        font5.setFamilies([u"Microsoft YaHei UI"])
        font5.setPointSize(10)
        self.Station_Page_1.setFont(font5)
        self.gridLayout_4 = QGridLayout(self.Station_Page_1)
        self.gridLayout_4.setObjectName(u"gridLayout_4")
        self.horizontalSpacer_53 = QSpacerItem(20, 20, QSizePolicy.Policy.Fixed, QSizePolicy.Policy.Minimum)

        self.gridLayout_4.addItem(self.horizontalSpacer_53, 0, 2, 1, 1)

        self.verticalLayout_18 = QVBoxLayout()
        self.verticalLayout_18.setObjectName(u"verticalLayout_18")
        self.Settings_Title_1 = QLabel(self.Station_Page_1)
        self.Settings_Title_1.setObjectName(u"Settings_Title_1")
        self.Settings_Title_1.setMinimumSize(QSize(0, 70))
        self.Settings_Title_1.setMaximumSize(QSize(16777215, 70))
        font6 = QFont()
        font6.setFamilies([u"Microsoft YaHei UI"])
        font6.setPointSize(22)
        font6.setBold(True)
        self.Settings_Title_1.setFont(font6)
        self.Settings_Title_1.setStyleSheet(u"color: rgb(236, 230, 170);")
        self.Settings_Title_1.setAlignment(Qt.AlignmentFlag.AlignCenter)

        self.verticalLayout_18.addWidget(self.Settings_Title_1)

        self.horizontalLayout_42 = QHBoxLayout()
        self.horizontalLayout_42.setObjectName(u"horizontalLayout_42")
        self.Recipe_Content_1 = QHBoxLayout()
        self.Recipe_Content_1.setObjectName(u"Recipe_Content_1")
        self.Recipe_Content_1.setContentsMargins(0, -1, 5, -1)
        self.Recipe_List_Layout_1 = QVBoxLayout()
        self.Recipe_List_Layout_1.setObjectName(u"Recipe_List_Layout_1")
        self.Recipe_Toolbar_1 = QHBoxLayout()
        self.Recipe_Toolbar_1.setObjectName(u"Recipe_Toolbar_1")
        self.Recipe_Toolbar_1.setContentsMargins(0, -1, 0, -1)

        self.Recipe_List_Layout_1.addLayout(self.Recipe_Toolbar_1)

        self.Step_Toolbar_1 = QHBoxLayout()
        self.Step_Toolbar_1.setObjectName(u"Step_Toolbar_1")
        self.Add_Step_1 = QPushButton(self.Station_Page_1)
        self.Add_Step_1.setObjectName(u"Add_Step_1")
        self.Add_Step_1.setMinimumSize(QSize(140, 34))
        self.Add_Step_1.setCursor(QCursor(Qt.CursorShape.PointingHandCursor))
        self.Add_Step_1.setStyleSheet(u"\n"
"QPushButton {\n"
"    border: none;\n"
"    background-color: #70969F;\n"
"    border-radius: 5px;\n"
"}\n"
"\n"
"QPushButton:hover {\n"
"    background-color: rgba(255, 255, 255, 40);\n"
"}\n"
"\n"
"QPushButton:pressed {\n"
"    background-color: rgba(255, 255, 255, 70);\n"
"}")
        icon7 = QIcon()
        icon7.addFile(u":/Icons/icons/cil-plus.png", QSize(), QIcon.Mode.Normal, QIcon.State.Off)
        self.Add_Step_1.setIcon(icon7)

        self.Step_Toolbar_1.addWidget(self.Add_Step_1)

        self.horizontalSpacer_31 = QSpacerItem(40, 20, QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Minimum)

        self.Step_Toolbar_1.addItem(self.horizontalSpacer_31)

        self.Duplicate_Step_1 = QPushButton(self.Station_Page_1)
        self.Duplicate_Step_1.setObjectName(u"Duplicate_Step_1")
        self.Duplicate_Step_1.setMinimumSize(QSize(140, 34))
        self.Duplicate_Step_1.setCursor(QCursor(Qt.CursorShape.PointingHandCursor))
        self.Duplicate_Step_1.setStyleSheet(u"\n"
"QPushButton {\n"
"    border: none;\n"
"    background-color: #70969F;\n"
"    border-radius: 5px;\n"
"}\n"
"\n"
"QPushButton:hover {\n"
"    background-color: rgba(255, 255, 255, 40);\n"
"}\n"
"\n"
"QPushButton:pressed {\n"
"    background-color: rgba(255, 255, 255, 70);\n"
"}")
        icon8 = QIcon()
        icon8.addFile(u":/Icons/icons/cil-clone.png", QSize(), QIcon.Mode.Normal, QIcon.State.Off)
        self.Duplicate_Step_1.setIcon(icon8)

        self.Step_Toolbar_1.addWidget(self.Duplicate_Step_1)

        self.horizontalSpacer_32 = QSpacerItem(40, 20, QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Minimum)

        self.Step_Toolbar_1.addItem(self.horizontalSpacer_32)

        self.Delete_Step_1 = QPushButton(self.Station_Page_1)
        self.Delete_Step_1.setObjectName(u"Delete_Step_1")
        self.Delete_Step_1.setMinimumSize(QSize(140, 34))
        self.Delete_Step_1.setCursor(QCursor(Qt.CursorShape.PointingHandCursor))
        self.Delete_Step_1.setStyleSheet(u"\n"
"QPushButton {\n"
"    border: none;\n"
"    background-color: #70969F;\n"
"    border-radius: 5px;\n"
"}\n"
"\n"
"QPushButton:hover {\n"
"    background-color: rgba(255, 255, 255, 40);\n"
"}\n"
"\n"
"QPushButton:pressed {\n"
"    background-color: rgba(255, 255, 255, 70);\n"
"}")
        icon9 = QIcon()
        icon9.addFile(u":/Icons/icons/cil-x-circle.png", QSize(), QIcon.Mode.Normal, QIcon.State.Off)
        self.Delete_Step_1.setIcon(icon9)

        self.Step_Toolbar_1.addWidget(self.Delete_Step_1)

        self.horizontalSpacer_33 = QSpacerItem(40, 20, QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Minimum)

        self.Step_Toolbar_1.addItem(self.horizontalSpacer_33)

        self.Move_Up_1 = QPushButton(self.Station_Page_1)
        self.Move_Up_1.setObjectName(u"Move_Up_1")
        self.Move_Up_1.setMinimumSize(QSize(140, 34))
        self.Move_Up_1.setCursor(QCursor(Qt.CursorShape.PointingHandCursor))
        self.Move_Up_1.setStyleSheet(u"\n"
"QPushButton {\n"
"    border: none;\n"
"    background-color: #70969F;\n"
"    border-radius: 5px;\n"
"}\n"
"\n"
"QPushButton:hover {\n"
"    background-color: rgba(255, 255, 255, 40);\n"
"}\n"
"\n"
"QPushButton:pressed {\n"
"    background-color: rgba(255, 255, 255, 70);\n"
"}")
        icon10 = QIcon()
        icon10.addFile(u":/Icons/icons/cil-data-transfer-up.png", QSize(), QIcon.Mode.Normal, QIcon.State.Off)
        self.Move_Up_1.setIcon(icon10)

        self.Step_Toolbar_1.addWidget(self.Move_Up_1)

        self.horizontalSpacer_49 = QSpacerItem(40, 20, QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Minimum)

        self.Step_Toolbar_1.addItem(self.horizontalSpacer_49)

        self.Move_Down_1 = QPushButton(self.Station_Page_1)
        self.Move_Down_1.setObjectName(u"Move_Down_1")
        self.Move_Down_1.setMinimumSize(QSize(140, 34))
        self.Move_Down_1.setCursor(QCursor(Qt.CursorShape.PointingHandCursor))
        self.Move_Down_1.setStyleSheet(u"\n"
"QPushButton {\n"
"    border: none;\n"
"    background-color: #70969F;\n"
"    border-radius: 5px;\n"
"}\n"
"\n"
"QPushButton:hover {\n"
"    background-color: rgba(255, 255, 255, 40);\n"
"}\n"
"\n"
"QPushButton:pressed {\n"
"    background-color: rgba(255, 255, 255, 70);\n"
"}")
        icon11 = QIcon()
        icon11.addFile(u":/Icons/icons/cil-data-transfer-down.png", QSize(), QIcon.Mode.Normal, QIcon.State.Off)
        self.Move_Down_1.setIcon(icon11)

        self.Step_Toolbar_1.addWidget(self.Move_Down_1)

        self.horizontalSpacer_50 = QSpacerItem(40, 20, QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Minimum)

        self.Step_Toolbar_1.addItem(self.horizontalSpacer_50)

        self.Export_Recipe_1 = QPushButton(self.Station_Page_1)
        self.Export_Recipe_1.setObjectName(u"Export_Recipe_1")
        self.Export_Recipe_1.setMinimumSize(QSize(140, 34))
        self.Export_Recipe_1.setCursor(QCursor(Qt.CursorShape.PointingHandCursor))
        self.Export_Recipe_1.setStyleSheet(u"\n"
"QPushButton {\n"
"    border: none;\n"
"    background-color: #70969F;\n"
"    border-radius: 5px;\n"
"}\n"
"\n"
"QPushButton:hover {\n"
"    background-color: rgba(255, 255, 255, 40);\n"
"}\n"
"\n"
"QPushButton:pressed {\n"
"    background-color: rgba(255, 255, 255, 70);\n"
"}")
        icon12 = QIcon()
        icon12.addFile(u":/Icons/icons/cil-external-link.png", QSize(), QIcon.Mode.Normal, QIcon.State.Off)
        self.Export_Recipe_1.setIcon(icon12)

        self.Step_Toolbar_1.addWidget(self.Export_Recipe_1)

        self.horizontalSpacer_51 = QSpacerItem(40, 20, QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Minimum)

        self.Step_Toolbar_1.addItem(self.horizontalSpacer_51)

        self.Import_Recipe_1 = QPushButton(self.Station_Page_1)
        self.Import_Recipe_1.setObjectName(u"Import_Recipe_1")
        self.Import_Recipe_1.setMinimumSize(QSize(140, 34))
        self.Import_Recipe_1.setCursor(QCursor(Qt.CursorShape.PointingHandCursor))
        self.Import_Recipe_1.setStyleSheet(u"\n"
"QPushButton {\n"
"    border: none;\n"
"    background-color: #70969F;\n"
"    border-radius: 5px;\n"
"}\n"
"\n"
"QPushButton:hover {\n"
"    background-color: rgba(255, 255, 255, 40);\n"
"}\n"
"\n"
"QPushButton:pressed {\n"
"    background-color: rgba(255, 255, 255, 70);\n"
"}")
        icon13 = QIcon()
        icon13.addFile(u":/Icons/icons/cil-cloud-upload.png", QSize(), QIcon.Mode.Normal, QIcon.State.Off)
        self.Import_Recipe_1.setIcon(icon13)

        self.Step_Toolbar_1.addWidget(self.Import_Recipe_1)


        self.Recipe_List_Layout_1.addLayout(self.Step_Toolbar_1)

        self.Recipe_Table_1 = QTableWidget(self.Station_Page_1)
        if (self.Recipe_Table_1.columnCount() < 8):
            self.Recipe_Table_1.setColumnCount(8)
        __qtablewidgetitem = QTableWidgetItem()
        self.Recipe_Table_1.setHorizontalHeaderItem(0, __qtablewidgetitem)
        __qtablewidgetitem1 = QTableWidgetItem()
        self.Recipe_Table_1.setHorizontalHeaderItem(1, __qtablewidgetitem1)
        __qtablewidgetitem2 = QTableWidgetItem()
        self.Recipe_Table_1.setHorizontalHeaderItem(2, __qtablewidgetitem2)
        __qtablewidgetitem3 = QTableWidgetItem()
        self.Recipe_Table_1.setHorizontalHeaderItem(3, __qtablewidgetitem3)
        __qtablewidgetitem4 = QTableWidgetItem()
        self.Recipe_Table_1.setHorizontalHeaderItem(4, __qtablewidgetitem4)
        __qtablewidgetitem5 = QTableWidgetItem()
        self.Recipe_Table_1.setHorizontalHeaderItem(5, __qtablewidgetitem5)
        __qtablewidgetitem6 = QTableWidgetItem()
        self.Recipe_Table_1.setHorizontalHeaderItem(6, __qtablewidgetitem6)
        __qtablewidgetitem7 = QTableWidgetItem()
        self.Recipe_Table_1.setHorizontalHeaderItem(7, __qtablewidgetitem7)
        if (self.Recipe_Table_1.rowCount() < 3):
            self.Recipe_Table_1.setRowCount(3)
        __qtablewidgetitem8 = QTableWidgetItem()
        self.Recipe_Table_1.setVerticalHeaderItem(0, __qtablewidgetitem8)
        __qtablewidgetitem9 = QTableWidgetItem()
        self.Recipe_Table_1.setVerticalHeaderItem(1, __qtablewidgetitem9)
        __qtablewidgetitem10 = QTableWidgetItem()
        self.Recipe_Table_1.setVerticalHeaderItem(2, __qtablewidgetitem10)
        __qtablewidgetitem11 = QTableWidgetItem()
        self.Recipe_Table_1.setItem(0, 0, __qtablewidgetitem11)
        __qtablewidgetitem12 = QTableWidgetItem()
        self.Recipe_Table_1.setItem(0, 1, __qtablewidgetitem12)
        __qtablewidgetitem13 = QTableWidgetItem()
        self.Recipe_Table_1.setItem(0, 2, __qtablewidgetitem13)
        __qtablewidgetitem14 = QTableWidgetItem()
        self.Recipe_Table_1.setItem(0, 3, __qtablewidgetitem14)
        __qtablewidgetitem15 = QTableWidgetItem()
        self.Recipe_Table_1.setItem(0, 4, __qtablewidgetitem15)
        __qtablewidgetitem16 = QTableWidgetItem()
        self.Recipe_Table_1.setItem(0, 5, __qtablewidgetitem16)
        __qtablewidgetitem17 = QTableWidgetItem()
        self.Recipe_Table_1.setItem(0, 6, __qtablewidgetitem17)
        __qtablewidgetitem18 = QTableWidgetItem()
        self.Recipe_Table_1.setItem(0, 7, __qtablewidgetitem18)
        __qtablewidgetitem19 = QTableWidgetItem()
        self.Recipe_Table_1.setItem(1, 0, __qtablewidgetitem19)
        __qtablewidgetitem20 = QTableWidgetItem()
        self.Recipe_Table_1.setItem(1, 1, __qtablewidgetitem20)
        __qtablewidgetitem21 = QTableWidgetItem()
        self.Recipe_Table_1.setItem(1, 2, __qtablewidgetitem21)
        __qtablewidgetitem22 = QTableWidgetItem()
        self.Recipe_Table_1.setItem(1, 3, __qtablewidgetitem22)
        __qtablewidgetitem23 = QTableWidgetItem()
        self.Recipe_Table_1.setItem(1, 4, __qtablewidgetitem23)
        __qtablewidgetitem24 = QTableWidgetItem()
        self.Recipe_Table_1.setItem(1, 5, __qtablewidgetitem24)
        __qtablewidgetitem25 = QTableWidgetItem()
        self.Recipe_Table_1.setItem(1, 6, __qtablewidgetitem25)
        __qtablewidgetitem26 = QTableWidgetItem()
        self.Recipe_Table_1.setItem(1, 7, __qtablewidgetitem26)
        __qtablewidgetitem27 = QTableWidgetItem()
        self.Recipe_Table_1.setItem(2, 0, __qtablewidgetitem27)
        __qtablewidgetitem28 = QTableWidgetItem()
        self.Recipe_Table_1.setItem(2, 1, __qtablewidgetitem28)
        __qtablewidgetitem29 = QTableWidgetItem()
        self.Recipe_Table_1.setItem(2, 2, __qtablewidgetitem29)
        __qtablewidgetitem30 = QTableWidgetItem()
        self.Recipe_Table_1.setItem(2, 3, __qtablewidgetitem30)
        __qtablewidgetitem31 = QTableWidgetItem()
        self.Recipe_Table_1.setItem(2, 4, __qtablewidgetitem31)
        __qtablewidgetitem32 = QTableWidgetItem()
        self.Recipe_Table_1.setItem(2, 5, __qtablewidgetitem32)
        __qtablewidgetitem33 = QTableWidgetItem()
        self.Recipe_Table_1.setItem(2, 6, __qtablewidgetitem33)
        __qtablewidgetitem34 = QTableWidgetItem()
        self.Recipe_Table_1.setItem(2, 7, __qtablewidgetitem34)
        self.Recipe_Table_1.setObjectName(u"Recipe_Table_1")
        self.Recipe_Table_1.setMinimumSize(QSize(1300, 220))
        self.Recipe_Table_1.setMaximumSize(QSize(1300, 16777215))
        self.Recipe_Table_1.setStyleSheet(u"font: 13pt \"Segoe UI\";\n"
"\n"
"color: #E1E9DC")
        self.Recipe_Table_1.setEditTriggers(QAbstractItemView.EditTrigger.NoEditTriggers)
        self.Recipe_Table_1.setAlternatingRowColors(True)
        self.Recipe_Table_1.setSelectionMode(QAbstractItemView.SelectionMode.SingleSelection)
        self.Recipe_Table_1.setSelectionBehavior(QAbstractItemView.SelectionBehavior.SelectRows)
        self.Recipe_Table_1.setShowGrid(False)
        self.Recipe_Table_1.setRowCount(3)
        self.Recipe_Table_1.horizontalHeader().setDefaultSectionSize(150)
        self.Recipe_Table_1.horizontalHeader().setStretchLastSection(True)
        self.Recipe_Table_1.verticalHeader().setVisible(False)
        self.Recipe_Table_1.verticalHeader().setDefaultSectionSize(40)

        self.Recipe_List_Layout_1.addWidget(self.Recipe_Table_1)


        self.Recipe_Content_1.addLayout(self.Recipe_List_Layout_1)

        self.horizontalSpacer_52 = QSpacerItem(40, 20, QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Minimum)

        self.Recipe_Content_1.addItem(self.horizontalSpacer_52)

        self.Recipe_Content_1.setStretch(0, 1)

        self.horizontalLayout_42.addLayout(self.Recipe_Content_1)

        self.verticalLayout_17 = QVBoxLayout()
        self.verticalLayout_17.setObjectName(u"verticalLayout_17")
        self.Calibration_Open_1 = QPushButton(self.Station_Page_1)
        self.Calibration_Open_1.setObjectName(u"Calibration_Open_1")
        self.Calibration_Open_1.setMinimumSize(QSize(150, 50))
        self.Calibration_Open_1.setMaximumSize(QSize(150, 50))
        self.Calibration_Open_1.setCursor(QCursor(Qt.CursorShape.PointingHandCursor))
        self.Calibration_Open_1.setStyleSheet(u"\n"
"\n"
"\n"
"QPushButton {\n"
"    border: none;\n"
"background-color: rgb(92, 167, 186);\n"
"    border-radius: 5px;\n"
"}\n"
"\n"
"QPushButton:hover {\n"
"    background-color: rgba(255, 255, 255, 40);\n"
"}\n"
"\n"
"QPushButton:pressed {\n"
"    background-color: rgba(255, 255, 255, 70);\n"
"}")
        icon14 = QIcon()
        icon14.addFile(u":/Icons/icons/cil-cursor.png", QSize(), QIcon.Mode.Normal, QIcon.State.Off)
        self.Calibration_Open_1.setIcon(icon14)

        self.verticalLayout_17.addWidget(self.Calibration_Open_1, 0, Qt.AlignmentFlag.AlignHCenter)

        self.verticalLayout_15 = QVBoxLayout()
        self.verticalLayout_15.setObjectName(u"verticalLayout_15")
        self.horizontalLayout_30 = QHBoxLayout()
        self.horizontalLayout_30.setObjectName(u"horizontalLayout_30")
        self.Run_Time_Label_1 = QLabel(self.Station_Page_1)
        self.Run_Time_Label_1.setObjectName(u"Run_Time_Label_1")
        self.Run_Time_Label_1.setMaximumSize(QSize(55555, 16777215))
        self.Run_Time_Label_1.setStyleSheet(u"color: rgb(176, 223, 131);\n"
"font: 12pt \"Segoe UI\";")
        self.Run_Time_Label_1.setAlignment(Qt.AlignmentFlag.AlignBottom|Qt.AlignmentFlag.AlignLeading|Qt.AlignmentFlag.AlignLeft)

        self.horizontalLayout_30.addWidget(self.Run_Time_Label_1)

        self.Current_F_1 = QLabel(self.Station_Page_1)
        self.Current_F_1.setObjectName(u"Current_F_1")
        self.Current_F_1.setStyleSheet(u"font: 12pt \"Segoe UI\";")
        self.Current_F_1.setAlignment(Qt.AlignmentFlag.AlignBottom|Qt.AlignmentFlag.AlignRight|Qt.AlignmentFlag.AlignTrailing)

        self.horizontalLayout_30.addWidget(self.Current_F_1)


        self.verticalLayout_15.addLayout(self.horizontalLayout_30)

        self.label_12 = QLabel(self.Station_Page_1)
        self.label_12.setObjectName(u"label_12")
        self.label_12.setStyleSheet(u"font: 20pt \"Segoe UI\";\n"
"color: rgb(255, 253, 153);")
        self.label_12.setAlignment(Qt.AlignmentFlag.AlignCenter)

        self.verticalLayout_15.addWidget(self.label_12)

        self.horizontalLayout_27 = QHBoxLayout()
        self.horizontalLayout_27.setObjectName(u"horizontalLayout_27")
        self.Step_Action_Label_1 = QLabel(self.Station_Page_1)
        self.Step_Action_Label_1.setObjectName(u"Step_Action_Label_1")
        self.Step_Action_Label_1.setMinimumSize(QSize(0, 50))
        self.Step_Action_Label_1.setMaximumSize(QSize(16777215, 50))
        self.Step_Action_Label_1.setStyleSheet(u"color: rgb(196, 226, 216);\n"
"font: 15pt \"Segoe UI\";")

        self.horizontalLayout_27.addWidget(self.Step_Action_Label_1)

        self.horizontalSpacer_34 = QSpacerItem(40, 20, QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Minimum)

        self.horizontalLayout_27.addItem(self.horizontalSpacer_34)

        self.Step_Action_1 = QComboBox(self.Station_Page_1)
        self.Step_Action_1.addItem("")
        self.Step_Action_1.addItem("")
        self.Step_Action_1.addItem("")
        self.Step_Action_1.addItem("")
        self.Step_Action_1.addItem("")
        self.Step_Action_1.setObjectName(u"Step_Action_1")
        self.Step_Action_1.setMinimumSize(QSize(200, 50))
        self.Step_Action_1.setMaximumSize(QSize(200, 50))
        self.Step_Action_1.setStyleSheet(u"color: rgb(196, 226, 216);\n"
"font: 15pt \"Segoe UI\";")

        self.horizontalLayout_27.addWidget(self.Step_Action_1)


        self.verticalLayout_15.addLayout(self.horizontalLayout_27)

        self.horizontalLayout_31 = QHBoxLayout()
        self.horizontalLayout_31.setObjectName(u"horizontalLayout_31")
        self.Step_Target_Label_1 = QLabel(self.Station_Page_1)
        self.Step_Target_Label_1.setObjectName(u"Step_Target_Label_1")
        self.Step_Target_Label_1.setMinimumSize(QSize(0, 50))
        self.Step_Target_Label_1.setMaximumSize(QSize(16777215, 50))
        self.Step_Target_Label_1.setStyleSheet(u"color: rgb(196, 226, 216);\n"
"font: 15pt \"Segoe UI\";")

        self.horizontalLayout_31.addWidget(self.Step_Target_Label_1)

        self.horizontalSpacer_35 = QSpacerItem(40, 20, QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Minimum)

        self.horizontalLayout_31.addItem(self.horizontalSpacer_35)

        self.Step_Target_1 = QDoubleSpinBox(self.Station_Page_1)
        self.Step_Target_1.setObjectName(u"Step_Target_1")
        self.Step_Target_1.setMinimumSize(QSize(200, 50))
        self.Step_Target_1.setMaximumSize(QSize(200, 50))
        self.Step_Target_1.setStyleSheet(u"color: rgb(196, 226, 216);\n"
"font: 15pt \"Segoe UI\";")
        self.Step_Target_1.setKeyboardTracking(False)
        self.Step_Target_1.setDecimals(0)
        self.Step_Target_1.setMinimum(-3200.000000000000000)
        self.Step_Target_1.setMaximum(0.000000000000000)
        self.Step_Target_1.setValue(0.000000000000000)

        self.horizontalLayout_31.addWidget(self.Step_Target_1)


        self.verticalLayout_15.addLayout(self.horizontalLayout_31)

        self.horizontalLayout_32 = QHBoxLayout()
        self.horizontalLayout_32.setObjectName(u"horizontalLayout_32")
        self.Step_Speed_Label_1 = QLabel(self.Station_Page_1)
        self.Step_Speed_Label_1.setObjectName(u"Step_Speed_Label_1")
        self.Step_Speed_Label_1.setMinimumSize(QSize(0, 50))
        self.Step_Speed_Label_1.setMaximumSize(QSize(16777215, 50))
        self.Step_Speed_Label_1.setStyleSheet(u"color: rgb(196, 226, 216);\n"
"font: 15pt \"Segoe UI\";")

        self.horizontalLayout_32.addWidget(self.Step_Speed_Label_1)

        self.horizontalSpacer_36 = QSpacerItem(40, 20, QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Minimum)

        self.horizontalLayout_32.addItem(self.horizontalSpacer_36)

        self.Step_Speed_1 = QDoubleSpinBox(self.Station_Page_1)
        self.Step_Speed_1.setObjectName(u"Step_Speed_1")
        self.Step_Speed_1.setMinimumSize(QSize(200, 50))
        self.Step_Speed_1.setMaximumSize(QSize(200, 50))
        self.Step_Speed_1.setStyleSheet(u"color: rgb(196, 226, 216);\n"
"font: 15pt \"Segoe UI\";")
        self.Step_Speed_1.setKeyboardTracking(False)
        self.Step_Speed_1.setDecimals(0)
        self.Step_Speed_1.setMinimum(0.000000000000000)
        self.Step_Speed_1.setMaximum(1000000.000000000000000)
        self.Step_Speed_1.setValue(0.000000000000000)

        self.horizontalLayout_32.addWidget(self.Step_Speed_1)


        self.verticalLayout_15.addLayout(self.horizontalLayout_32)

        self.horizontalLayout_33 = QHBoxLayout()
        self.horizontalLayout_33.setObjectName(u"horizontalLayout_33")
        self.Step_Completion_Label_1 = QLabel(self.Station_Page_1)
        self.Step_Completion_Label_1.setObjectName(u"Step_Completion_Label_1")
        self.Step_Completion_Label_1.setMinimumSize(QSize(0, 50))
        self.Step_Completion_Label_1.setMaximumSize(QSize(16777215, 50))
        self.Step_Completion_Label_1.setStyleSheet(u"color: rgb(196, 226, 216);\n"
"font: 15pt \"Segoe UI\";")

        self.horizontalLayout_33.addWidget(self.Step_Completion_Label_1)

        self.horizontalSpacer_37 = QSpacerItem(40, 20, QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Minimum)

        self.horizontalLayout_33.addItem(self.horizontalSpacer_37)

        self.Step_Completion_1 = QComboBox(self.Station_Page_1)
        self.Step_Completion_1.addItem("")
        self.Step_Completion_1.addItem("")
        self.Step_Completion_1.setObjectName(u"Step_Completion_1")
        self.Step_Completion_1.setMinimumSize(QSize(200, 50))
        self.Step_Completion_1.setMaximumSize(QSize(200, 50))
        self.Step_Completion_1.setStyleSheet(u"color: rgb(196, 226, 216);\n"
"font: 15pt \"Segoe UI\";")

        self.horizontalLayout_33.addWidget(self.Step_Completion_1)


        self.verticalLayout_15.addLayout(self.horizontalLayout_33)

        self.horizontalLayout_34 = QHBoxLayout()
        self.horizontalLayout_34.setObjectName(u"horizontalLayout_34")
        self.Step_Field_Label_4_1 = QLabel(self.Station_Page_1)
        self.Step_Field_Label_4_1.setObjectName(u"Step_Field_Label_4_1")
        self.Step_Field_Label_4_1.setMinimumSize(QSize(0, 50))
        self.Step_Field_Label_4_1.setMaximumSize(QSize(16777215, 50))
        self.Step_Field_Label_4_1.setStyleSheet(u"color: rgb(196, 226, 216);\n"
"font: 15pt \"Segoe UI\";")

        self.horizontalLayout_34.addWidget(self.Step_Field_Label_4_1)

        self.horizontalSpacer_38 = QSpacerItem(40, 20, QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Minimum)

        self.horizontalLayout_34.addItem(self.horizontalSpacer_38)

        self.Step_Dwell_1 = QDoubleSpinBox(self.Station_Page_1)
        self.Step_Dwell_1.setObjectName(u"Step_Dwell_1")
        self.Step_Dwell_1.setMinimumSize(QSize(200, 50))
        self.Step_Dwell_1.setMaximumSize(QSize(200, 50))
        self.Step_Dwell_1.setStyleSheet(u"color: rgb(196, 226, 216);\n"
"font: 15pt \"Segoe UI\";")
        self.Step_Dwell_1.setKeyboardTracking(False)
        self.Step_Dwell_1.setDecimals(3)
        self.Step_Dwell_1.setMinimum(0.000000000000000)
        self.Step_Dwell_1.setMaximum(3600.000000000000000)
        self.Step_Dwell_1.setValue(0.000000000000000)

        self.horizontalLayout_34.addWidget(self.Step_Dwell_1)


        self.verticalLayout_15.addLayout(self.horizontalLayout_34)

        self.horizontalLayout_35 = QHBoxLayout()
        self.horizontalLayout_35.setObjectName(u"horizontalLayout_35")
        self.Step_Field_Label_5_1 = QLabel(self.Station_Page_1)
        self.Step_Field_Label_5_1.setObjectName(u"Step_Field_Label_5_1")
        self.Step_Field_Label_5_1.setMinimumSize(QSize(0, 50))
        self.Step_Field_Label_5_1.setMaximumSize(QSize(16777215, 50))
        self.Step_Field_Label_5_1.setStyleSheet(u"color: rgb(196, 226, 216);\n"
"font: 15pt \"Segoe UI\";")

        self.horizontalLayout_35.addWidget(self.Step_Field_Label_5_1)

        self.horizontalSpacer_39 = QSpacerItem(40, 20, QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Minimum)

        self.horizontalLayout_35.addItem(self.horizontalSpacer_39)

        self.Step_Sample_1 = QCheckBox(self.Station_Page_1)
        self.Step_Sample_1.setObjectName(u"Step_Sample_1")
        self.Step_Sample_1.setMinimumSize(QSize(200, 50))
        self.Step_Sample_1.setMaximumSize(QSize(200, 50))
        self.Step_Sample_1.setStyleSheet(u"color: rgb(196, 226, 216);\n"
"font: 15pt \"Segoe UI\";")

        self.horizontalLayout_35.addWidget(self.Step_Sample_1)


        self.verticalLayout_15.addLayout(self.horizontalLayout_35)

        self.horizontalLayout_36 = QHBoxLayout()
        self.horizontalLayout_36.setObjectName(u"horizontalLayout_36")
        self.Step_Field_Label_6_1 = QLabel(self.Station_Page_1)
        self.Step_Field_Label_6_1.setObjectName(u"Step_Field_Label_6_1")
        self.Step_Field_Label_6_1.setMinimumSize(QSize(0, 50))
        self.Step_Field_Label_6_1.setMaximumSize(QSize(16777215, 50))
        self.Step_Field_Label_6_1.setStyleSheet(u"color: rgb(196, 226, 216);\n"
"font: 15pt \"Segoe UI\";")

        self.horizontalLayout_36.addWidget(self.Step_Field_Label_6_1)

        self.horizontalSpacer_40 = QSpacerItem(40, 20, QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Minimum)

        self.horizontalLayout_36.addItem(self.horizontalSpacer_40)

        self.Step_Note_1 = QLineEdit(self.Station_Page_1)
        self.Step_Note_1.setObjectName(u"Step_Note_1")
        self.Step_Note_1.setMinimumSize(QSize(200, 50))
        self.Step_Note_1.setMaximumSize(QSize(200, 50))
        self.Step_Note_1.setStyleSheet(u"color: rgb(196, 226, 216);\n"
"font: 15pt \"Segoe UI\";")
        self.Step_Note_1.setMaxLength(200)

        self.horizontalLayout_36.addWidget(self.Step_Note_1)


        self.verticalLayout_15.addLayout(self.horizontalLayout_36)

        self.horizontalLayout_37 = QHBoxLayout()
        self.horizontalLayout_37.setObjectName(u"horizontalLayout_37")
        self.Step_Force_Target_Label_1 = QLabel(self.Station_Page_1)
        self.Step_Force_Target_Label_1.setObjectName(u"Step_Force_Target_Label_1")
        self.Step_Force_Target_Label_1.setMinimumSize(QSize(0, 50))
        self.Step_Force_Target_Label_1.setMaximumSize(QSize(16777215, 50))
        self.Step_Force_Target_Label_1.setStyleSheet(u"color: rgb(196, 226, 216);\n"
"font: 15pt \"Segoe UI\";")

        self.horizontalLayout_37.addWidget(self.Step_Force_Target_Label_1)

        self.horizontalSpacer_41 = QSpacerItem(40, 20, QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Minimum)

        self.horizontalLayout_37.addItem(self.horizontalSpacer_41)

        self.Step_Force_Target_1 = QDoubleSpinBox(self.Station_Page_1)
        self.Step_Force_Target_1.setObjectName(u"Step_Force_Target_1")
        self.Step_Force_Target_1.setMinimumSize(QSize(200, 50))
        self.Step_Force_Target_1.setMaximumSize(QSize(200, 50))
        self.Step_Force_Target_1.setStyleSheet(u"color: rgb(196, 226, 216);\n"
"font: 15pt \"Segoe UI\";")
        self.Step_Force_Target_1.setKeyboardTracking(False)
        self.Step_Force_Target_1.setDecimals(0)
        self.Step_Force_Target_1.setMinimum(-1000000.000000000000000)
        self.Step_Force_Target_1.setMaximum(1000000.000000000000000)
        self.Step_Force_Target_1.setValue(0.000000000000000)

        self.horizontalLayout_37.addWidget(self.Step_Force_Target_1)


        self.verticalLayout_15.addLayout(self.horizontalLayout_37)

        self.horizontalLayout_38 = QHBoxLayout()
        self.horizontalLayout_38.setObjectName(u"horizontalLayout_38")
        self.Step_Force_Speed_Label_1 = QLabel(self.Station_Page_1)
        self.Step_Force_Speed_Label_1.setObjectName(u"Step_Force_Speed_Label_1")
        self.Step_Force_Speed_Label_1.setMinimumSize(QSize(0, 50))
        self.Step_Force_Speed_Label_1.setMaximumSize(QSize(16777215, 50))
        self.Step_Force_Speed_Label_1.setStyleSheet(u"color: rgb(196, 226, 216);\n"
"font: 15pt \"Segoe UI\";")

        self.horizontalLayout_38.addWidget(self.Step_Force_Speed_Label_1)

        self.horizontalSpacer_42 = QSpacerItem(40, 20, QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Minimum)

        self.horizontalLayout_38.addItem(self.horizontalSpacer_42)

        self.Step_Force_Speed_1 = QDoubleSpinBox(self.Station_Page_1)
        self.Step_Force_Speed_1.setObjectName(u"Step_Force_Speed_1")
        self.Step_Force_Speed_1.setMinimumSize(QSize(200, 50))
        self.Step_Force_Speed_1.setMaximumSize(QSize(200, 50))
        self.Step_Force_Speed_1.setStyleSheet(u"color: rgb(196, 226, 216);\n"
"font: 15pt \"Segoe UI\";")
        self.Step_Force_Speed_1.setKeyboardTracking(False)
        self.Step_Force_Speed_1.setDecimals(0)
        self.Step_Force_Speed_1.setMinimum(0.000000000000000)
        self.Step_Force_Speed_1.setMaximum(1000000.000000000000000)
        self.Step_Force_Speed_1.setValue(15.000000000000000)

        self.horizontalLayout_38.addWidget(self.Step_Force_Speed_1)


        self.verticalLayout_15.addLayout(self.horizontalLayout_38)


        self.verticalLayout_17.addLayout(self.verticalLayout_15)

        self.verticalLayout_16 = QVBoxLayout()
        self.verticalLayout_16.setObjectName(u"verticalLayout_16")
        self.label_11 = QLabel(self.Station_Page_1)
        self.label_11.setObjectName(u"label_11")
        self.label_11.setStyleSheet(u"font: 20pt \"Segoe UI\";\n"
"color: rgb(255, 253, 153);")
        self.label_11.setAlignment(Qt.AlignmentFlag.AlignCenter)

        self.verticalLayout_16.addWidget(self.label_11)

        self.horizontalLayout_39 = QHBoxLayout()
        self.horizontalLayout_39.setObjectName(u"horizontalLayout_39")
        self.Torque_Min_Label_1 = QLabel(self.Station_Page_1)
        self.Torque_Min_Label_1.setObjectName(u"Torque_Min_Label_1")
        self.Torque_Min_Label_1.setMinimumSize(QSize(0, 50))
        self.Torque_Min_Label_1.setMaximumSize(QSize(16777215, 50))
        self.Torque_Min_Label_1.setStyleSheet(u"font: 16pt \"Segoe UI\";")

        self.horizontalLayout_39.addWidget(self.Torque_Min_Label_1)

        self.horizontalSpacer_43 = QSpacerItem(40, 20, QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Minimum)

        self.horizontalLayout_39.addItem(self.horizontalSpacer_43)

        self.Torque_Min_1 = QDoubleSpinBox(self.Station_Page_1)
        self.Torque_Min_1.setObjectName(u"Torque_Min_1")
        self.Torque_Min_1.setMinimumSize(QSize(0, 40))
        self.Torque_Min_1.setMaximumSize(QSize(16777215, 40))
        self.Torque_Min_1.setStyleSheet(u"font: 16pt \"Segoe UI\";")
        self.Torque_Min_1.setKeyboardTracking(False)
        self.Torque_Min_1.setDecimals(1)
        self.Torque_Min_1.setMinimum(0.000000000000000)
        self.Torque_Min_1.setMaximum(1000000.000000000000000)
        self.Torque_Min_1.setSingleStep(0.100000000000000)
        self.Torque_Min_1.setValue(24.000000000000000)

        self.horizontalLayout_39.addWidget(self.Torque_Min_1)


        self.verticalLayout_16.addLayout(self.horizontalLayout_39)

        self.horizontalLayout_40 = QHBoxLayout()
        self.horizontalLayout_40.setObjectName(u"horizontalLayout_40")
        self.Torque_Max_Label_1 = QLabel(self.Station_Page_1)
        self.Torque_Max_Label_1.setObjectName(u"Torque_Max_Label_1")
        self.Torque_Max_Label_1.setStyleSheet(u"font: 16pt \"Segoe UI\";")

        self.horizontalLayout_40.addWidget(self.Torque_Max_Label_1)

        self.horizontalSpacer_44 = QSpacerItem(40, 20, QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Minimum)

        self.horizontalLayout_40.addItem(self.horizontalSpacer_44)

        self.Torque_Max_1 = QDoubleSpinBox(self.Station_Page_1)
        self.Torque_Max_1.setObjectName(u"Torque_Max_1")
        self.Torque_Max_1.setMinimumSize(QSize(0, 40))
        self.Torque_Max_1.setMaximumSize(QSize(16777215, 40))
        self.Torque_Max_1.setStyleSheet(u"font: 16pt \"Segoe UI\";")
        self.Torque_Max_1.setKeyboardTracking(False)
        self.Torque_Max_1.setDecimals(1)
        self.Torque_Max_1.setMinimum(0.000000000000000)
        self.Torque_Max_1.setMaximum(1000000.000000000000000)
        self.Torque_Max_1.setSingleStep(0.100000000000000)
        self.Torque_Max_1.setValue(28.000000000000000)

        self.horizontalLayout_40.addWidget(self.Torque_Max_1)


        self.verticalLayout_16.addLayout(self.horizontalLayout_40)

        self.horizontalLayout_41 = QHBoxLayout()
        self.horizontalLayout_41.setObjectName(u"horizontalLayout_41")
        self.Torque_Min_Label_4 = QLabel(self.Station_Page_1)
        self.Torque_Min_Label_4.setObjectName(u"Torque_Min_Label_4")
        self.Torque_Min_Label_4.setMinimumSize(QSize(0, 50))
        self.Torque_Min_Label_4.setMaximumSize(QSize(16777215, 50))
        self.Torque_Min_Label_4.setStyleSheet(u"font: 16pt \"Segoe UI\";")

        self.horizontalLayout_41.addWidget(self.Torque_Min_Label_4)

        self.horizontalSpacer_45 = QSpacerItem(40, 20, QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Minimum)

        self.horizontalLayout_41.addItem(self.horizontalSpacer_45)

        self.Tickpoint_Torque_Min_1 = QDoubleSpinBox(self.Station_Page_1)
        self.Tickpoint_Torque_Min_1.setObjectName(u"Tickpoint_Torque_Min_1")
        self.Tickpoint_Torque_Min_1.setMinimumSize(QSize(0, 40))
        self.Tickpoint_Torque_Min_1.setMaximumSize(QSize(16777215, 40))
        self.Tickpoint_Torque_Min_1.setStyleSheet(u"font: 16pt \"Segoe UI\";")
        self.Tickpoint_Torque_Min_1.setKeyboardTracking(False)
        self.Tickpoint_Torque_Min_1.setDecimals(1)
        self.Tickpoint_Torque_Min_1.setMinimum(0.000000000000000)
        self.Tickpoint_Torque_Min_1.setMaximum(1000000.000000000000000)
        self.Tickpoint_Torque_Min_1.setSingleStep(0.100000000000000)
        self.Tickpoint_Torque_Min_1.setValue(24.000000000000000)

        self.horizontalLayout_41.addWidget(self.Tickpoint_Torque_Min_1)


        self.verticalLayout_16.addLayout(self.horizontalLayout_41)

        self.verticalSpacer_33 = QSpacerItem(20, 20, QSizePolicy.Policy.Minimum, QSizePolicy.Policy.Fixed)

        self.verticalLayout_16.addItem(self.verticalSpacer_33)


        self.verticalLayout_17.addLayout(self.verticalLayout_16)


        self.horizontalLayout_42.addLayout(self.verticalLayout_17)


        self.verticalLayout_18.addLayout(self.horizontalLayout_42)

        self.horizontalLayout_28 = QHBoxLayout()
        self.horizontalLayout_28.setObjectName(u"horizontalLayout_28")
        self.Motion_Toolbar_1 = QHBoxLayout()
        self.Motion_Toolbar_1.setObjectName(u"Motion_Toolbar_1")
        self.horizontalSpacer_26 = QSpacerItem(40, 20, QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Minimum)

        self.Motion_Toolbar_1.addItem(self.horizontalSpacer_26)

        self.Run_Step_1 = QPushButton(self.Station_Page_1)
        self.Run_Step_1.setObjectName(u"Run_Step_1")
        self.Run_Step_1.setEnabled(True)
        self.Run_Step_1.setMinimumSize(QSize(150, 30))
        self.Run_Step_1.setMaximumSize(QSize(150, 50))
        self.Run_Step_1.setCursor(QCursor(Qt.CursorShape.PointingHandCursor))
        self.Run_Step_1.setStyleSheet(u"QPushButton {\n"
"    border: none;\n"
"    background-color: #269D81;\n"
"    border-radius: 5px;\n"
"}\n"
"\n"
"QPushButton:hover {\n"
"    background-color: rgba(255, 255, 255, 40);\n"
"}\n"
"\n"
"QPushButton:pressed {\n"
"    background-color: rgba(255, 255, 255, 70);\n"
"}")
        icon15 = QIcon()
        icon15.addFile(u":/Icons/icons/cil-media-play.png", QSize(), QIcon.Mode.Normal, QIcon.State.Off)
        self.Run_Step_1.setIcon(icon15)
        self.Run_Step_1.setAutoRepeat(False)

        self.Motion_Toolbar_1.addWidget(self.Run_Step_1)

        self.horizontalSpacer_27 = QSpacerItem(40, 20, QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Minimum)

        self.Motion_Toolbar_1.addItem(self.horizontalSpacer_27)

        self.Run_Flow_1 = QPushButton(self.Station_Page_1)
        self.Run_Flow_1.setObjectName(u"Run_Flow_1")
        self.Run_Flow_1.setEnabled(True)
        self.Run_Flow_1.setMinimumSize(QSize(150, 30))
        self.Run_Flow_1.setMaximumSize(QSize(150, 50))
        self.Run_Flow_1.setCursor(QCursor(Qt.CursorShape.PointingHandCursor))
        self.Run_Flow_1.setStyleSheet(u"\n"
"QPushButton {\n"
"    border: none;\n"
"    background-color: rgb(1, 77, 103);\n"
"    border-radius: 5px;\n"
"}\n"
"\n"
"QPushButton:hover {\n"
"    background-color: rgba(255, 255, 255, 40);\n"
"}\n"
"\n"
"QPushButton:pressed {\n"
"    background-color: rgba(255, 255, 255, 70);\n"
"}")
        icon16 = QIcon()
        icon16.addFile(u":/Icons/icons/cil-media-skip-forward.png", QSize(), QIcon.Mode.Normal, QIcon.State.Off)
        self.Run_Flow_1.setIcon(icon16)
        self.Run_Flow_1.setAutoRepeat(False)

        self.Motion_Toolbar_1.addWidget(self.Run_Flow_1)

        self.horizontalSpacer_28 = QSpacerItem(40, 20, QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Minimum)

        self.Motion_Toolbar_1.addItem(self.horizontalSpacer_28)

        self.Stop_Motion_1 = QPushButton(self.Station_Page_1)
        self.Stop_Motion_1.setObjectName(u"Stop_Motion_1")
        self.Stop_Motion_1.setEnabled(True)
        self.Stop_Motion_1.setMinimumSize(QSize(150, 30))
        self.Stop_Motion_1.setMaximumSize(QSize(150, 50))
        self.Stop_Motion_1.setCursor(QCursor(Qt.CursorShape.PointingHandCursor))
        self.Stop_Motion_1.setStyleSheet(u"\n"
"\n"
"QPushButton {\n"
"    border: none;\n"
"    background-color: rgb(247, 68, 97);\n"
"    border-radius: 5px;\n"
"}\n"
"\n"
"QPushButton:hover {\n"
"    background-color: rgba(255, 255, 255, 40);\n"
"}\n"
"\n"
"QPushButton:pressed {\n"
"    background-color: rgba(255, 255, 255, 70);\n"
"}")
        icon17 = QIcon()
        icon17.addFile(u":/Icons/icons/cil-power-standby.png", QSize(), QIcon.Mode.Normal, QIcon.State.Off)
        self.Stop_Motion_1.setIcon(icon17)
        self.Stop_Motion_1.setAutoRepeat(False)

        self.Motion_Toolbar_1.addWidget(self.Stop_Motion_1)

        self.horizontalSpacer_29 = QSpacerItem(40, 20, QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Minimum)

        self.Motion_Toolbar_1.addItem(self.horizontalSpacer_29)

        self.Station_Reset_1 = QPushButton(self.Station_Page_1)
        self.Station_Reset_1.setObjectName(u"Station_Reset_1")
        self.Station_Reset_1.setMinimumSize(QSize(150, 30))
        self.Station_Reset_1.setMaximumSize(QSize(150, 50))
        self.Station_Reset_1.setCursor(QCursor(Qt.CursorShape.PointingHandCursor))
        self.Station_Reset_1.setStyleSheet(u"\n"
"\n"
"\n"
"QPushButton {\n"
"    border: none;\n"
"background-color: rgb(107, 90, 82);\n"
"    border-radius: 5px;\n"
"}\n"
"\n"
"QPushButton:hover {\n"
"    background-color: rgba(255, 255, 255, 40);\n"
"}\n"
"\n"
"QPushButton:pressed {\n"
"    background-color: rgba(255, 255, 255, 70);\n"
"}")
        icon18 = QIcon()
        icon18.addFile(u":/Icons/icons/cil-reload.png", QSize(), QIcon.Mode.Normal, QIcon.State.Off)
        self.Station_Reset_1.setIcon(icon18)
        self.Station_Reset_1.setAutoRepeat(False)

        self.Motion_Toolbar_1.addWidget(self.Station_Reset_1)

        self.horizontalSpacer_30 = QSpacerItem(300, 20, QSizePolicy.Policy.Fixed, QSizePolicy.Policy.Minimum)

        self.Motion_Toolbar_1.addItem(self.horizontalSpacer_30)

        self.Save_Recipe_1 = QPushButton(self.Station_Page_1)
        self.Save_Recipe_1.setObjectName(u"Save_Recipe_1")
        self.Save_Recipe_1.setMinimumSize(QSize(150, 30))
        self.Save_Recipe_1.setMaximumSize(QSize(150, 50))
        self.Save_Recipe_1.setCursor(QCursor(Qt.CursorShape.PointingHandCursor))
        self.Save_Recipe_1.setStyleSheet(u"\n"
"\n"
"QPushButton {\n"
"    border: none;\n"
"background-color: #068043;\n"
"    border-radius: 5px;\n"
"}\n"
"\n"
"QPushButton:hover {\n"
"    background-color: rgba(255, 255, 255, 40);\n"
"}\n"
"\n"
"QPushButton:pressed {\n"
"    background-color: rgba(255, 255, 255, 70);\n"
"}")
        icon19 = QIcon()
        icon19.addFile(u":/Icons/icons/cil-save.png", QSize(), QIcon.Mode.Normal, QIcon.State.Off)
        self.Save_Recipe_1.setIcon(icon19)

        self.Motion_Toolbar_1.addWidget(self.Save_Recipe_1)


        self.horizontalLayout_28.addLayout(self.Motion_Toolbar_1)

        self.horizontalSpacer_25 = QSpacerItem(50, 20, QSizePolicy.Policy.Fixed, QSizePolicy.Policy.Minimum)

        self.horizontalLayout_28.addItem(self.horizontalSpacer_25)

        self.horizontalLayout_26 = QHBoxLayout()
        self.horizontalLayout_26.setObjectName(u"horizontalLayout_26")
        self.label_6 = QLabel(self.Station_Page_1)
        self.label_6.setObjectName(u"label_6")
        self.label_6.setMinimumSize(QSize(250, 80))
        self.label_6.setMaximumSize(QSize(250, 80))
        self.label_6.setPixmap(QPixmap(u":/Icons/icons/Stronkin_Germany_LOGO.png"))
        self.label_6.setScaledContents(True)

        self.horizontalLayout_26.addWidget(self.label_6)


        self.horizontalLayout_28.addLayout(self.horizontalLayout_26)


        self.verticalLayout_18.addLayout(self.horizontalLayout_28)


        self.gridLayout_4.addLayout(self.verticalLayout_18, 0, 1, 1, 1)

        self.horizontalSpacer_46 = QSpacerItem(15, 20, QSizePolicy.Policy.Fixed, QSizePolicy.Policy.Minimum)

        self.gridLayout_4.addItem(self.horizontalSpacer_46, 0, 0, 1, 1)

        self.stackedWidget.addWidget(self.Station_Page_1)
        self.Station_Page_2 = QWidget()
        self.Station_Page_2.setObjectName(u"Station_Page_2")
        self.Station_Page_2.setFont(font5)
        self.gridLayout_5 = QGridLayout(self.Station_Page_2)
        self.gridLayout_5.setObjectName(u"gridLayout_5")
        self.horizontalSpacer_54 = QSpacerItem(20, 20, QSizePolicy.Policy.Fixed, QSizePolicy.Policy.Minimum)

        self.gridLayout_5.addItem(self.horizontalSpacer_54, 0, 2, 1, 1)

        self.verticalLayout_19 = QVBoxLayout()
        self.verticalLayout_19.setObjectName(u"verticalLayout_19")
        self.Settings_Title_2 = QLabel(self.Station_Page_2)
        self.Settings_Title_2.setObjectName(u"Settings_Title_2")
        self.Settings_Title_2.setMinimumSize(QSize(0, 70))
        self.Settings_Title_2.setMaximumSize(QSize(16777215, 70))
        self.Settings_Title_2.setFont(font6)
        self.Settings_Title_2.setStyleSheet(u"color: rgb(236, 230, 170);")
        self.Settings_Title_2.setAlignment(Qt.AlignmentFlag.AlignCenter)

        self.verticalLayout_19.addWidget(self.Settings_Title_2)

        self.horizontalLayout_43 = QHBoxLayout()
        self.horizontalLayout_43.setObjectName(u"horizontalLayout_43")
        self.Recipe_Content_2 = QHBoxLayout()
        self.Recipe_Content_2.setObjectName(u"Recipe_Content_2")
        self.Recipe_Content_2.setContentsMargins(0, -1, 5, -1)
        self.Recipe_List_Layout_2 = QVBoxLayout()
        self.Recipe_List_Layout_2.setObjectName(u"Recipe_List_Layout_2")
        self.Recipe_Toolbar_2 = QHBoxLayout()
        self.Recipe_Toolbar_2.setObjectName(u"Recipe_Toolbar_2")
        self.Recipe_Toolbar_2.setContentsMargins(0, -1, 0, -1)

        self.Recipe_List_Layout_2.addLayout(self.Recipe_Toolbar_2)

        self.Step_Toolbar_2 = QHBoxLayout()
        self.Step_Toolbar_2.setObjectName(u"Step_Toolbar_2")
        self.Add_Step_2 = QPushButton(self.Station_Page_2)
        self.Add_Step_2.setObjectName(u"Add_Step_2")
        self.Add_Step_2.setMinimumSize(QSize(140, 34))
        self.Add_Step_2.setCursor(QCursor(Qt.CursorShape.PointingHandCursor))
        self.Add_Step_2.setStyleSheet(u"\n"
"QPushButton {\n"
"    border: none;\n"
"    background-color: #70969F;\n"
"    border-radius: 5px;\n"
"}\n"
"\n"
"QPushButton:hover {\n"
"    background-color: rgba(255, 255, 255, 40);\n"
"}\n"
"\n"
"QPushButton:pressed {\n"
"    background-color: rgba(255, 255, 255, 70);\n"
"}")
        self.Add_Step_2.setIcon(icon7)

        self.Step_Toolbar_2.addWidget(self.Add_Step_2)

        self.horizontalSpacer_47 = QSpacerItem(40, 20, QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Minimum)

        self.Step_Toolbar_2.addItem(self.horizontalSpacer_47)

        self.Duplicate_Step_2 = QPushButton(self.Station_Page_2)
        self.Duplicate_Step_2.setObjectName(u"Duplicate_Step_2")
        self.Duplicate_Step_2.setMinimumSize(QSize(140, 34))
        self.Duplicate_Step_2.setCursor(QCursor(Qt.CursorShape.PointingHandCursor))
        self.Duplicate_Step_2.setStyleSheet(u"\n"
"QPushButton {\n"
"    border: none;\n"
"    background-color: #70969F;\n"
"    border-radius: 5px;\n"
"}\n"
"\n"
"QPushButton:hover {\n"
"    background-color: rgba(255, 255, 255, 40);\n"
"}\n"
"\n"
"QPushButton:pressed {\n"
"    background-color: rgba(255, 255, 255, 70);\n"
"}")
        self.Duplicate_Step_2.setIcon(icon8)

        self.Step_Toolbar_2.addWidget(self.Duplicate_Step_2)

        self.horizontalSpacer_48 = QSpacerItem(40, 20, QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Minimum)

        self.Step_Toolbar_2.addItem(self.horizontalSpacer_48)

        self.Delete_Step_2 = QPushButton(self.Station_Page_2)
        self.Delete_Step_2.setObjectName(u"Delete_Step_2")
        self.Delete_Step_2.setMinimumSize(QSize(140, 34))
        self.Delete_Step_2.setCursor(QCursor(Qt.CursorShape.PointingHandCursor))
        self.Delete_Step_2.setStyleSheet(u"\n"
"QPushButton {\n"
"    border: none;\n"
"    background-color: #70969F;\n"
"    border-radius: 5px;\n"
"}\n"
"\n"
"QPushButton:hover {\n"
"    background-color: rgba(255, 255, 255, 40);\n"
"}\n"
"\n"
"QPushButton:pressed {\n"
"    background-color: rgba(255, 255, 255, 70);\n"
"}")
        self.Delete_Step_2.setIcon(icon9)

        self.Step_Toolbar_2.addWidget(self.Delete_Step_2)

        self.horizontalSpacer_55 = QSpacerItem(40, 20, QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Minimum)

        self.Step_Toolbar_2.addItem(self.horizontalSpacer_55)

        self.Move_Up_2 = QPushButton(self.Station_Page_2)
        self.Move_Up_2.setObjectName(u"Move_Up_2")
        self.Move_Up_2.setMinimumSize(QSize(140, 34))
        self.Move_Up_2.setCursor(QCursor(Qt.CursorShape.PointingHandCursor))
        self.Move_Up_2.setStyleSheet(u"\n"
"QPushButton {\n"
"    border: none;\n"
"    background-color: #70969F;\n"
"    border-radius: 5px;\n"
"}\n"
"\n"
"QPushButton:hover {\n"
"    background-color: rgba(255, 255, 255, 40);\n"
"}\n"
"\n"
"QPushButton:pressed {\n"
"    background-color: rgba(255, 255, 255, 70);\n"
"}")
        self.Move_Up_2.setIcon(icon10)

        self.Step_Toolbar_2.addWidget(self.Move_Up_2)

        self.horizontalSpacer_56 = QSpacerItem(40, 20, QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Minimum)

        self.Step_Toolbar_2.addItem(self.horizontalSpacer_56)

        self.Move_Down_2 = QPushButton(self.Station_Page_2)
        self.Move_Down_2.setObjectName(u"Move_Down_2")
        self.Move_Down_2.setMinimumSize(QSize(140, 34))
        self.Move_Down_2.setCursor(QCursor(Qt.CursorShape.PointingHandCursor))
        self.Move_Down_2.setStyleSheet(u"\n"
"QPushButton {\n"
"    border: none;\n"
"    background-color: #70969F;\n"
"    border-radius: 5px;\n"
"}\n"
"\n"
"QPushButton:hover {\n"
"    background-color: rgba(255, 255, 255, 40);\n"
"}\n"
"\n"
"QPushButton:pressed {\n"
"    background-color: rgba(255, 255, 255, 70);\n"
"}")
        self.Move_Down_2.setIcon(icon11)

        self.Step_Toolbar_2.addWidget(self.Move_Down_2)

        self.horizontalSpacer_57 = QSpacerItem(40, 20, QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Minimum)

        self.Step_Toolbar_2.addItem(self.horizontalSpacer_57)

        self.Export_Recipe_2 = QPushButton(self.Station_Page_2)
        self.Export_Recipe_2.setObjectName(u"Export_Recipe_2")
        self.Export_Recipe_2.setMinimumSize(QSize(140, 34))
        self.Export_Recipe_2.setCursor(QCursor(Qt.CursorShape.PointingHandCursor))
        self.Export_Recipe_2.setStyleSheet(u"\n"
"QPushButton {\n"
"    border: none;\n"
"    background-color: #70969F;\n"
"    border-radius: 5px;\n"
"}\n"
"\n"
"QPushButton:hover {\n"
"    background-color: rgba(255, 255, 255, 40);\n"
"}\n"
"\n"
"QPushButton:pressed {\n"
"    background-color: rgba(255, 255, 255, 70);\n"
"}")
        self.Export_Recipe_2.setIcon(icon12)

        self.Step_Toolbar_2.addWidget(self.Export_Recipe_2)

        self.horizontalSpacer_58 = QSpacerItem(40, 20, QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Minimum)

        self.Step_Toolbar_2.addItem(self.horizontalSpacer_58)

        self.Import_Recipe_2 = QPushButton(self.Station_Page_2)
        self.Import_Recipe_2.setObjectName(u"Import_Recipe_2")
        self.Import_Recipe_2.setMinimumSize(QSize(140, 34))
        self.Import_Recipe_2.setCursor(QCursor(Qt.CursorShape.PointingHandCursor))
        self.Import_Recipe_2.setStyleSheet(u"\n"
"QPushButton {\n"
"    border: none;\n"
"    background-color: #70969F;\n"
"    border-radius: 5px;\n"
"}\n"
"\n"
"QPushButton:hover {\n"
"    background-color: rgba(255, 255, 255, 40);\n"
"}\n"
"\n"
"QPushButton:pressed {\n"
"    background-color: rgba(255, 255, 255, 70);\n"
"}")
        self.Import_Recipe_2.setIcon(icon13)

        self.Step_Toolbar_2.addWidget(self.Import_Recipe_2)


        self.Recipe_List_Layout_2.addLayout(self.Step_Toolbar_2)

        self.Recipe_Table_2 = QTableWidget(self.Station_Page_2)
        if (self.Recipe_Table_2.columnCount() < 8):
            self.Recipe_Table_2.setColumnCount(8)
        __qtablewidgetitem35 = QTableWidgetItem()
        self.Recipe_Table_2.setHorizontalHeaderItem(0, __qtablewidgetitem35)
        __qtablewidgetitem36 = QTableWidgetItem()
        self.Recipe_Table_2.setHorizontalHeaderItem(1, __qtablewidgetitem36)
        __qtablewidgetitem37 = QTableWidgetItem()
        self.Recipe_Table_2.setHorizontalHeaderItem(2, __qtablewidgetitem37)
        __qtablewidgetitem38 = QTableWidgetItem()
        self.Recipe_Table_2.setHorizontalHeaderItem(3, __qtablewidgetitem38)
        __qtablewidgetitem39 = QTableWidgetItem()
        self.Recipe_Table_2.setHorizontalHeaderItem(4, __qtablewidgetitem39)
        __qtablewidgetitem40 = QTableWidgetItem()
        self.Recipe_Table_2.setHorizontalHeaderItem(5, __qtablewidgetitem40)
        __qtablewidgetitem41 = QTableWidgetItem()
        self.Recipe_Table_2.setHorizontalHeaderItem(6, __qtablewidgetitem41)
        __qtablewidgetitem42 = QTableWidgetItem()
        self.Recipe_Table_2.setHorizontalHeaderItem(7, __qtablewidgetitem42)
        if (self.Recipe_Table_2.rowCount() < 3):
            self.Recipe_Table_2.setRowCount(3)
        __qtablewidgetitem43 = QTableWidgetItem()
        self.Recipe_Table_2.setVerticalHeaderItem(0, __qtablewidgetitem43)
        __qtablewidgetitem44 = QTableWidgetItem()
        self.Recipe_Table_2.setVerticalHeaderItem(1, __qtablewidgetitem44)
        __qtablewidgetitem45 = QTableWidgetItem()
        self.Recipe_Table_2.setVerticalHeaderItem(2, __qtablewidgetitem45)
        __qtablewidgetitem46 = QTableWidgetItem()
        self.Recipe_Table_2.setItem(0, 0, __qtablewidgetitem46)
        __qtablewidgetitem47 = QTableWidgetItem()
        self.Recipe_Table_2.setItem(0, 1, __qtablewidgetitem47)
        __qtablewidgetitem48 = QTableWidgetItem()
        self.Recipe_Table_2.setItem(0, 2, __qtablewidgetitem48)
        __qtablewidgetitem49 = QTableWidgetItem()
        self.Recipe_Table_2.setItem(0, 3, __qtablewidgetitem49)
        __qtablewidgetitem50 = QTableWidgetItem()
        self.Recipe_Table_2.setItem(0, 4, __qtablewidgetitem50)
        __qtablewidgetitem51 = QTableWidgetItem()
        self.Recipe_Table_2.setItem(0, 5, __qtablewidgetitem51)
        __qtablewidgetitem52 = QTableWidgetItem()
        self.Recipe_Table_2.setItem(0, 6, __qtablewidgetitem52)
        __qtablewidgetitem53 = QTableWidgetItem()
        self.Recipe_Table_2.setItem(0, 7, __qtablewidgetitem53)
        __qtablewidgetitem54 = QTableWidgetItem()
        self.Recipe_Table_2.setItem(1, 0, __qtablewidgetitem54)
        __qtablewidgetitem55 = QTableWidgetItem()
        self.Recipe_Table_2.setItem(1, 1, __qtablewidgetitem55)
        __qtablewidgetitem56 = QTableWidgetItem()
        self.Recipe_Table_2.setItem(1, 2, __qtablewidgetitem56)
        __qtablewidgetitem57 = QTableWidgetItem()
        self.Recipe_Table_2.setItem(1, 3, __qtablewidgetitem57)
        __qtablewidgetitem58 = QTableWidgetItem()
        self.Recipe_Table_2.setItem(1, 4, __qtablewidgetitem58)
        __qtablewidgetitem59 = QTableWidgetItem()
        self.Recipe_Table_2.setItem(1, 5, __qtablewidgetitem59)
        __qtablewidgetitem60 = QTableWidgetItem()
        self.Recipe_Table_2.setItem(1, 6, __qtablewidgetitem60)
        __qtablewidgetitem61 = QTableWidgetItem()
        self.Recipe_Table_2.setItem(1, 7, __qtablewidgetitem61)
        __qtablewidgetitem62 = QTableWidgetItem()
        self.Recipe_Table_2.setItem(2, 0, __qtablewidgetitem62)
        __qtablewidgetitem63 = QTableWidgetItem()
        self.Recipe_Table_2.setItem(2, 1, __qtablewidgetitem63)
        __qtablewidgetitem64 = QTableWidgetItem()
        self.Recipe_Table_2.setItem(2, 2, __qtablewidgetitem64)
        __qtablewidgetitem65 = QTableWidgetItem()
        self.Recipe_Table_2.setItem(2, 3, __qtablewidgetitem65)
        __qtablewidgetitem66 = QTableWidgetItem()
        self.Recipe_Table_2.setItem(2, 4, __qtablewidgetitem66)
        __qtablewidgetitem67 = QTableWidgetItem()
        self.Recipe_Table_2.setItem(2, 5, __qtablewidgetitem67)
        __qtablewidgetitem68 = QTableWidgetItem()
        self.Recipe_Table_2.setItem(2, 6, __qtablewidgetitem68)
        __qtablewidgetitem69 = QTableWidgetItem()
        self.Recipe_Table_2.setItem(2, 7, __qtablewidgetitem69)
        self.Recipe_Table_2.setObjectName(u"Recipe_Table_2")
        self.Recipe_Table_2.setMinimumSize(QSize(1300, 220))
        self.Recipe_Table_2.setMaximumSize(QSize(1300, 16777215))
        self.Recipe_Table_2.setEditTriggers(QAbstractItemView.EditTrigger.NoEditTriggers)
        self.Recipe_Table_2.setAlternatingRowColors(True)
        self.Recipe_Table_2.setSelectionMode(QAbstractItemView.SelectionMode.SingleSelection)
        self.Recipe_Table_2.setSelectionBehavior(QAbstractItemView.SelectionBehavior.SelectRows)
        self.Recipe_Table_2.setShowGrid(False)
        self.Recipe_Table_2.setRowCount(3)
        self.Recipe_Table_2.horizontalHeader().setDefaultSectionSize(150)
        self.Recipe_Table_2.horizontalHeader().setStretchLastSection(True)
        self.Recipe_Table_2.verticalHeader().setVisible(False)
        self.Recipe_Table_2.verticalHeader().setDefaultSectionSize(40)

        self.Recipe_List_Layout_2.addWidget(self.Recipe_Table_2)


        self.Recipe_Content_2.addLayout(self.Recipe_List_Layout_2)

        self.horizontalSpacer_59 = QSpacerItem(40, 20, QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Minimum)

        self.Recipe_Content_2.addItem(self.horizontalSpacer_59)

        self.Recipe_Content_2.setStretch(0, 1)

        self.horizontalLayout_43.addLayout(self.Recipe_Content_2)

        self.verticalLayout_20 = QVBoxLayout()
        self.verticalLayout_20.setObjectName(u"verticalLayout_20")
        self.Calibration_Open_2 = QPushButton(self.Station_Page_2)
        self.Calibration_Open_2.setObjectName(u"Calibration_Open_2")
        self.Calibration_Open_2.setMinimumSize(QSize(150, 50))
        self.Calibration_Open_2.setMaximumSize(QSize(150, 50))
        self.Calibration_Open_2.setCursor(QCursor(Qt.CursorShape.PointingHandCursor))
        self.Calibration_Open_2.setStyleSheet(u"\n"
"\n"
"\n"
"QPushButton {\n"
"    border: none;\n"
"background-color: rgb(92, 167, 186);\n"
"    border-radius: 5px;\n"
"}\n"
"\n"
"QPushButton:hover {\n"
"    background-color: rgba(255, 255, 255, 40);\n"
"}\n"
"\n"
"QPushButton:pressed {\n"
"    background-color: rgba(255, 255, 255, 70);\n"
"}")
        self.Calibration_Open_2.setIcon(icon14)

        self.verticalLayout_20.addWidget(self.Calibration_Open_2, 0, Qt.AlignmentFlag.AlignHCenter)

        self.verticalLayout_21 = QVBoxLayout()
        self.verticalLayout_21.setObjectName(u"verticalLayout_21")
        self.horizontalLayout_44 = QHBoxLayout()
        self.horizontalLayout_44.setObjectName(u"horizontalLayout_44")
        self.Run_Time_Label_2 = QLabel(self.Station_Page_2)
        self.Run_Time_Label_2.setObjectName(u"Run_Time_Label_2")
        self.Run_Time_Label_2.setMaximumSize(QSize(55555, 16777215))
        self.Run_Time_Label_2.setStyleSheet(u"color: rgb(176, 223, 131);\n"
"font: 12pt \"Segoe UI\";")
        self.Run_Time_Label_2.setAlignment(Qt.AlignmentFlag.AlignBottom|Qt.AlignmentFlag.AlignLeading|Qt.AlignmentFlag.AlignLeft)

        self.horizontalLayout_44.addWidget(self.Run_Time_Label_2)

        self.Current_F_2 = QLabel(self.Station_Page_2)
        self.Current_F_2.setObjectName(u"Current_F_2")
        self.Current_F_2.setStyleSheet(u"font: 12pt \"Segoe UI\";")
        self.Current_F_2.setAlignment(Qt.AlignmentFlag.AlignBottom|Qt.AlignmentFlag.AlignRight|Qt.AlignmentFlag.AlignTrailing)

        self.horizontalLayout_44.addWidget(self.Current_F_2)


        self.verticalLayout_21.addLayout(self.horizontalLayout_44)

        self.label_13 = QLabel(self.Station_Page_2)
        self.label_13.setObjectName(u"label_13")
        self.label_13.setStyleSheet(u"font: 20pt \"Segoe UI\";\n"
"color: rgb(255, 253, 153);")
        self.label_13.setAlignment(Qt.AlignmentFlag.AlignCenter)

        self.verticalLayout_21.addWidget(self.label_13)

        self.horizontalLayout_29 = QHBoxLayout()
        self.horizontalLayout_29.setObjectName(u"horizontalLayout_29")
        self.Step_Action_Label_2 = QLabel(self.Station_Page_2)
        self.Step_Action_Label_2.setObjectName(u"Step_Action_Label_2")
        self.Step_Action_Label_2.setMinimumSize(QSize(0, 50))
        self.Step_Action_Label_2.setMaximumSize(QSize(16777215, 50))
        self.Step_Action_Label_2.setStyleSheet(u"color: rgb(196, 226, 216);\n"
"font: 15pt \"Segoe UI\";")

        self.horizontalLayout_29.addWidget(self.Step_Action_Label_2)

        self.horizontalSpacer_60 = QSpacerItem(40, 20, QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Minimum)

        self.horizontalLayout_29.addItem(self.horizontalSpacer_60)

        self.Step_Action_2 = QComboBox(self.Station_Page_2)
        self.Step_Action_2.addItem("")
        self.Step_Action_2.addItem("")
        self.Step_Action_2.addItem("")
        self.Step_Action_2.addItem("")
        self.Step_Action_2.addItem("")
        self.Step_Action_2.setObjectName(u"Step_Action_2")
        self.Step_Action_2.setMinimumSize(QSize(200, 50))
        self.Step_Action_2.setMaximumSize(QSize(200, 50))
        self.Step_Action_2.setStyleSheet(u"color: rgb(196, 226, 216);\n"
"font: 15pt \"Segoe UI\";")

        self.horizontalLayout_29.addWidget(self.Step_Action_2)


        self.verticalLayout_21.addLayout(self.horizontalLayout_29)

        self.horizontalLayout_45 = QHBoxLayout()
        self.horizontalLayout_45.setObjectName(u"horizontalLayout_45")
        self.Step_Target_Label_2 = QLabel(self.Station_Page_2)
        self.Step_Target_Label_2.setObjectName(u"Step_Target_Label_2")
        self.Step_Target_Label_2.setMinimumSize(QSize(0, 50))
        self.Step_Target_Label_2.setMaximumSize(QSize(16777215, 50))
        self.Step_Target_Label_2.setStyleSheet(u"color: rgb(196, 226, 216);\n"
"font: 15pt \"Segoe UI\";")

        self.horizontalLayout_45.addWidget(self.Step_Target_Label_2)

        self.horizontalSpacer_61 = QSpacerItem(40, 20, QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Minimum)

        self.horizontalLayout_45.addItem(self.horizontalSpacer_61)

        self.Step_Target_2 = QDoubleSpinBox(self.Station_Page_2)
        self.Step_Target_2.setObjectName(u"Step_Target_2")
        self.Step_Target_2.setMinimumSize(QSize(200, 50))
        self.Step_Target_2.setMaximumSize(QSize(200, 50))
        self.Step_Target_2.setStyleSheet(u"color: rgb(196, 226, 216);\n"
"font: 15pt \"Segoe UI\";")
        self.Step_Target_2.setKeyboardTracking(False)
        self.Step_Target_2.setDecimals(0)
        self.Step_Target_2.setMinimum(-3200.000000000000000)
        self.Step_Target_2.setMaximum(0.000000000000000)
        self.Step_Target_2.setValue(0.000000000000000)

        self.horizontalLayout_45.addWidget(self.Step_Target_2)


        self.verticalLayout_21.addLayout(self.horizontalLayout_45)

        self.horizontalLayout_46 = QHBoxLayout()
        self.horizontalLayout_46.setObjectName(u"horizontalLayout_46")
        self.Step_Speed_Label_2 = QLabel(self.Station_Page_2)
        self.Step_Speed_Label_2.setObjectName(u"Step_Speed_Label_2")
        self.Step_Speed_Label_2.setMinimumSize(QSize(0, 50))
        self.Step_Speed_Label_2.setMaximumSize(QSize(16777215, 50))
        self.Step_Speed_Label_2.setStyleSheet(u"color: rgb(196, 226, 216);\n"
"font: 15pt \"Segoe UI\";")

        self.horizontalLayout_46.addWidget(self.Step_Speed_Label_2)

        self.horizontalSpacer_62 = QSpacerItem(40, 20, QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Minimum)

        self.horizontalLayout_46.addItem(self.horizontalSpacer_62)

        self.Step_Speed_2 = QDoubleSpinBox(self.Station_Page_2)
        self.Step_Speed_2.setObjectName(u"Step_Speed_2")
        self.Step_Speed_2.setMinimumSize(QSize(200, 50))
        self.Step_Speed_2.setMaximumSize(QSize(200, 50))
        self.Step_Speed_2.setStyleSheet(u"color: rgb(196, 226, 216);\n"
"font: 15pt \"Segoe UI\";")
        self.Step_Speed_2.setKeyboardTracking(False)
        self.Step_Speed_2.setDecimals(0)
        self.Step_Speed_2.setMinimum(0.000000000000000)
        self.Step_Speed_2.setMaximum(1000000.000000000000000)
        self.Step_Speed_2.setValue(0.000000000000000)

        self.horizontalLayout_46.addWidget(self.Step_Speed_2)


        self.verticalLayout_21.addLayout(self.horizontalLayout_46)

        self.horizontalLayout_47 = QHBoxLayout()
        self.horizontalLayout_47.setObjectName(u"horizontalLayout_47")
        self.Step_Completion_Label_2 = QLabel(self.Station_Page_2)
        self.Step_Completion_Label_2.setObjectName(u"Step_Completion_Label_2")
        self.Step_Completion_Label_2.setMinimumSize(QSize(0, 50))
        self.Step_Completion_Label_2.setMaximumSize(QSize(16777215, 50))
        self.Step_Completion_Label_2.setStyleSheet(u"color: rgb(196, 226, 216);\n"
"font: 15pt \"Segoe UI\";")

        self.horizontalLayout_47.addWidget(self.Step_Completion_Label_2)

        self.horizontalSpacer_63 = QSpacerItem(40, 20, QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Minimum)

        self.horizontalLayout_47.addItem(self.horizontalSpacer_63)

        self.Step_Completion_2 = QComboBox(self.Station_Page_2)
        self.Step_Completion_2.addItem("")
        self.Step_Completion_2.addItem("")
        self.Step_Completion_2.setObjectName(u"Step_Completion_2")
        self.Step_Completion_2.setMinimumSize(QSize(200, 50))
        self.Step_Completion_2.setMaximumSize(QSize(200, 50))
        self.Step_Completion_2.setStyleSheet(u"color: rgb(196, 226, 216);\n"
"font: 15pt \"Segoe UI\";")

        self.horizontalLayout_47.addWidget(self.Step_Completion_2)


        self.verticalLayout_21.addLayout(self.horizontalLayout_47)

        self.horizontalLayout_48 = QHBoxLayout()
        self.horizontalLayout_48.setObjectName(u"horizontalLayout_48")
        self.Step_Field_Label_4_2 = QLabel(self.Station_Page_2)
        self.Step_Field_Label_4_2.setObjectName(u"Step_Field_Label_4_2")
        self.Step_Field_Label_4_2.setMinimumSize(QSize(0, 50))
        self.Step_Field_Label_4_2.setMaximumSize(QSize(16777215, 50))
        self.Step_Field_Label_4_2.setStyleSheet(u"color: rgb(196, 226, 216);\n"
"font: 15pt \"Segoe UI\";")

        self.horizontalLayout_48.addWidget(self.Step_Field_Label_4_2)

        self.horizontalSpacer_64 = QSpacerItem(40, 20, QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Minimum)

        self.horizontalLayout_48.addItem(self.horizontalSpacer_64)

        self.Step_Dwell_2 = QDoubleSpinBox(self.Station_Page_2)
        self.Step_Dwell_2.setObjectName(u"Step_Dwell_2")
        self.Step_Dwell_2.setMinimumSize(QSize(200, 50))
        self.Step_Dwell_2.setMaximumSize(QSize(200, 50))
        self.Step_Dwell_2.setStyleSheet(u"color: rgb(196, 226, 216);\n"
"font: 15pt \"Segoe UI\";")
        self.Step_Dwell_2.setKeyboardTracking(False)
        self.Step_Dwell_2.setDecimals(3)
        self.Step_Dwell_2.setMinimum(0.000000000000000)
        self.Step_Dwell_2.setMaximum(3600.000000000000000)
        self.Step_Dwell_2.setValue(0.000000000000000)

        self.horizontalLayout_48.addWidget(self.Step_Dwell_2)


        self.verticalLayout_21.addLayout(self.horizontalLayout_48)

        self.horizontalLayout_49 = QHBoxLayout()
        self.horizontalLayout_49.setObjectName(u"horizontalLayout_49")
        self.Step_Field_Label_5_2 = QLabel(self.Station_Page_2)
        self.Step_Field_Label_5_2.setObjectName(u"Step_Field_Label_5_2")
        self.Step_Field_Label_5_2.setMinimumSize(QSize(0, 50))
        self.Step_Field_Label_5_2.setMaximumSize(QSize(16777215, 50))
        self.Step_Field_Label_5_2.setStyleSheet(u"color: rgb(196, 226, 216);\n"
"font: 15pt \"Segoe UI\";")

        self.horizontalLayout_49.addWidget(self.Step_Field_Label_5_2)

        self.horizontalSpacer_65 = QSpacerItem(40, 20, QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Minimum)

        self.horizontalLayout_49.addItem(self.horizontalSpacer_65)

        self.Step_Sample_2 = QCheckBox(self.Station_Page_2)
        self.Step_Sample_2.setObjectName(u"Step_Sample_2")
        self.Step_Sample_2.setMinimumSize(QSize(200, 50))
        self.Step_Sample_2.setMaximumSize(QSize(200, 50))
        self.Step_Sample_2.setStyleSheet(u"color: rgb(196, 226, 216);\n"
"font: 15pt \"Segoe UI\";")

        self.horizontalLayout_49.addWidget(self.Step_Sample_2)


        self.verticalLayout_21.addLayout(self.horizontalLayout_49)

        self.horizontalLayout_50 = QHBoxLayout()
        self.horizontalLayout_50.setObjectName(u"horizontalLayout_50")
        self.Step_Field_Label_6_2 = QLabel(self.Station_Page_2)
        self.Step_Field_Label_6_2.setObjectName(u"Step_Field_Label_6_2")
        self.Step_Field_Label_6_2.setMinimumSize(QSize(0, 50))
        self.Step_Field_Label_6_2.setMaximumSize(QSize(16777215, 50))
        self.Step_Field_Label_6_2.setStyleSheet(u"color: rgb(196, 226, 216);\n"
"font: 15pt \"Segoe UI\";")

        self.horizontalLayout_50.addWidget(self.Step_Field_Label_6_2)

        self.horizontalSpacer_66 = QSpacerItem(40, 20, QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Minimum)

        self.horizontalLayout_50.addItem(self.horizontalSpacer_66)

        self.Step_Note_2 = QLineEdit(self.Station_Page_2)
        self.Step_Note_2.setObjectName(u"Step_Note_2")
        self.Step_Note_2.setMinimumSize(QSize(200, 50))
        self.Step_Note_2.setMaximumSize(QSize(200, 50))
        self.Step_Note_2.setStyleSheet(u"color: rgb(196, 226, 216);\n"
"font: 15pt \"Segoe UI\";")
        self.Step_Note_2.setMaxLength(200)

        self.horizontalLayout_50.addWidget(self.Step_Note_2)


        self.verticalLayout_21.addLayout(self.horizontalLayout_50)

        self.horizontalLayout_51 = QHBoxLayout()
        self.horizontalLayout_51.setObjectName(u"horizontalLayout_51")
        self.Step_Force_Target_Label_2 = QLabel(self.Station_Page_2)
        self.Step_Force_Target_Label_2.setObjectName(u"Step_Force_Target_Label_2")
        self.Step_Force_Target_Label_2.setMinimumSize(QSize(0, 50))
        self.Step_Force_Target_Label_2.setMaximumSize(QSize(16777215, 50))
        self.Step_Force_Target_Label_2.setStyleSheet(u"color: rgb(196, 226, 216);\n"
"font: 15pt \"Segoe UI\";")

        self.horizontalLayout_51.addWidget(self.Step_Force_Target_Label_2)

        self.horizontalSpacer_67 = QSpacerItem(40, 20, QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Minimum)

        self.horizontalLayout_51.addItem(self.horizontalSpacer_67)

        self.Step_Force_Target_2 = QDoubleSpinBox(self.Station_Page_2)
        self.Step_Force_Target_2.setObjectName(u"Step_Force_Target_2")
        self.Step_Force_Target_2.setMinimumSize(QSize(200, 50))
        self.Step_Force_Target_2.setMaximumSize(QSize(200, 50))
        self.Step_Force_Target_2.setStyleSheet(u"color: rgb(196, 226, 216);\n"
"font: 15pt \"Segoe UI\";")
        self.Step_Force_Target_2.setKeyboardTracking(False)
        self.Step_Force_Target_2.setDecimals(0)
        self.Step_Force_Target_2.setMinimum(-1000000.000000000000000)
        self.Step_Force_Target_2.setMaximum(1000000.000000000000000)
        self.Step_Force_Target_2.setValue(0.000000000000000)

        self.horizontalLayout_51.addWidget(self.Step_Force_Target_2)


        self.verticalLayout_21.addLayout(self.horizontalLayout_51)

        self.horizontalLayout_52 = QHBoxLayout()
        self.horizontalLayout_52.setObjectName(u"horizontalLayout_52")
        self.Step_Force_Speed_Label_2 = QLabel(self.Station_Page_2)
        self.Step_Force_Speed_Label_2.setObjectName(u"Step_Force_Speed_Label_2")
        self.Step_Force_Speed_Label_2.setMinimumSize(QSize(0, 50))
        self.Step_Force_Speed_Label_2.setMaximumSize(QSize(16777215, 50))
        self.Step_Force_Speed_Label_2.setStyleSheet(u"color: rgb(196, 226, 216);\n"
"font: 15pt \"Segoe UI\";")

        self.horizontalLayout_52.addWidget(self.Step_Force_Speed_Label_2)

        self.horizontalSpacer_68 = QSpacerItem(40, 20, QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Minimum)

        self.horizontalLayout_52.addItem(self.horizontalSpacer_68)

        self.Step_Force_Speed_2 = QDoubleSpinBox(self.Station_Page_2)
        self.Step_Force_Speed_2.setObjectName(u"Step_Force_Speed_2")
        self.Step_Force_Speed_2.setMinimumSize(QSize(200, 50))
        self.Step_Force_Speed_2.setMaximumSize(QSize(200, 50))
        self.Step_Force_Speed_2.setStyleSheet(u"color: rgb(196, 226, 216);\n"
"font: 15pt \"Segoe UI\";")
        self.Step_Force_Speed_2.setKeyboardTracking(False)
        self.Step_Force_Speed_2.setDecimals(0)
        self.Step_Force_Speed_2.setMinimum(0.000000000000000)
        self.Step_Force_Speed_2.setMaximum(1000000.000000000000000)
        self.Step_Force_Speed_2.setValue(15.000000000000000)

        self.horizontalLayout_52.addWidget(self.Step_Force_Speed_2)


        self.verticalLayout_21.addLayout(self.horizontalLayout_52)


        self.verticalLayout_20.addLayout(self.verticalLayout_21)

        self.verticalLayout_22 = QVBoxLayout()
        self.verticalLayout_22.setObjectName(u"verticalLayout_22")
        self.label_14 = QLabel(self.Station_Page_2)
        self.label_14.setObjectName(u"label_14")
        self.label_14.setStyleSheet(u"font: 20pt \"Segoe UI\";\n"
"color: rgb(255, 253, 153);")
        self.label_14.setAlignment(Qt.AlignmentFlag.AlignCenter)

        self.verticalLayout_22.addWidget(self.label_14)

        self.horizontalLayout_53 = QHBoxLayout()
        self.horizontalLayout_53.setObjectName(u"horizontalLayout_53")
        self.Torque_Min_Label_2 = QLabel(self.Station_Page_2)
        self.Torque_Min_Label_2.setObjectName(u"Torque_Min_Label_2")
        self.Torque_Min_Label_2.setMinimumSize(QSize(0, 50))
        self.Torque_Min_Label_2.setMaximumSize(QSize(16777215, 50))
        self.Torque_Min_Label_2.setStyleSheet(u"font: 16pt \"Segoe UI\";")

        self.horizontalLayout_53.addWidget(self.Torque_Min_Label_2)

        self.horizontalSpacer_69 = QSpacerItem(40, 20, QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Minimum)

        self.horizontalLayout_53.addItem(self.horizontalSpacer_69)

        self.Torque_Min_2 = QDoubleSpinBox(self.Station_Page_2)
        self.Torque_Min_2.setObjectName(u"Torque_Min_2")
        self.Torque_Min_2.setMinimumSize(QSize(0, 40))
        self.Torque_Min_2.setMaximumSize(QSize(16777215, 40))
        self.Torque_Min_2.setStyleSheet(u"font: 16pt \"Segoe UI\";")
        self.Torque_Min_2.setKeyboardTracking(False)
        self.Torque_Min_2.setDecimals(1)
        self.Torque_Min_2.setMinimum(0.000000000000000)
        self.Torque_Min_2.setMaximum(1000000.000000000000000)
        self.Torque_Min_2.setSingleStep(0.100000000000000)
        self.Torque_Min_2.setValue(24.000000000000000)

        self.horizontalLayout_53.addWidget(self.Torque_Min_2)


        self.verticalLayout_22.addLayout(self.horizontalLayout_53)

        self.horizontalLayout_54 = QHBoxLayout()
        self.horizontalLayout_54.setObjectName(u"horizontalLayout_54")
        self.Torque_Max_Label_2 = QLabel(self.Station_Page_2)
        self.Torque_Max_Label_2.setObjectName(u"Torque_Max_Label_2")
        self.Torque_Max_Label_2.setStyleSheet(u"font: 16pt \"Segoe UI\";")

        self.horizontalLayout_54.addWidget(self.Torque_Max_Label_2)

        self.horizontalSpacer_70 = QSpacerItem(40, 20, QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Minimum)

        self.horizontalLayout_54.addItem(self.horizontalSpacer_70)

        self.Torque_Max_2 = QDoubleSpinBox(self.Station_Page_2)
        self.Torque_Max_2.setObjectName(u"Torque_Max_2")
        self.Torque_Max_2.setMinimumSize(QSize(0, 40))
        self.Torque_Max_2.setMaximumSize(QSize(16777215, 40))
        self.Torque_Max_2.setStyleSheet(u"font: 16pt \"Segoe UI\";")
        self.Torque_Max_2.setKeyboardTracking(False)
        self.Torque_Max_2.setDecimals(1)
        self.Torque_Max_2.setMinimum(0.000000000000000)
        self.Torque_Max_2.setMaximum(1000000.000000000000000)
        self.Torque_Max_2.setSingleStep(0.100000000000000)
        self.Torque_Max_2.setValue(28.000000000000000)

        self.horizontalLayout_54.addWidget(self.Torque_Max_2)


        self.verticalLayout_22.addLayout(self.horizontalLayout_54)

        self.horizontalLayout_55 = QHBoxLayout()
        self.horizontalLayout_55.setObjectName(u"horizontalLayout_55")
        self.Torque_Min_Label_5 = QLabel(self.Station_Page_2)
        self.Torque_Min_Label_5.setObjectName(u"Torque_Min_Label_5")
        self.Torque_Min_Label_5.setMinimumSize(QSize(0, 50))
        self.Torque_Min_Label_5.setMaximumSize(QSize(16777215, 50))
        self.Torque_Min_Label_5.setStyleSheet(u"font: 16pt \"Segoe UI\";")

        self.horizontalLayout_55.addWidget(self.Torque_Min_Label_5)

        self.horizontalSpacer_71 = QSpacerItem(40, 20, QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Minimum)

        self.horizontalLayout_55.addItem(self.horizontalSpacer_71)

        self.Tickpoint_Torque_Min_2 = QDoubleSpinBox(self.Station_Page_2)
        self.Tickpoint_Torque_Min_2.setObjectName(u"Tickpoint_Torque_Min_2")
        self.Tickpoint_Torque_Min_2.setMinimumSize(QSize(0, 40))
        self.Tickpoint_Torque_Min_2.setMaximumSize(QSize(16777215, 40))
        self.Tickpoint_Torque_Min_2.setStyleSheet(u"font: 16pt \"Segoe UI\";")
        self.Tickpoint_Torque_Min_2.setKeyboardTracking(False)
        self.Tickpoint_Torque_Min_2.setDecimals(1)
        self.Tickpoint_Torque_Min_2.setMinimum(0.000000000000000)
        self.Tickpoint_Torque_Min_2.setMaximum(1000000.000000000000000)
        self.Tickpoint_Torque_Min_2.setSingleStep(0.100000000000000)
        self.Tickpoint_Torque_Min_2.setValue(24.000000000000000)

        self.horizontalLayout_55.addWidget(self.Tickpoint_Torque_Min_2)


        self.verticalLayout_22.addLayout(self.horizontalLayout_55)

        self.verticalSpacer_34 = QSpacerItem(20, 20, QSizePolicy.Policy.Minimum, QSizePolicy.Policy.Fixed)

        self.verticalLayout_22.addItem(self.verticalSpacer_34)


        self.verticalLayout_20.addLayout(self.verticalLayout_22)


        self.horizontalLayout_43.addLayout(self.verticalLayout_20)


        self.verticalLayout_19.addLayout(self.horizontalLayout_43)

        self.horizontalLayout_56 = QHBoxLayout()
        self.horizontalLayout_56.setObjectName(u"horizontalLayout_56")
        self.Motion_Toolbar_2 = QHBoxLayout()
        self.Motion_Toolbar_2.setObjectName(u"Motion_Toolbar_2")
        self.horizontalSpacer_72 = QSpacerItem(40, 20, QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Minimum)

        self.Motion_Toolbar_2.addItem(self.horizontalSpacer_72)

        self.Run_Step_2 = QPushButton(self.Station_Page_2)
        self.Run_Step_2.setObjectName(u"Run_Step_2")
        self.Run_Step_2.setEnabled(True)
        self.Run_Step_2.setMinimumSize(QSize(150, 30))
        self.Run_Step_2.setMaximumSize(QSize(150, 50))
        self.Run_Step_2.setCursor(QCursor(Qt.CursorShape.PointingHandCursor))
        self.Run_Step_2.setStyleSheet(u"QPushButton {\n"
"    border: none;\n"
"    background-color: #269D81;\n"
"    border-radius: 5px;\n"
"}\n"
"\n"
"QPushButton:hover {\n"
"    background-color: rgba(255, 255, 255, 40);\n"
"}\n"
"\n"
"QPushButton:pressed {\n"
"    background-color: rgba(255, 255, 255, 70);\n"
"}")
        self.Run_Step_2.setIcon(icon15)
        self.Run_Step_2.setAutoRepeat(False)

        self.Motion_Toolbar_2.addWidget(self.Run_Step_2)

        self.horizontalSpacer_73 = QSpacerItem(40, 20, QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Minimum)

        self.Motion_Toolbar_2.addItem(self.horizontalSpacer_73)

        self.Run_Flow_2 = QPushButton(self.Station_Page_2)
        self.Run_Flow_2.setObjectName(u"Run_Flow_2")
        self.Run_Flow_2.setEnabled(True)
        self.Run_Flow_2.setMinimumSize(QSize(150, 30))
        self.Run_Flow_2.setMaximumSize(QSize(150, 50))
        self.Run_Flow_2.setCursor(QCursor(Qt.CursorShape.PointingHandCursor))
        self.Run_Flow_2.setStyleSheet(u"\n"
"QPushButton {\n"
"    border: none;\n"
"    background-color: rgb(1, 77, 103);\n"
"    border-radius: 5px;\n"
"}\n"
"\n"
"QPushButton:hover {\n"
"    background-color: rgba(255, 255, 255, 40);\n"
"}\n"
"\n"
"QPushButton:pressed {\n"
"    background-color: rgba(255, 255, 255, 70);\n"
"}")
        self.Run_Flow_2.setIcon(icon16)
        self.Run_Flow_2.setAutoRepeat(False)

        self.Motion_Toolbar_2.addWidget(self.Run_Flow_2)

        self.horizontalSpacer_74 = QSpacerItem(40, 20, QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Minimum)

        self.Motion_Toolbar_2.addItem(self.horizontalSpacer_74)

        self.Stop_Motion_2 = QPushButton(self.Station_Page_2)
        self.Stop_Motion_2.setObjectName(u"Stop_Motion_2")
        self.Stop_Motion_2.setEnabled(True)
        self.Stop_Motion_2.setMinimumSize(QSize(150, 30))
        self.Stop_Motion_2.setMaximumSize(QSize(150, 50))
        self.Stop_Motion_2.setCursor(QCursor(Qt.CursorShape.PointingHandCursor))
        self.Stop_Motion_2.setStyleSheet(u"\n"
"\n"
"QPushButton {\n"
"    border: none;\n"
"    background-color: rgb(247, 68, 97);\n"
"    border-radius: 5px;\n"
"}\n"
"\n"
"QPushButton:hover {\n"
"    background-color: rgba(255, 255, 255, 40);\n"
"}\n"
"\n"
"QPushButton:pressed {\n"
"    background-color: rgba(255, 255, 255, 70);\n"
"}")
        self.Stop_Motion_2.setIcon(icon17)
        self.Stop_Motion_2.setAutoRepeat(False)

        self.Motion_Toolbar_2.addWidget(self.Stop_Motion_2)

        self.horizontalSpacer_75 = QSpacerItem(40, 20, QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Minimum)

        self.Motion_Toolbar_2.addItem(self.horizontalSpacer_75)

        self.Station_Reset_2 = QPushButton(self.Station_Page_2)
        self.Station_Reset_2.setObjectName(u"Station_Reset_2")
        self.Station_Reset_2.setMinimumSize(QSize(150, 30))
        self.Station_Reset_2.setMaximumSize(QSize(150, 50))
        self.Station_Reset_2.setCursor(QCursor(Qt.CursorShape.PointingHandCursor))
        self.Station_Reset_2.setStyleSheet(u"\n"
"\n"
"\n"
"QPushButton {\n"
"    border: none;\n"
"background-color: rgb(107, 90, 82);\n"
"    border-radius: 5px;\n"
"}\n"
"\n"
"QPushButton:hover {\n"
"    background-color: rgba(255, 255, 255, 40);\n"
"}\n"
"\n"
"QPushButton:pressed {\n"
"    background-color: rgba(255, 255, 255, 70);\n"
"}")
        self.Station_Reset_2.setIcon(icon18)
        self.Station_Reset_2.setAutoRepeat(False)

        self.Motion_Toolbar_2.addWidget(self.Station_Reset_2)

        self.horizontalSpacer_76 = QSpacerItem(300, 20, QSizePolicy.Policy.Fixed, QSizePolicy.Policy.Minimum)

        self.Motion_Toolbar_2.addItem(self.horizontalSpacer_76)

        self.Save_Recipe_2 = QPushButton(self.Station_Page_2)
        self.Save_Recipe_2.setObjectName(u"Save_Recipe_2")
        self.Save_Recipe_2.setMinimumSize(QSize(150, 30))
        self.Save_Recipe_2.setMaximumSize(QSize(150, 50))
        self.Save_Recipe_2.setCursor(QCursor(Qt.CursorShape.PointingHandCursor))
        self.Save_Recipe_2.setStyleSheet(u"\n"
"\n"
"QPushButton {\n"
"    border: none;\n"
"background-color: #068043;\n"
"    border-radius: 5px;\n"
"}\n"
"\n"
"QPushButton:hover {\n"
"    background-color: rgba(255, 255, 255, 40);\n"
"}\n"
"\n"
"QPushButton:pressed {\n"
"    background-color: rgba(255, 255, 255, 70);\n"
"}")
        self.Save_Recipe_2.setIcon(icon19)

        self.Motion_Toolbar_2.addWidget(self.Save_Recipe_2)


        self.horizontalLayout_56.addLayout(self.Motion_Toolbar_2)

        self.horizontalSpacer_77 = QSpacerItem(50, 20, QSizePolicy.Policy.Fixed, QSizePolicy.Policy.Minimum)

        self.horizontalLayout_56.addItem(self.horizontalSpacer_77)

        self.horizontalLayout_57 = QHBoxLayout()
        self.horizontalLayout_57.setObjectName(u"horizontalLayout_57")
        self.label_15 = QLabel(self.Station_Page_2)
        self.label_15.setObjectName(u"label_15")
        self.label_15.setMinimumSize(QSize(250, 80))
        self.label_15.setMaximumSize(QSize(250, 80))
        self.label_15.setPixmap(QPixmap(u":/Icons/icons/Stronkin_Germany_LOGO.png"))
        self.label_15.setScaledContents(True)

        self.horizontalLayout_57.addWidget(self.label_15)


        self.horizontalLayout_56.addLayout(self.horizontalLayout_57)


        self.verticalLayout_19.addLayout(self.horizontalLayout_56)


        self.gridLayout_5.addLayout(self.verticalLayout_19, 0, 1, 1, 1)

        self.horizontalSpacer_106 = QSpacerItem(15, 20, QSizePolicy.Policy.Fixed, QSizePolicy.Policy.Minimum)

        self.gridLayout_5.addItem(self.horizontalSpacer_106, 0, 0, 1, 1)

        self.stackedWidget.addWidget(self.Station_Page_2)
        self.Station_Page_3 = QWidget()
        self.Station_Page_3.setObjectName(u"Station_Page_3")
        self.Station_Page_3.setFont(font5)
        self.gridLayout_6 = QGridLayout(self.Station_Page_3)
        self.gridLayout_6.setObjectName(u"gridLayout_6")
        self.horizontalSpacer_79 = QSpacerItem(20, 20, QSizePolicy.Policy.Fixed, QSizePolicy.Policy.Minimum)

        self.gridLayout_6.addItem(self.horizontalSpacer_79, 0, 2, 1, 1)

        self.verticalLayout_23 = QVBoxLayout()
        self.verticalLayout_23.setObjectName(u"verticalLayout_23")
        self.Settings_Title_3 = QLabel(self.Station_Page_3)
        self.Settings_Title_3.setObjectName(u"Settings_Title_3")
        self.Settings_Title_3.setMinimumSize(QSize(0, 70))
        self.Settings_Title_3.setMaximumSize(QSize(16777215, 70))
        self.Settings_Title_3.setFont(font6)
        self.Settings_Title_3.setStyleSheet(u"color: rgb(236, 230, 170);")
        self.Settings_Title_3.setAlignment(Qt.AlignmentFlag.AlignCenter)

        self.verticalLayout_23.addWidget(self.Settings_Title_3)

        self.horizontalLayout_58 = QHBoxLayout()
        self.horizontalLayout_58.setObjectName(u"horizontalLayout_58")
        self.Recipe_Content_3 = QHBoxLayout()
        self.Recipe_Content_3.setObjectName(u"Recipe_Content_3")
        self.Recipe_Content_3.setContentsMargins(0, -1, 5, -1)
        self.Recipe_List_Layout_3 = QVBoxLayout()
        self.Recipe_List_Layout_3.setObjectName(u"Recipe_List_Layout_3")
        self.Recipe_Toolbar_3 = QHBoxLayout()
        self.Recipe_Toolbar_3.setObjectName(u"Recipe_Toolbar_3")
        self.Recipe_Toolbar_3.setContentsMargins(0, -1, 0, -1)

        self.Recipe_List_Layout_3.addLayout(self.Recipe_Toolbar_3)

        self.Step_Toolbar_3 = QHBoxLayout()
        self.Step_Toolbar_3.setObjectName(u"Step_Toolbar_3")
        self.Add_Step_3 = QPushButton(self.Station_Page_3)
        self.Add_Step_3.setObjectName(u"Add_Step_3")
        self.Add_Step_3.setMinimumSize(QSize(140, 34))
        self.Add_Step_3.setCursor(QCursor(Qt.CursorShape.PointingHandCursor))
        self.Add_Step_3.setStyleSheet(u"\n"
"QPushButton {\n"
"    border: none;\n"
"    background-color: #70969F;\n"
"    border-radius: 5px;\n"
"}\n"
"\n"
"QPushButton:hover {\n"
"    background-color: rgba(255, 255, 255, 40);\n"
"}\n"
"\n"
"QPushButton:pressed {\n"
"    background-color: rgba(255, 255, 255, 70);\n"
"}")
        self.Add_Step_3.setIcon(icon7)

        self.Step_Toolbar_3.addWidget(self.Add_Step_3)

        self.horizontalSpacer_80 = QSpacerItem(40, 20, QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Minimum)

        self.Step_Toolbar_3.addItem(self.horizontalSpacer_80)

        self.Duplicate_Step_3 = QPushButton(self.Station_Page_3)
        self.Duplicate_Step_3.setObjectName(u"Duplicate_Step_3")
        self.Duplicate_Step_3.setMinimumSize(QSize(140, 34))
        self.Duplicate_Step_3.setCursor(QCursor(Qt.CursorShape.PointingHandCursor))
        self.Duplicate_Step_3.setStyleSheet(u"\n"
"QPushButton {\n"
"    border: none;\n"
"    background-color: #70969F;\n"
"    border-radius: 5px;\n"
"}\n"
"\n"
"QPushButton:hover {\n"
"    background-color: rgba(255, 255, 255, 40);\n"
"}\n"
"\n"
"QPushButton:pressed {\n"
"    background-color: rgba(255, 255, 255, 70);\n"
"}")
        self.Duplicate_Step_3.setIcon(icon8)

        self.Step_Toolbar_3.addWidget(self.Duplicate_Step_3)

        self.horizontalSpacer_81 = QSpacerItem(40, 20, QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Minimum)

        self.Step_Toolbar_3.addItem(self.horizontalSpacer_81)

        self.Delete_Step_3 = QPushButton(self.Station_Page_3)
        self.Delete_Step_3.setObjectName(u"Delete_Step_3")
        self.Delete_Step_3.setMinimumSize(QSize(140, 34))
        self.Delete_Step_3.setCursor(QCursor(Qt.CursorShape.PointingHandCursor))
        self.Delete_Step_3.setStyleSheet(u"\n"
"QPushButton {\n"
"    border: none;\n"
"    background-color: #70969F;\n"
"    border-radius: 5px;\n"
"}\n"
"\n"
"QPushButton:hover {\n"
"    background-color: rgba(255, 255, 255, 40);\n"
"}\n"
"\n"
"QPushButton:pressed {\n"
"    background-color: rgba(255, 255, 255, 70);\n"
"}")
        self.Delete_Step_3.setIcon(icon9)

        self.Step_Toolbar_3.addWidget(self.Delete_Step_3)

        self.horizontalSpacer_82 = QSpacerItem(40, 20, QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Minimum)

        self.Step_Toolbar_3.addItem(self.horizontalSpacer_82)

        self.Move_Up_3 = QPushButton(self.Station_Page_3)
        self.Move_Up_3.setObjectName(u"Move_Up_3")
        self.Move_Up_3.setMinimumSize(QSize(140, 34))
        self.Move_Up_3.setCursor(QCursor(Qt.CursorShape.PointingHandCursor))
        self.Move_Up_3.setStyleSheet(u"\n"
"QPushButton {\n"
"    border: none;\n"
"    background-color: #70969F;\n"
"    border-radius: 5px;\n"
"}\n"
"\n"
"QPushButton:hover {\n"
"    background-color: rgba(255, 255, 255, 40);\n"
"}\n"
"\n"
"QPushButton:pressed {\n"
"    background-color: rgba(255, 255, 255, 70);\n"
"}")
        self.Move_Up_3.setIcon(icon10)

        self.Step_Toolbar_3.addWidget(self.Move_Up_3)

        self.horizontalSpacer_83 = QSpacerItem(40, 20, QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Minimum)

        self.Step_Toolbar_3.addItem(self.horizontalSpacer_83)

        self.Move_Down_3 = QPushButton(self.Station_Page_3)
        self.Move_Down_3.setObjectName(u"Move_Down_3")
        self.Move_Down_3.setMinimumSize(QSize(140, 34))
        self.Move_Down_3.setCursor(QCursor(Qt.CursorShape.PointingHandCursor))
        self.Move_Down_3.setStyleSheet(u"\n"
"QPushButton {\n"
"    border: none;\n"
"    background-color: #70969F;\n"
"    border-radius: 5px;\n"
"}\n"
"\n"
"QPushButton:hover {\n"
"    background-color: rgba(255, 255, 255, 40);\n"
"}\n"
"\n"
"QPushButton:pressed {\n"
"    background-color: rgba(255, 255, 255, 70);\n"
"}")
        self.Move_Down_3.setIcon(icon11)

        self.Step_Toolbar_3.addWidget(self.Move_Down_3)

        self.horizontalSpacer_84 = QSpacerItem(40, 20, QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Minimum)

        self.Step_Toolbar_3.addItem(self.horizontalSpacer_84)

        self.Export_Recipe_3 = QPushButton(self.Station_Page_3)
        self.Export_Recipe_3.setObjectName(u"Export_Recipe_3")
        self.Export_Recipe_3.setMinimumSize(QSize(140, 34))
        self.Export_Recipe_3.setCursor(QCursor(Qt.CursorShape.PointingHandCursor))
        self.Export_Recipe_3.setStyleSheet(u"\n"
"QPushButton {\n"
"    border: none;\n"
"    background-color: #70969F;\n"
"    border-radius: 5px;\n"
"}\n"
"\n"
"QPushButton:hover {\n"
"    background-color: rgba(255, 255, 255, 40);\n"
"}\n"
"\n"
"QPushButton:pressed {\n"
"    background-color: rgba(255, 255, 255, 70);\n"
"}")
        self.Export_Recipe_3.setIcon(icon12)

        self.Step_Toolbar_3.addWidget(self.Export_Recipe_3)

        self.horizontalSpacer_85 = QSpacerItem(40, 20, QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Minimum)

        self.Step_Toolbar_3.addItem(self.horizontalSpacer_85)

        self.Import_Recipe_3 = QPushButton(self.Station_Page_3)
        self.Import_Recipe_3.setObjectName(u"Import_Recipe_3")
        self.Import_Recipe_3.setMinimumSize(QSize(140, 34))
        self.Import_Recipe_3.setCursor(QCursor(Qt.CursorShape.PointingHandCursor))
        self.Import_Recipe_3.setStyleSheet(u"\n"
"QPushButton {\n"
"    border: none;\n"
"    background-color: #70969F;\n"
"    border-radius: 5px;\n"
"}\n"
"\n"
"QPushButton:hover {\n"
"    background-color: rgba(255, 255, 255, 40);\n"
"}\n"
"\n"
"QPushButton:pressed {\n"
"    background-color: rgba(255, 255, 255, 70);\n"
"}")
        self.Import_Recipe_3.setIcon(icon13)

        self.Step_Toolbar_3.addWidget(self.Import_Recipe_3)


        self.Recipe_List_Layout_3.addLayout(self.Step_Toolbar_3)

        self.Recipe_Table_3 = QTableWidget(self.Station_Page_3)
        if (self.Recipe_Table_3.columnCount() < 8):
            self.Recipe_Table_3.setColumnCount(8)
        __qtablewidgetitem70 = QTableWidgetItem()
        self.Recipe_Table_3.setHorizontalHeaderItem(0, __qtablewidgetitem70)
        __qtablewidgetitem71 = QTableWidgetItem()
        self.Recipe_Table_3.setHorizontalHeaderItem(1, __qtablewidgetitem71)
        __qtablewidgetitem72 = QTableWidgetItem()
        self.Recipe_Table_3.setHorizontalHeaderItem(2, __qtablewidgetitem72)
        __qtablewidgetitem73 = QTableWidgetItem()
        self.Recipe_Table_3.setHorizontalHeaderItem(3, __qtablewidgetitem73)
        __qtablewidgetitem74 = QTableWidgetItem()
        self.Recipe_Table_3.setHorizontalHeaderItem(4, __qtablewidgetitem74)
        __qtablewidgetitem75 = QTableWidgetItem()
        self.Recipe_Table_3.setHorizontalHeaderItem(5, __qtablewidgetitem75)
        __qtablewidgetitem76 = QTableWidgetItem()
        self.Recipe_Table_3.setHorizontalHeaderItem(6, __qtablewidgetitem76)
        __qtablewidgetitem77 = QTableWidgetItem()
        self.Recipe_Table_3.setHorizontalHeaderItem(7, __qtablewidgetitem77)
        if (self.Recipe_Table_3.rowCount() < 3):
            self.Recipe_Table_3.setRowCount(3)
        __qtablewidgetitem78 = QTableWidgetItem()
        self.Recipe_Table_3.setVerticalHeaderItem(0, __qtablewidgetitem78)
        __qtablewidgetitem79 = QTableWidgetItem()
        self.Recipe_Table_3.setVerticalHeaderItem(1, __qtablewidgetitem79)
        __qtablewidgetitem80 = QTableWidgetItem()
        self.Recipe_Table_3.setVerticalHeaderItem(2, __qtablewidgetitem80)
        __qtablewidgetitem81 = QTableWidgetItem()
        self.Recipe_Table_3.setItem(0, 0, __qtablewidgetitem81)
        __qtablewidgetitem82 = QTableWidgetItem()
        self.Recipe_Table_3.setItem(0, 1, __qtablewidgetitem82)
        __qtablewidgetitem83 = QTableWidgetItem()
        self.Recipe_Table_3.setItem(0, 2, __qtablewidgetitem83)
        __qtablewidgetitem84 = QTableWidgetItem()
        self.Recipe_Table_3.setItem(0, 3, __qtablewidgetitem84)
        __qtablewidgetitem85 = QTableWidgetItem()
        self.Recipe_Table_3.setItem(0, 4, __qtablewidgetitem85)
        __qtablewidgetitem86 = QTableWidgetItem()
        self.Recipe_Table_3.setItem(0, 5, __qtablewidgetitem86)
        __qtablewidgetitem87 = QTableWidgetItem()
        self.Recipe_Table_3.setItem(0, 6, __qtablewidgetitem87)
        __qtablewidgetitem88 = QTableWidgetItem()
        self.Recipe_Table_3.setItem(0, 7, __qtablewidgetitem88)
        __qtablewidgetitem89 = QTableWidgetItem()
        self.Recipe_Table_3.setItem(1, 0, __qtablewidgetitem89)
        __qtablewidgetitem90 = QTableWidgetItem()
        self.Recipe_Table_3.setItem(1, 1, __qtablewidgetitem90)
        __qtablewidgetitem91 = QTableWidgetItem()
        self.Recipe_Table_3.setItem(1, 2, __qtablewidgetitem91)
        __qtablewidgetitem92 = QTableWidgetItem()
        self.Recipe_Table_3.setItem(1, 3, __qtablewidgetitem92)
        __qtablewidgetitem93 = QTableWidgetItem()
        self.Recipe_Table_3.setItem(1, 4, __qtablewidgetitem93)
        __qtablewidgetitem94 = QTableWidgetItem()
        self.Recipe_Table_3.setItem(1, 5, __qtablewidgetitem94)
        __qtablewidgetitem95 = QTableWidgetItem()
        self.Recipe_Table_3.setItem(1, 6, __qtablewidgetitem95)
        __qtablewidgetitem96 = QTableWidgetItem()
        self.Recipe_Table_3.setItem(1, 7, __qtablewidgetitem96)
        __qtablewidgetitem97 = QTableWidgetItem()
        self.Recipe_Table_3.setItem(2, 0, __qtablewidgetitem97)
        __qtablewidgetitem98 = QTableWidgetItem()
        self.Recipe_Table_3.setItem(2, 1, __qtablewidgetitem98)
        __qtablewidgetitem99 = QTableWidgetItem()
        self.Recipe_Table_3.setItem(2, 2, __qtablewidgetitem99)
        __qtablewidgetitem100 = QTableWidgetItem()
        self.Recipe_Table_3.setItem(2, 3, __qtablewidgetitem100)
        __qtablewidgetitem101 = QTableWidgetItem()
        self.Recipe_Table_3.setItem(2, 4, __qtablewidgetitem101)
        __qtablewidgetitem102 = QTableWidgetItem()
        self.Recipe_Table_3.setItem(2, 5, __qtablewidgetitem102)
        __qtablewidgetitem103 = QTableWidgetItem()
        self.Recipe_Table_3.setItem(2, 6, __qtablewidgetitem103)
        __qtablewidgetitem104 = QTableWidgetItem()
        self.Recipe_Table_3.setItem(2, 7, __qtablewidgetitem104)
        self.Recipe_Table_3.setObjectName(u"Recipe_Table_3")
        self.Recipe_Table_3.setMinimumSize(QSize(1300, 220))
        self.Recipe_Table_3.setMaximumSize(QSize(1300, 16777215))
        self.Recipe_Table_3.setEditTriggers(QAbstractItemView.EditTrigger.NoEditTriggers)
        self.Recipe_Table_3.setAlternatingRowColors(True)
        self.Recipe_Table_3.setSelectionMode(QAbstractItemView.SelectionMode.SingleSelection)
        self.Recipe_Table_3.setSelectionBehavior(QAbstractItemView.SelectionBehavior.SelectRows)
        self.Recipe_Table_3.setShowGrid(False)
        self.Recipe_Table_3.setRowCount(3)
        self.Recipe_Table_3.horizontalHeader().setDefaultSectionSize(150)
        self.Recipe_Table_3.horizontalHeader().setStretchLastSection(True)
        self.Recipe_Table_3.verticalHeader().setVisible(False)
        self.Recipe_Table_3.verticalHeader().setDefaultSectionSize(40)

        self.Recipe_List_Layout_3.addWidget(self.Recipe_Table_3)


        self.Recipe_Content_3.addLayout(self.Recipe_List_Layout_3)

        self.horizontalSpacer_86 = QSpacerItem(40, 20, QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Minimum)

        self.Recipe_Content_3.addItem(self.horizontalSpacer_86)

        self.Recipe_Content_3.setStretch(0, 1)

        self.horizontalLayout_58.addLayout(self.Recipe_Content_3)

        self.verticalLayout_24 = QVBoxLayout()
        self.verticalLayout_24.setObjectName(u"verticalLayout_24")
        self.horizontalLayout_74 = QHBoxLayout()
        self.horizontalLayout_74.setObjectName(u"horizontalLayout_74")
        self.Calibration_Open_3 = QPushButton(self.Station_Page_3)
        self.Calibration_Open_3.setObjectName(u"Calibration_Open_3")
        self.Calibration_Open_3.setMinimumSize(QSize(150, 50))
        self.Calibration_Open_3.setMaximumSize(QSize(150, 50))
        self.Calibration_Open_3.setCursor(QCursor(Qt.CursorShape.PointingHandCursor))
        self.Calibration_Open_3.setStyleSheet(u"\n"
"\n"
"\n"
"QPushButton {\n"
"    border: none;\n"
"background-color: rgb(92, 167, 186);\n"
"    border-radius: 5px;\n"
"}\n"
"\n"
"QPushButton:hover {\n"
"    background-color: rgba(255, 255, 255, 40);\n"
"}\n"
"\n"
"QPushButton:pressed {\n"
"    background-color: rgba(255, 255, 255, 70);\n"
"}")
        self.Calibration_Open_3.setIcon(icon14)

        self.horizontalLayout_74.addWidget(self.Calibration_Open_3, 0, Qt.AlignmentFlag.AlignHCenter)


        self.verticalLayout_24.addLayout(self.horizontalLayout_74)

        self.verticalLayout_25 = QVBoxLayout()
        self.verticalLayout_25.setObjectName(u"verticalLayout_25")
        self.horizontalLayout_59 = QHBoxLayout()
        self.horizontalLayout_59.setObjectName(u"horizontalLayout_59")
        self.Run_Time_Label_3 = QLabel(self.Station_Page_3)
        self.Run_Time_Label_3.setObjectName(u"Run_Time_Label_3")
        self.Run_Time_Label_3.setMaximumSize(QSize(55555, 16777215))
        self.Run_Time_Label_3.setStyleSheet(u"color: rgb(176, 223, 131);\n"
"font: 12pt \"Segoe UI\";")
        self.Run_Time_Label_3.setAlignment(Qt.AlignmentFlag.AlignBottom|Qt.AlignmentFlag.AlignLeading|Qt.AlignmentFlag.AlignLeft)

        self.horizontalLayout_59.addWidget(self.Run_Time_Label_3)

        self.horizontalSpacer_78 = QSpacerItem(40, 20, QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Minimum)

        self.horizontalLayout_59.addItem(self.horizontalSpacer_78)

        self.Current_F_3 = QLabel(self.Station_Page_3)
        self.Current_F_3.setObjectName(u"Current_F_3")
        self.Current_F_3.setStyleSheet(u"font: 12pt \"Segoe UI\";")
        self.Current_F_3.setAlignment(Qt.AlignmentFlag.AlignBottom|Qt.AlignmentFlag.AlignRight|Qt.AlignmentFlag.AlignTrailing)

        self.horizontalLayout_59.addWidget(self.Current_F_3)


        self.verticalLayout_25.addLayout(self.horizontalLayout_59)

        self.label_16 = QLabel(self.Station_Page_3)
        self.label_16.setObjectName(u"label_16")
        self.label_16.setStyleSheet(u"font: 20pt \"Segoe UI\";\n"
"color: rgb(255, 253, 153);")
        self.label_16.setAlignment(Qt.AlignmentFlag.AlignCenter)

        self.verticalLayout_25.addWidget(self.label_16)

        self.horizontalLayout_60 = QHBoxLayout()
        self.horizontalLayout_60.setObjectName(u"horizontalLayout_60")
        self.Step_Action_Label_3 = QLabel(self.Station_Page_3)
        self.Step_Action_Label_3.setObjectName(u"Step_Action_Label_3")
        self.Step_Action_Label_3.setMinimumSize(QSize(0, 50))
        self.Step_Action_Label_3.setMaximumSize(QSize(16777215, 50))
        self.Step_Action_Label_3.setStyleSheet(u"color: rgb(196, 226, 216);\n"
"font: 15pt \"Segoe UI\";")

        self.horizontalLayout_60.addWidget(self.Step_Action_Label_3)

        self.horizontalSpacer_87 = QSpacerItem(40, 20, QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Minimum)

        self.horizontalLayout_60.addItem(self.horizontalSpacer_87)

        self.Step_Action_3 = QComboBox(self.Station_Page_3)
        self.Step_Action_3.addItem("")
        self.Step_Action_3.addItem("")
        self.Step_Action_3.addItem("")
        self.Step_Action_3.addItem("")
        self.Step_Action_3.addItem("")
        self.Step_Action_3.setObjectName(u"Step_Action_3")
        self.Step_Action_3.setMinimumSize(QSize(200, 50))
        self.Step_Action_3.setMaximumSize(QSize(200, 50))
        self.Step_Action_3.setStyleSheet(u"color: rgb(196, 226, 216);\n"
"font: 15pt \"Segoe UI\";")

        self.horizontalLayout_60.addWidget(self.Step_Action_3)


        self.verticalLayout_25.addLayout(self.horizontalLayout_60)

        self.horizontalLayout_61 = QHBoxLayout()
        self.horizontalLayout_61.setObjectName(u"horizontalLayout_61")
        self.Step_Target_Label_3 = QLabel(self.Station_Page_3)
        self.Step_Target_Label_3.setObjectName(u"Step_Target_Label_3")
        self.Step_Target_Label_3.setMinimumSize(QSize(0, 50))
        self.Step_Target_Label_3.setMaximumSize(QSize(16777215, 50))
        self.Step_Target_Label_3.setStyleSheet(u"color: rgb(196, 226, 216);\n"
"font: 15pt \"Segoe UI\";")

        self.horizontalLayout_61.addWidget(self.Step_Target_Label_3)

        self.horizontalSpacer_88 = QSpacerItem(40, 20, QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Minimum)

        self.horizontalLayout_61.addItem(self.horizontalSpacer_88)

        self.Step_Target_3 = QDoubleSpinBox(self.Station_Page_3)
        self.Step_Target_3.setObjectName(u"Step_Target_3")
        self.Step_Target_3.setMinimumSize(QSize(200, 50))
        self.Step_Target_3.setMaximumSize(QSize(200, 50))
        self.Step_Target_3.setStyleSheet(u"color: rgb(196, 226, 216);\n"
"font: 15pt \"Segoe UI\";")
        self.Step_Target_3.setKeyboardTracking(False)
        self.Step_Target_3.setDecimals(0)
        self.Step_Target_3.setMinimum(-3200.000000000000000)
        self.Step_Target_3.setMaximum(0.000000000000000)
        self.Step_Target_3.setValue(0.000000000000000)

        self.horizontalLayout_61.addWidget(self.Step_Target_3)


        self.verticalLayout_25.addLayout(self.horizontalLayout_61)

        self.horizontalLayout_62 = QHBoxLayout()
        self.horizontalLayout_62.setObjectName(u"horizontalLayout_62")
        self.Step_Speed_Label_3 = QLabel(self.Station_Page_3)
        self.Step_Speed_Label_3.setObjectName(u"Step_Speed_Label_3")
        self.Step_Speed_Label_3.setMinimumSize(QSize(0, 50))
        self.Step_Speed_Label_3.setMaximumSize(QSize(16777215, 50))
        self.Step_Speed_Label_3.setStyleSheet(u"color: rgb(196, 226, 216);\n"
"font: 15pt \"Segoe UI\";")

        self.horizontalLayout_62.addWidget(self.Step_Speed_Label_3)

        self.horizontalSpacer_89 = QSpacerItem(40, 20, QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Minimum)

        self.horizontalLayout_62.addItem(self.horizontalSpacer_89)

        self.Step_Speed_3 = QDoubleSpinBox(self.Station_Page_3)
        self.Step_Speed_3.setObjectName(u"Step_Speed_3")
        self.Step_Speed_3.setMinimumSize(QSize(200, 50))
        self.Step_Speed_3.setMaximumSize(QSize(200, 50))
        self.Step_Speed_3.setStyleSheet(u"color: rgb(196, 226, 216);\n"
"font: 15pt \"Segoe UI\";")
        self.Step_Speed_3.setKeyboardTracking(False)
        self.Step_Speed_3.setDecimals(0)
        self.Step_Speed_3.setMinimum(0.000000000000000)
        self.Step_Speed_3.setMaximum(1000000.000000000000000)
        self.Step_Speed_3.setValue(0.000000000000000)

        self.horizontalLayout_62.addWidget(self.Step_Speed_3)


        self.verticalLayout_25.addLayout(self.horizontalLayout_62)

        self.horizontalLayout_63 = QHBoxLayout()
        self.horizontalLayout_63.setObjectName(u"horizontalLayout_63")
        self.Step_Completion_Label_3 = QLabel(self.Station_Page_3)
        self.Step_Completion_Label_3.setObjectName(u"Step_Completion_Label_3")
        self.Step_Completion_Label_3.setMinimumSize(QSize(0, 50))
        self.Step_Completion_Label_3.setMaximumSize(QSize(16777215, 50))
        self.Step_Completion_Label_3.setStyleSheet(u"color: rgb(196, 226, 216);\n"
"font: 15pt \"Segoe UI\";")

        self.horizontalLayout_63.addWidget(self.Step_Completion_Label_3)

        self.horizontalSpacer_90 = QSpacerItem(40, 20, QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Minimum)

        self.horizontalLayout_63.addItem(self.horizontalSpacer_90)

        self.Step_Completion_3 = QComboBox(self.Station_Page_3)
        self.Step_Completion_3.addItem("")
        self.Step_Completion_3.addItem("")
        self.Step_Completion_3.setObjectName(u"Step_Completion_3")
        self.Step_Completion_3.setMinimumSize(QSize(200, 50))
        self.Step_Completion_3.setMaximumSize(QSize(200, 50))
        self.Step_Completion_3.setStyleSheet(u"color: rgb(196, 226, 216);\n"
"font: 15pt \"Segoe UI\";")

        self.horizontalLayout_63.addWidget(self.Step_Completion_3)


        self.verticalLayout_25.addLayout(self.horizontalLayout_63)

        self.horizontalLayout_64 = QHBoxLayout()
        self.horizontalLayout_64.setObjectName(u"horizontalLayout_64")
        self.Step_Field_Label_4_3 = QLabel(self.Station_Page_3)
        self.Step_Field_Label_4_3.setObjectName(u"Step_Field_Label_4_3")
        self.Step_Field_Label_4_3.setMinimumSize(QSize(0, 50))
        self.Step_Field_Label_4_3.setMaximumSize(QSize(16777215, 50))
        self.Step_Field_Label_4_3.setStyleSheet(u"color: rgb(196, 226, 216);\n"
"font: 15pt \"Segoe UI\";")

        self.horizontalLayout_64.addWidget(self.Step_Field_Label_4_3)

        self.horizontalSpacer_91 = QSpacerItem(40, 20, QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Minimum)

        self.horizontalLayout_64.addItem(self.horizontalSpacer_91)

        self.Step_Dwell_3 = QDoubleSpinBox(self.Station_Page_3)
        self.Step_Dwell_3.setObjectName(u"Step_Dwell_3")
        self.Step_Dwell_3.setMinimumSize(QSize(200, 50))
        self.Step_Dwell_3.setMaximumSize(QSize(200, 50))
        self.Step_Dwell_3.setStyleSheet(u"color: rgb(196, 226, 216);\n"
"font: 15pt \"Segoe UI\";")
        self.Step_Dwell_3.setKeyboardTracking(False)
        self.Step_Dwell_3.setDecimals(3)
        self.Step_Dwell_3.setMinimum(0.000000000000000)
        self.Step_Dwell_3.setMaximum(3600.000000000000000)
        self.Step_Dwell_3.setValue(0.000000000000000)

        self.horizontalLayout_64.addWidget(self.Step_Dwell_3)


        self.verticalLayout_25.addLayout(self.horizontalLayout_64)

        self.horizontalLayout_65 = QHBoxLayout()
        self.horizontalLayout_65.setObjectName(u"horizontalLayout_65")
        self.Step_Field_Label_5_3 = QLabel(self.Station_Page_3)
        self.Step_Field_Label_5_3.setObjectName(u"Step_Field_Label_5_3")
        self.Step_Field_Label_5_3.setMinimumSize(QSize(0, 50))
        self.Step_Field_Label_5_3.setMaximumSize(QSize(16777215, 50))
        self.Step_Field_Label_5_3.setStyleSheet(u"color: rgb(196, 226, 216);\n"
"font: 15pt \"Segoe UI\";")

        self.horizontalLayout_65.addWidget(self.Step_Field_Label_5_3)

        self.horizontalSpacer_92 = QSpacerItem(40, 20, QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Minimum)

        self.horizontalLayout_65.addItem(self.horizontalSpacer_92)

        self.Step_Sample_3 = QCheckBox(self.Station_Page_3)
        self.Step_Sample_3.setObjectName(u"Step_Sample_3")
        self.Step_Sample_3.setMinimumSize(QSize(200, 50))
        self.Step_Sample_3.setMaximumSize(QSize(200, 50))
        self.Step_Sample_3.setStyleSheet(u"color: rgb(196, 226, 216);\n"
"font: 15pt \"Segoe UI\";")

        self.horizontalLayout_65.addWidget(self.Step_Sample_3)


        self.verticalLayout_25.addLayout(self.horizontalLayout_65)

        self.horizontalLayout_66 = QHBoxLayout()
        self.horizontalLayout_66.setObjectName(u"horizontalLayout_66")
        self.Step_Field_Label_6_3 = QLabel(self.Station_Page_3)
        self.Step_Field_Label_6_3.setObjectName(u"Step_Field_Label_6_3")
        self.Step_Field_Label_6_3.setMinimumSize(QSize(0, 50))
        self.Step_Field_Label_6_3.setMaximumSize(QSize(16777215, 50))
        self.Step_Field_Label_6_3.setStyleSheet(u"color: rgb(196, 226, 216);\n"
"font: 15pt \"Segoe UI\";")

        self.horizontalLayout_66.addWidget(self.Step_Field_Label_6_3)

        self.horizontalSpacer_93 = QSpacerItem(40, 20, QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Minimum)

        self.horizontalLayout_66.addItem(self.horizontalSpacer_93)

        self.Step_Note_3 = QLineEdit(self.Station_Page_3)
        self.Step_Note_3.setObjectName(u"Step_Note_3")
        self.Step_Note_3.setMinimumSize(QSize(200, 50))
        self.Step_Note_3.setMaximumSize(QSize(200, 50))
        self.Step_Note_3.setStyleSheet(u"color: rgb(196, 226, 216);\n"
"font: 15pt \"Segoe UI\";")
        self.Step_Note_3.setMaxLength(200)

        self.horizontalLayout_66.addWidget(self.Step_Note_3)


        self.verticalLayout_25.addLayout(self.horizontalLayout_66)

        self.horizontalLayout_67 = QHBoxLayout()
        self.horizontalLayout_67.setObjectName(u"horizontalLayout_67")
        self.Step_Force_Target_Label_3 = QLabel(self.Station_Page_3)
        self.Step_Force_Target_Label_3.setObjectName(u"Step_Force_Target_Label_3")
        self.Step_Force_Target_Label_3.setMinimumSize(QSize(0, 50))
        self.Step_Force_Target_Label_3.setMaximumSize(QSize(16777215, 50))
        self.Step_Force_Target_Label_3.setStyleSheet(u"color: rgb(196, 226, 216);\n"
"font: 15pt \"Segoe UI\";")

        self.horizontalLayout_67.addWidget(self.Step_Force_Target_Label_3)

        self.horizontalSpacer_94 = QSpacerItem(40, 20, QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Minimum)

        self.horizontalLayout_67.addItem(self.horizontalSpacer_94)

        self.Step_Force_Target_3 = QDoubleSpinBox(self.Station_Page_3)
        self.Step_Force_Target_3.setObjectName(u"Step_Force_Target_3")
        self.Step_Force_Target_3.setMinimumSize(QSize(200, 50))
        self.Step_Force_Target_3.setMaximumSize(QSize(200, 50))
        self.Step_Force_Target_3.setStyleSheet(u"color: rgb(196, 226, 216);\n"
"font: 15pt \"Segoe UI\";")
        self.Step_Force_Target_3.setKeyboardTracking(False)
        self.Step_Force_Target_3.setDecimals(0)
        self.Step_Force_Target_3.setMinimum(-1000000.000000000000000)
        self.Step_Force_Target_3.setMaximum(1000000.000000000000000)
        self.Step_Force_Target_3.setValue(0.000000000000000)

        self.horizontalLayout_67.addWidget(self.Step_Force_Target_3)


        self.verticalLayout_25.addLayout(self.horizontalLayout_67)

        self.horizontalLayout_68 = QHBoxLayout()
        self.horizontalLayout_68.setObjectName(u"horizontalLayout_68")
        self.Step_Force_Speed_Label_3 = QLabel(self.Station_Page_3)
        self.Step_Force_Speed_Label_3.setObjectName(u"Step_Force_Speed_Label_3")
        self.Step_Force_Speed_Label_3.setMinimumSize(QSize(0, 50))
        self.Step_Force_Speed_Label_3.setMaximumSize(QSize(16777215, 50))
        self.Step_Force_Speed_Label_3.setStyleSheet(u"color: rgb(196, 226, 216);\n"
"font: 15pt \"Segoe UI\";")

        self.horizontalLayout_68.addWidget(self.Step_Force_Speed_Label_3)

        self.horizontalSpacer_95 = QSpacerItem(40, 20, QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Minimum)

        self.horizontalLayout_68.addItem(self.horizontalSpacer_95)

        self.Step_Force_Speed_3 = QDoubleSpinBox(self.Station_Page_3)
        self.Step_Force_Speed_3.setObjectName(u"Step_Force_Speed_3")
        self.Step_Force_Speed_3.setMinimumSize(QSize(200, 50))
        self.Step_Force_Speed_3.setMaximumSize(QSize(200, 50))
        self.Step_Force_Speed_3.setStyleSheet(u"color: rgb(196, 226, 216);\n"
"font: 15pt \"Segoe UI\";")
        self.Step_Force_Speed_3.setKeyboardTracking(False)
        self.Step_Force_Speed_3.setDecimals(0)
        self.Step_Force_Speed_3.setMinimum(0.000000000000000)
        self.Step_Force_Speed_3.setMaximum(1000000.000000000000000)
        self.Step_Force_Speed_3.setValue(15.000000000000000)

        self.horizontalLayout_68.addWidget(self.Step_Force_Speed_3)


        self.verticalLayout_25.addLayout(self.horizontalLayout_68)


        self.verticalLayout_24.addLayout(self.verticalLayout_25)

        self.verticalLayout_26 = QVBoxLayout()
        self.verticalLayout_26.setObjectName(u"verticalLayout_26")
        self.label_17 = QLabel(self.Station_Page_3)
        self.label_17.setObjectName(u"label_17")
        self.label_17.setStyleSheet(u"font: 20pt \"Segoe UI\";\n"
"color: rgb(255, 253, 153);")
        self.label_17.setAlignment(Qt.AlignmentFlag.AlignCenter)

        self.verticalLayout_26.addWidget(self.label_17)

        self.horizontalLayout_69 = QHBoxLayout()
        self.horizontalLayout_69.setObjectName(u"horizontalLayout_69")
        self.Torque_Min_Label_3 = QLabel(self.Station_Page_3)
        self.Torque_Min_Label_3.setObjectName(u"Torque_Min_Label_3")
        self.Torque_Min_Label_3.setMinimumSize(QSize(0, 50))
        self.Torque_Min_Label_3.setMaximumSize(QSize(16777215, 50))
        self.Torque_Min_Label_3.setStyleSheet(u"font: 16pt \"Segoe UI\";")

        self.horizontalLayout_69.addWidget(self.Torque_Min_Label_3)

        self.horizontalSpacer_96 = QSpacerItem(40, 20, QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Minimum)

        self.horizontalLayout_69.addItem(self.horizontalSpacer_96)

        self.Torque_Min_3 = QDoubleSpinBox(self.Station_Page_3)
        self.Torque_Min_3.setObjectName(u"Torque_Min_3")
        self.Torque_Min_3.setMinimumSize(QSize(0, 40))
        self.Torque_Min_3.setMaximumSize(QSize(16777215, 40))
        self.Torque_Min_3.setStyleSheet(u"font: 16pt \"Segoe UI\";")
        self.Torque_Min_3.setKeyboardTracking(False)
        self.Torque_Min_3.setDecimals(1)
        self.Torque_Min_3.setMinimum(0.000000000000000)
        self.Torque_Min_3.setMaximum(1000000.000000000000000)
        self.Torque_Min_3.setSingleStep(0.100000000000000)
        self.Torque_Min_3.setValue(24.000000000000000)

        self.horizontalLayout_69.addWidget(self.Torque_Min_3)


        self.verticalLayout_26.addLayout(self.horizontalLayout_69)

        self.horizontalLayout_70 = QHBoxLayout()
        self.horizontalLayout_70.setObjectName(u"horizontalLayout_70")
        self.Torque_Max_Label_3 = QLabel(self.Station_Page_3)
        self.Torque_Max_Label_3.setObjectName(u"Torque_Max_Label_3")
        self.Torque_Max_Label_3.setStyleSheet(u"font: 16pt \"Segoe UI\";")

        self.horizontalLayout_70.addWidget(self.Torque_Max_Label_3)

        self.horizontalSpacer_97 = QSpacerItem(40, 20, QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Minimum)

        self.horizontalLayout_70.addItem(self.horizontalSpacer_97)

        self.Torque_Max_3 = QDoubleSpinBox(self.Station_Page_3)
        self.Torque_Max_3.setObjectName(u"Torque_Max_3")
        self.Torque_Max_3.setMinimumSize(QSize(0, 40))
        self.Torque_Max_3.setMaximumSize(QSize(16777215, 40))
        self.Torque_Max_3.setStyleSheet(u"font: 16pt \"Segoe UI\";")
        self.Torque_Max_3.setKeyboardTracking(False)
        self.Torque_Max_3.setDecimals(1)
        self.Torque_Max_3.setMinimum(0.000000000000000)
        self.Torque_Max_3.setMaximum(1000000.000000000000000)
        self.Torque_Max_3.setSingleStep(0.100000000000000)
        self.Torque_Max_3.setValue(28.000000000000000)

        self.horizontalLayout_70.addWidget(self.Torque_Max_3)


        self.verticalLayout_26.addLayout(self.horizontalLayout_70)

        self.horizontalLayout_71 = QHBoxLayout()
        self.horizontalLayout_71.setObjectName(u"horizontalLayout_71")
        self.Torque_Min_Label_6 = QLabel(self.Station_Page_3)
        self.Torque_Min_Label_6.setObjectName(u"Torque_Min_Label_6")
        self.Torque_Min_Label_6.setMinimumSize(QSize(0, 50))
        self.Torque_Min_Label_6.setMaximumSize(QSize(16777215, 50))
        self.Torque_Min_Label_6.setStyleSheet(u"font: 16pt \"Segoe UI\";")

        self.horizontalLayout_71.addWidget(self.Torque_Min_Label_6)

        self.horizontalSpacer_98 = QSpacerItem(40, 20, QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Minimum)

        self.horizontalLayout_71.addItem(self.horizontalSpacer_98)

        self.Tickpoint_Torque_Min_3 = QDoubleSpinBox(self.Station_Page_3)
        self.Tickpoint_Torque_Min_3.setObjectName(u"Tickpoint_Torque_Min_3")
        self.Tickpoint_Torque_Min_3.setMinimumSize(QSize(0, 40))
        self.Tickpoint_Torque_Min_3.setMaximumSize(QSize(16777215, 40))
        self.Tickpoint_Torque_Min_3.setStyleSheet(u"font: 16pt \"Segoe UI\";")
        self.Tickpoint_Torque_Min_3.setKeyboardTracking(False)
        self.Tickpoint_Torque_Min_3.setDecimals(1)
        self.Tickpoint_Torque_Min_3.setMinimum(0.000000000000000)
        self.Tickpoint_Torque_Min_3.setMaximum(1000000.000000000000000)
        self.Tickpoint_Torque_Min_3.setSingleStep(0.100000000000000)
        self.Tickpoint_Torque_Min_3.setValue(24.000000000000000)

        self.horizontalLayout_71.addWidget(self.Tickpoint_Torque_Min_3)


        self.verticalLayout_26.addLayout(self.horizontalLayout_71)

        self.verticalSpacer_35 = QSpacerItem(20, 20, QSizePolicy.Policy.Minimum, QSizePolicy.Policy.Fixed)

        self.verticalLayout_26.addItem(self.verticalSpacer_35)


        self.verticalLayout_24.addLayout(self.verticalLayout_26)


        self.horizontalLayout_58.addLayout(self.verticalLayout_24)


        self.verticalLayout_23.addLayout(self.horizontalLayout_58)

        self.horizontalLayout_72 = QHBoxLayout()
        self.horizontalLayout_72.setObjectName(u"horizontalLayout_72")
        self.Motion_Toolbar_3 = QHBoxLayout()
        self.Motion_Toolbar_3.setObjectName(u"Motion_Toolbar_3")
        self.horizontalSpacer_99 = QSpacerItem(40, 20, QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Minimum)

        self.Motion_Toolbar_3.addItem(self.horizontalSpacer_99)

        self.Run_Step_3 = QPushButton(self.Station_Page_3)
        self.Run_Step_3.setObjectName(u"Run_Step_3")
        self.Run_Step_3.setEnabled(True)
        self.Run_Step_3.setMinimumSize(QSize(150, 30))
        self.Run_Step_3.setMaximumSize(QSize(150, 50))
        self.Run_Step_3.setCursor(QCursor(Qt.CursorShape.PointingHandCursor))
        self.Run_Step_3.setStyleSheet(u"QPushButton {\n"
"    border: none;\n"
"    background-color: #269D81;\n"
"    border-radius: 5px;\n"
"}\n"
"\n"
"QPushButton:hover {\n"
"    background-color: rgba(255, 255, 255, 40);\n"
"}\n"
"\n"
"QPushButton:pressed {\n"
"    background-color: rgba(255, 255, 255, 70);\n"
"}")
        self.Run_Step_3.setIcon(icon15)
        self.Run_Step_3.setAutoRepeat(False)

        self.Motion_Toolbar_3.addWidget(self.Run_Step_3)

        self.horizontalSpacer_100 = QSpacerItem(40, 20, QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Minimum)

        self.Motion_Toolbar_3.addItem(self.horizontalSpacer_100)

        self.Run_Flow_3 = QPushButton(self.Station_Page_3)
        self.Run_Flow_3.setObjectName(u"Run_Flow_3")
        self.Run_Flow_3.setEnabled(True)
        self.Run_Flow_3.setMinimumSize(QSize(150, 30))
        self.Run_Flow_3.setMaximumSize(QSize(150, 50))
        self.Run_Flow_3.setCursor(QCursor(Qt.CursorShape.PointingHandCursor))
        self.Run_Flow_3.setStyleSheet(u"\n"
"QPushButton {\n"
"    border: none;\n"
"    background-color: rgb(1, 77, 103);\n"
"    border-radius: 5px;\n"
"}\n"
"\n"
"QPushButton:hover {\n"
"    background-color: rgba(255, 255, 255, 40);\n"
"}\n"
"\n"
"QPushButton:pressed {\n"
"    background-color: rgba(255, 255, 255, 70);\n"
"}")
        self.Run_Flow_3.setIcon(icon16)
        self.Run_Flow_3.setAutoRepeat(False)

        self.Motion_Toolbar_3.addWidget(self.Run_Flow_3)

        self.horizontalSpacer_101 = QSpacerItem(40, 20, QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Minimum)

        self.Motion_Toolbar_3.addItem(self.horizontalSpacer_101)

        self.Stop_Motion_3 = QPushButton(self.Station_Page_3)
        self.Stop_Motion_3.setObjectName(u"Stop_Motion_3")
        self.Stop_Motion_3.setEnabled(True)
        self.Stop_Motion_3.setMinimumSize(QSize(150, 30))
        self.Stop_Motion_3.setMaximumSize(QSize(150, 50))
        self.Stop_Motion_3.setCursor(QCursor(Qt.CursorShape.PointingHandCursor))
        self.Stop_Motion_3.setStyleSheet(u"\n"
"\n"
"QPushButton {\n"
"    border: none;\n"
"    background-color: rgb(247, 68, 97);\n"
"    border-radius: 5px;\n"
"}\n"
"\n"
"QPushButton:hover {\n"
"    background-color: rgba(255, 255, 255, 40);\n"
"}\n"
"\n"
"QPushButton:pressed {\n"
"    background-color: rgba(255, 255, 255, 70);\n"
"}")
        self.Stop_Motion_3.setIcon(icon17)
        self.Stop_Motion_3.setAutoRepeat(False)

        self.Motion_Toolbar_3.addWidget(self.Stop_Motion_3)

        self.horizontalSpacer_102 = QSpacerItem(40, 20, QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Minimum)

        self.Motion_Toolbar_3.addItem(self.horizontalSpacer_102)

        self.Station_Reset_3 = QPushButton(self.Station_Page_3)
        self.Station_Reset_3.setObjectName(u"Station_Reset_3")
        self.Station_Reset_3.setMinimumSize(QSize(150, 30))
        self.Station_Reset_3.setMaximumSize(QSize(150, 50))
        self.Station_Reset_3.setCursor(QCursor(Qt.CursorShape.PointingHandCursor))
        self.Station_Reset_3.setStyleSheet(u"\n"
"\n"
"\n"
"QPushButton {\n"
"    border: none;\n"
"background-color: rgb(107, 90, 82);\n"
"    border-radius: 5px;\n"
"}\n"
"\n"
"QPushButton:hover {\n"
"    background-color: rgba(255, 255, 255, 40);\n"
"}\n"
"\n"
"QPushButton:pressed {\n"
"    background-color: rgba(255, 255, 255, 70);\n"
"}")
        self.Station_Reset_3.setIcon(icon18)
        self.Station_Reset_3.setAutoRepeat(False)

        self.Motion_Toolbar_3.addWidget(self.Station_Reset_3)

        self.horizontalSpacer_103 = QSpacerItem(300, 20, QSizePolicy.Policy.Fixed, QSizePolicy.Policy.Minimum)

        self.Motion_Toolbar_3.addItem(self.horizontalSpacer_103)

        self.Save_Recipe_3 = QPushButton(self.Station_Page_3)
        self.Save_Recipe_3.setObjectName(u"Save_Recipe_3")
        self.Save_Recipe_3.setMinimumSize(QSize(150, 30))
        self.Save_Recipe_3.setMaximumSize(QSize(150, 50))
        self.Save_Recipe_3.setCursor(QCursor(Qt.CursorShape.PointingHandCursor))
        self.Save_Recipe_3.setStyleSheet(u"\n"
"\n"
"QPushButton {\n"
"    border: none;\n"
"background-color: #068043;\n"
"    border-radius: 5px;\n"
"}\n"
"\n"
"QPushButton:hover {\n"
"    background-color: rgba(255, 255, 255, 40);\n"
"}\n"
"\n"
"QPushButton:pressed {\n"
"    background-color: rgba(255, 255, 255, 70);\n"
"}")
        self.Save_Recipe_3.setIcon(icon19)

        self.Motion_Toolbar_3.addWidget(self.Save_Recipe_3)


        self.horizontalLayout_72.addLayout(self.Motion_Toolbar_3)

        self.horizontalSpacer_104 = QSpacerItem(50, 20, QSizePolicy.Policy.Fixed, QSizePolicy.Policy.Minimum)

        self.horizontalLayout_72.addItem(self.horizontalSpacer_104)

        self.horizontalLayout_73 = QHBoxLayout()
        self.horizontalLayout_73.setObjectName(u"horizontalLayout_73")
        self.label_18 = QLabel(self.Station_Page_3)
        self.label_18.setObjectName(u"label_18")
        self.label_18.setMinimumSize(QSize(250, 80))
        self.label_18.setMaximumSize(QSize(250, 80))
        self.label_18.setPixmap(QPixmap(u":/Icons/icons/Stronkin_Germany_LOGO.png"))
        self.label_18.setScaledContents(True)

        self.horizontalLayout_73.addWidget(self.label_18)


        self.horizontalLayout_72.addLayout(self.horizontalLayout_73)


        self.verticalLayout_23.addLayout(self.horizontalLayout_72)


        self.gridLayout_6.addLayout(self.verticalLayout_23, 0, 1, 1, 1)

        self.horizontalSpacer_107 = QSpacerItem(15, 20, QSizePolicy.Policy.Fixed, QSizePolicy.Policy.Minimum)

        self.gridLayout_6.addItem(self.horizontalSpacer_107, 0, 0, 1, 1)

        self.stackedWidget.addWidget(self.Station_Page_3)
        self.Author_Page = QWidget()
        self.Author_Page.setObjectName(u"Author_Page")
        self.gridLayout = QGridLayout(self.Author_Page)
        self.gridLayout.setObjectName(u"gridLayout")
        self.verticalLayout = QVBoxLayout()
        self.verticalLayout.setObjectName(u"verticalLayout")
        self.label_7 = QLabel(self.Author_Page)
        self.label_7.setObjectName(u"label_7")
        self.label_7.setStyleSheet(u"font: 48pt \"Segoe UI\";")
        self.label_7.setAlignment(Qt.AlignmentFlag.AlignCenter)

        self.verticalLayout.addWidget(self.label_7)

        self.horizontalLayout_7 = QHBoxLayout()
        self.horizontalLayout_7.setObjectName(u"horizontalLayout_7")
        self.label_33 = QLabel(self.Author_Page)
        self.label_33.setObjectName(u"label_33")
        self.label_33.setMinimumSize(QSize(360, 100))
        self.label_33.setMaximumSize(QSize(360, 100))
        self.label_33.setPixmap(QPixmap(u":/Icons/icons/Stronkin_Germany_LOGO.png"))
        self.label_33.setScaledContents(True)

        self.horizontalLayout_7.addWidget(self.label_33)


        self.verticalLayout.addLayout(self.horizontalLayout_7)

        self.label_8 = QLabel(self.Author_Page)
        self.label_8.setObjectName(u"label_8")
        self.label_8.setStyleSheet(u"font: 48pt \"Segoe UI\";")
        self.label_8.setAlignment(Qt.AlignmentFlag.AlignCenter)

        self.verticalLayout.addWidget(self.label_8)

        self.horizontalLayout_8 = QHBoxLayout()
        self.horizontalLayout_8.setObjectName(u"horizontalLayout_8")
        self.label_2 = QLabel(self.Author_Page)
        self.label_2.setObjectName(u"label_2")
        self.label_2.setMinimumSize(QSize(150, 150))
        self.label_2.setMaximumSize(QSize(150, 150))
        self.label_2.setPixmap(QPixmap(u":/Icons/icons/Stronkin_Germany_LOGO_Blue.png"))
        self.label_2.setScaledContents(True)

        self.horizontalLayout_8.addWidget(self.label_2)


        self.verticalLayout.addLayout(self.horizontalLayout_8)

        self.label_10 = QLabel(self.Author_Page)
        self.label_10.setObjectName(u"label_10")
        self.label_10.setStyleSheet(u"font: 30pt \"Segoe UI\";")
        self.label_10.setAlignment(Qt.AlignmentFlag.AlignCenter)

        self.verticalLayout.addWidget(self.label_10)

        self.label_9 = QLabel(self.Author_Page)
        self.label_9.setObjectName(u"label_9")
        self.label_9.setStyleSheet(u"font: 30pt \"Segoe UI\";")
        self.label_9.setAlignment(Qt.AlignmentFlag.AlignCenter)

        self.verticalLayout.addWidget(self.label_9)

        self.horizontalLayout_9 = QHBoxLayout()
        self.horizontalLayout_9.setObjectName(u"horizontalLayout_9")
        self.Professional_GIF = QLabel(self.Author_Page)
        self.Professional_GIF.setObjectName(u"Professional_GIF")
        self.Professional_GIF.setPixmap(QPixmap(u":/Icons/icons/hello_world.png"))
        self.Professional_GIF.setAlignment(Qt.AlignmentFlag.AlignCenter)

        self.horizontalLayout_9.addWidget(self.Professional_GIF)


        self.verticalLayout.addLayout(self.horizontalLayout_9)


        self.gridLayout.addLayout(self.verticalLayout, 0, 0, 1, 1)

        self.stackedWidget.addWidget(self.Author_Page)
        self.Home_Page = QWidget()
        self.Home_Page.setObjectName(u"Home_Page")
        self.Home_Page.setEnabled(True)
        self.gridLayout_3 = QGridLayout(self.Home_Page)
        self.gridLayout_3.setObjectName(u"gridLayout_3")
        self.verticalLayout_14 = QVBoxLayout()
        self.verticalLayout_14.setObjectName(u"verticalLayout_14")
        self.horizontalLayout_14 = QHBoxLayout()
        self.horizontalLayout_14.setObjectName(u"horizontalLayout_14")
        self.verticalLayout_7 = QVBoxLayout()
        self.verticalLayout_7.setObjectName(u"verticalLayout_7")
        self.verticalSpacer_12 = QSpacerItem(20, 120, QSizePolicy.Policy.Minimum, QSizePolicy.Policy.Fixed)

        self.verticalLayout_7.addItem(self.verticalSpacer_12)

        self.Station_Name_1 = QLabel(self.Home_Page)
        self.Station_Name_1.setObjectName(u"Station_Name_1")
        sizePolicy3 = QSizePolicy(QSizePolicy.Policy.Ignored, QSizePolicy.Policy.Preferred)
        sizePolicy3.setHorizontalStretch(0)
        sizePolicy3.setVerticalStretch(0)
        sizePolicy3.setHeightForWidth(self.Station_Name_1.sizePolicy().hasHeightForWidth())
        self.Station_Name_1.setSizePolicy(sizePolicy3)
        self.Station_Name_1.setMinimumSize(QSize(70, 0))
        self.Station_Name_1.setMaximumSize(QSize(150, 16777215))
        self.Station_Name_1.setStyleSheet(u"font: 20pt \"Microsoft YaHei UI\";\n"
"color: rgb(239, 239, 202);")
        self.Station_Name_1.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self.Station_Name_1.setWordWrap(True)

        self.verticalLayout_7.addWidget(self.Station_Name_1)

        self.verticalSpacer_8 = QSpacerItem(20, 40, QSizePolicy.Policy.Minimum, QSizePolicy.Policy.Expanding)

        self.verticalLayout_7.addItem(self.verticalSpacer_8)

        self.horizontalSpacer_20 = QSpacerItem(40, 20, QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Minimum)

        self.verticalLayout_7.addItem(self.horizontalSpacer_20)

        self.Run_Time_1 = QLabel(self.Home_Page)
        self.Run_Time_1.setObjectName(u"Run_Time_1")
        sizePolicy3.setHeightForWidth(self.Run_Time_1.sizePolicy().hasHeightForWidth())
        self.Run_Time_1.setSizePolicy(sizePolicy3)
        self.Run_Time_1.setMinimumSize(QSize(70, 0))
        self.Run_Time_1.setMaximumSize(QSize(150, 16777215))
        self.Run_Time_1.setStyleSheet(u"font: 10pt \"Microsoft YaHei UI\";\n"
"color: rgb(167, 220, 224);")
        self.Run_Time_1.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self.Run_Time_1.setWordWrap(True)

        self.verticalLayout_7.addWidget(self.Run_Time_1)

        self.verticalSpacer_14 = QSpacerItem(20, 20, QSizePolicy.Policy.Minimum, QSizePolicy.Policy.Fixed)

        self.verticalLayout_7.addItem(self.verticalSpacer_14)


        self.horizontalLayout_14.addLayout(self.verticalLayout_7)

        self.Plot_Graph_1 = QWidget(self.Home_Page)
        self.Plot_Graph_1.setObjectName(u"Plot_Graph_1")
        self.Plot_Graph_1.setEnabled(True)
        self.Plot_Graph_1.setMinimumSize(QSize(1050, 300))
        self.Plot_Graph_1.setMaximumSize(QSize(1050, 300))
        self.Plot_Graph_1.setStyleSheet(u"background-color: rgb(73, 73, 75);")
        self.Plot_Layout_1 = QVBoxLayout(self.Plot_Graph_1)
        self.Plot_Layout_1.setSpacing(0)
        self.Plot_Layout_1.setObjectName(u"Plot_Layout_1")
        self.Plot_Layout_1.setContentsMargins(0, 0, 0, 0)

        self.horizontalLayout_14.addWidget(self.Plot_Graph_1)

        self.verticalLayout_4 = QVBoxLayout()
        self.verticalLayout_4.setObjectName(u"verticalLayout_4")
        self.verticalSpacer_16 = QSpacerItem(20, 40, QSizePolicy.Policy.Minimum, QSizePolicy.Policy.Expanding)

        self.verticalLayout_4.addItem(self.verticalSpacer_16)

        self.horizontalLayout_13 = QHBoxLayout()
        self.horizontalLayout_13.setObjectName(u"horizontalLayout_13")
        self.horizontalLayout_12 = QHBoxLayout()
        self.horizontalLayout_12.setObjectName(u"horizontalLayout_12")
        self.horizontalSpacer_4 = QSpacerItem(30, 20, QSizePolicy.Policy.Fixed, QSizePolicy.Policy.Minimum)

        self.horizontalLayout_12.addItem(self.horizontalSpacer_4)

        self.Plot_Log_1 = QTextBrowser(self.Home_Page)
        self.Plot_Log_1.setObjectName(u"Plot_Log_1")
        self.Plot_Log_1.setMinimumSize(QSize(500, 0))
        self.Plot_Log_1.setMaximumSize(QSize(600, 16777215))
        self.Plot_Log_1.setStyleSheet(u"QTextBrowser {\n"
"    color: rgb(174, 220, 129);\n"
"    border: none;\n"
"}")

        self.horizontalLayout_12.addWidget(self.Plot_Log_1)


        self.horizontalLayout_13.addLayout(self.horizontalLayout_12)

        self.verticalLayout_5 = QVBoxLayout()
        self.verticalLayout_5.setObjectName(u"verticalLayout_5")
        self.verticalSpacer_9 = QSpacerItem(20, 30, QSizePolicy.Policy.Minimum, QSizePolicy.Policy.Fixed)

        self.verticalLayout_5.addItem(self.verticalSpacer_9)

        self.horizontalLayout_11 = QHBoxLayout()
        self.horizontalLayout_11.setObjectName(u"horizontalLayout_11")
        self.label = QLabel(self.Home_Page)
        self.label.setObjectName(u"label")
        self.label.setMinimumSize(QSize(50, 50))
        self.label.setMaximumSize(QSize(50, 50))
        self.label.setStyleSheet(u"QLabel {\n"
"    background-color: #22C55E;\n"
"    border: none;\n"
"    border-radius: 25px;\n"
"}")

        self.horizontalLayout_11.addWidget(self.label)


        self.verticalLayout_5.addLayout(self.horizontalLayout_11)

        self.horizontalSpacer_19 = QSpacerItem(150, 20, QSizePolicy.Policy.Fixed, QSizePolicy.Policy.Minimum)

        self.verticalLayout_5.addItem(self.horizontalSpacer_19)

        self.verticalSpacer_10 = QSpacerItem(20, 40, QSizePolicy.Policy.Minimum, QSizePolicy.Policy.Expanding)

        self.verticalLayout_5.addItem(self.verticalSpacer_10)

        self.State_And_Result_1 = QLabel(self.Home_Page)
        self.State_And_Result_1.setObjectName(u"State_And_Result_1")
        self.State_And_Result_1.setMaximumSize(QSize(240, 16777215))
        self.State_And_Result_1.setStyleSheet(u"font: 16pt \"Arial\";\n"
"color: rgb(34, 197, 94);\n"
"")
        self.State_And_Result_1.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self.State_And_Result_1.setWordWrap(True)

        self.verticalLayout_5.addWidget(self.State_And_Result_1)

        self.verticalSpacer_11 = QSpacerItem(20, 50, QSizePolicy.Policy.Minimum, QSizePolicy.Policy.Fixed)

        self.verticalLayout_5.addItem(self.verticalSpacer_11)


        self.horizontalLayout_13.addLayout(self.verticalLayout_5)


        self.verticalLayout_4.addLayout(self.horizontalLayout_13)

        self.horizontalLayout_10 = QHBoxLayout()
        self.horizontalLayout_10.setObjectName(u"horizontalLayout_10")
        self.horizontalSpacer_8 = QSpacerItem(50, 20, QSizePolicy.Policy.Fixed, QSizePolicy.Policy.Minimum)

        self.horizontalLayout_10.addItem(self.horizontalSpacer_8)

        self.Start_1 = QPushButton(self.Home_Page)
        self.Start_1.setObjectName(u"Start_1")
        self.Start_1.setMinimumSize(QSize(120, 30))
        self.Start_1.setMaximumSize(QSize(120, 30))
        self.Start_1.setCursor(QCursor(Qt.CursorShape.PointingHandCursor))
        self.Start_1.setStyleSheet(u"\n"
"\n"
"QPushButton {\n"
"    border: none;\n"
"background-color: rgb(101, 147, 74);\n"
"    border-radius: 5px;\n"
"}\n"
"\n"
"QPushButton:hover {\n"
"    background-color: rgba(255, 255, 255, 40);\n"
"}\n"
"\n"
"QPushButton:pressed {\n"
"    background-color: rgba(255, 255, 255, 70);\n"
"}")
        self.Start_1.setIcon(icon15)

        self.horizontalLayout_10.addWidget(self.Start_1)

        self.horizontalSpacer_6 = QSpacerItem(40, 20, QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Minimum)

        self.horizontalLayout_10.addItem(self.horizontalSpacer_6)

        self.Stop_1 = QPushButton(self.Home_Page)
        self.Stop_1.setObjectName(u"Stop_1")
        self.Stop_1.setMinimumSize(QSize(120, 30))
        self.Stop_1.setMaximumSize(QSize(120, 30))
        self.Stop_1.setCursor(QCursor(Qt.CursorShape.PointingHandCursor))
        self.Stop_1.setStyleSheet(u"\n"
"QPushButton {\n"
"    border: none;\n"
"background-color: rgb(209, 72, 79);\n"
"\n"
"    border-radius: 5px;\n"
"}\n"
"\n"
"QPushButton:hover {\n"
"    background-color: rgba(255, 255, 255, 40);\n"
"}\n"
"\n"
"QPushButton:pressed {\n"
"    background-color: rgba(255, 255, 255, 70);\n"
"}")
        self.Stop_1.setIcon(icon17)

        self.horizontalLayout_10.addWidget(self.Stop_1)

        self.horizontalSpacer_7 = QSpacerItem(40, 20, QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Minimum)

        self.horizontalLayout_10.addItem(self.horizontalSpacer_7)

        self.Reset_1 = QPushButton(self.Home_Page)
        self.Reset_1.setObjectName(u"Reset_1")
        self.Reset_1.setMinimumSize(QSize(120, 30))
        self.Reset_1.setMaximumSize(QSize(120, 30))
        self.Reset_1.setCursor(QCursor(Qt.CursorShape.PointingHandCursor))
        self.Reset_1.setStyleSheet(u"\n"
"\n"
"QPushButton {\n"
"    border: none;\n"
"\n"
"background-color: rgb(159, 125, 80);\n"
"\n"
"    border-radius: 5px;\n"
"}\n"
"\n"
"QPushButton:hover {\n"
"    background-color: rgba(255, 255, 255, 40);\n"
"}\n"
"\n"
"QPushButton:pressed {\n"
"    background-color: rgba(255, 255, 255, 70);\n"
"}")
        self.Reset_1.setIcon(icon18)

        self.horizontalLayout_10.addWidget(self.Reset_1)

        self.horizontalSpacer_10 = QSpacerItem(150, 20, QSizePolicy.Policy.Fixed, QSizePolicy.Policy.Minimum)

        self.horizontalLayout_10.addItem(self.horizontalSpacer_10)


        self.verticalLayout_4.addLayout(self.horizontalLayout_10)

        self.verticalSpacer_30 = QSpacerItem(20, 20, QSizePolicy.Policy.Minimum, QSizePolicy.Policy.Fixed)

        self.verticalLayout_4.addItem(self.verticalSpacer_30)


        self.horizontalLayout_14.addLayout(self.verticalLayout_4)


        self.verticalLayout_14.addLayout(self.horizontalLayout_14)

        self.horizontalLayout_15 = QHBoxLayout()
        self.horizontalLayout_15.setObjectName(u"horizontalLayout_15")
        self.verticalLayout_8 = QVBoxLayout()
        self.verticalLayout_8.setObjectName(u"verticalLayout_8")
        self.verticalSpacer_15 = QSpacerItem(20, 120, QSizePolicy.Policy.Minimum, QSizePolicy.Policy.Fixed)

        self.verticalLayout_8.addItem(self.verticalSpacer_15)

        self.Station_Name_2 = QLabel(self.Home_Page)
        self.Station_Name_2.setObjectName(u"Station_Name_2")
        sizePolicy3.setHeightForWidth(self.Station_Name_2.sizePolicy().hasHeightForWidth())
        self.Station_Name_2.setSizePolicy(sizePolicy3)
        self.Station_Name_2.setMinimumSize(QSize(70, 0))
        self.Station_Name_2.setMaximumSize(QSize(150, 16777215))
        self.Station_Name_2.setStyleSheet(u"font: 20pt \"Microsoft YaHei UI\";\n"
"color: rgb(239, 239, 202);")
        self.Station_Name_2.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self.Station_Name_2.setWordWrap(True)

        self.verticalLayout_8.addWidget(self.Station_Name_2)

        self.verticalSpacer_17 = QSpacerItem(20, 40, QSizePolicy.Policy.Minimum, QSizePolicy.Policy.Expanding)

        self.verticalLayout_8.addItem(self.verticalSpacer_17)

        self.horizontalSpacer_21 = QSpacerItem(40, 20, QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Minimum)

        self.verticalLayout_8.addItem(self.horizontalSpacer_21)

        self.Run_Time_2 = QLabel(self.Home_Page)
        self.Run_Time_2.setObjectName(u"Run_Time_2")
        sizePolicy3.setHeightForWidth(self.Run_Time_2.sizePolicy().hasHeightForWidth())
        self.Run_Time_2.setSizePolicy(sizePolicy3)
        self.Run_Time_2.setMinimumSize(QSize(70, 0))
        self.Run_Time_2.setMaximumSize(QSize(150, 16777215))
        self.Run_Time_2.setStyleSheet(u"font: 10pt \"Microsoft YaHei UI\";\n"
"color: rgb(167, 220, 224);")
        self.Run_Time_2.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self.Run_Time_2.setWordWrap(True)

        self.verticalLayout_8.addWidget(self.Run_Time_2)

        self.verticalSpacer_18 = QSpacerItem(20, 20, QSizePolicy.Policy.Minimum, QSizePolicy.Policy.Fixed)

        self.verticalLayout_8.addItem(self.verticalSpacer_18)


        self.horizontalLayout_15.addLayout(self.verticalLayout_8)

        self.Plot_Graph_2 = QWidget(self.Home_Page)
        self.Plot_Graph_2.setObjectName(u"Plot_Graph_2")
        self.Plot_Graph_2.setEnabled(True)
        self.Plot_Graph_2.setMinimumSize(QSize(1050, 300))
        self.Plot_Graph_2.setMaximumSize(QSize(1050, 300))
        self.Plot_Graph_2.setStyleSheet(u"background-color: rgb(73, 73, 75);")
        self.Plot_Layout_2 = QVBoxLayout(self.Plot_Graph_2)
        self.Plot_Layout_2.setSpacing(0)
        self.Plot_Layout_2.setObjectName(u"Plot_Layout_2")
        self.Plot_Layout_2.setContentsMargins(0, 0, 0, 0)

        self.horizontalLayout_15.addWidget(self.Plot_Graph_2)

        self.verticalLayout_9 = QVBoxLayout()
        self.verticalLayout_9.setObjectName(u"verticalLayout_9")
        self.verticalSpacer_19 = QSpacerItem(20, 40, QSizePolicy.Policy.Minimum, QSizePolicy.Policy.Expanding)

        self.verticalLayout_9.addItem(self.verticalSpacer_19)

        self.horizontalLayout_16 = QHBoxLayout()
        self.horizontalLayout_16.setObjectName(u"horizontalLayout_16")
        self.horizontalLayout_17 = QHBoxLayout()
        self.horizontalLayout_17.setObjectName(u"horizontalLayout_17")
        self.horizontalSpacer_5 = QSpacerItem(30, 20, QSizePolicy.Policy.Fixed, QSizePolicy.Policy.Minimum)

        self.horizontalLayout_17.addItem(self.horizontalSpacer_5)

        self.Plot_Log_2 = QTextBrowser(self.Home_Page)
        self.Plot_Log_2.setObjectName(u"Plot_Log_2")
        self.Plot_Log_2.setMinimumSize(QSize(500, 0))
        self.Plot_Log_2.setMaximumSize(QSize(600, 16777215))
        self.Plot_Log_2.setStyleSheet(u"QTextBrowser {\n"
"    color: rgb(174, 220, 129);\n"
"    border: none;\n"
"}")

        self.horizontalLayout_17.addWidget(self.Plot_Log_2)


        self.horizontalLayout_16.addLayout(self.horizontalLayout_17)

        self.verticalLayout_10 = QVBoxLayout()
        self.verticalLayout_10.setObjectName(u"verticalLayout_10")
        self.verticalSpacer_20 = QSpacerItem(20, 30, QSizePolicy.Policy.Minimum, QSizePolicy.Policy.Fixed)

        self.verticalLayout_10.addItem(self.verticalSpacer_20)

        self.horizontalLayout_18 = QHBoxLayout()
        self.horizontalLayout_18.setObjectName(u"horizontalLayout_18")
        self.label_3 = QLabel(self.Home_Page)
        self.label_3.setObjectName(u"label_3")
        self.label_3.setMinimumSize(QSize(50, 50))
        self.label_3.setMaximumSize(QSize(50, 50))
        self.label_3.setStyleSheet(u"QLabel {\n"
"    background-color: #22C55E;\n"
"    border: none;\n"
"    border-radius: 25px;\n"
"}")

        self.horizontalLayout_18.addWidget(self.label_3)


        self.verticalLayout_10.addLayout(self.horizontalLayout_18)

        self.horizontalSpacer_22 = QSpacerItem(150, 20, QSizePolicy.Policy.Fixed, QSizePolicy.Policy.Minimum)

        self.verticalLayout_10.addItem(self.horizontalSpacer_22)

        self.verticalSpacer_21 = QSpacerItem(20, 40, QSizePolicy.Policy.Minimum, QSizePolicy.Policy.Expanding)

        self.verticalLayout_10.addItem(self.verticalSpacer_21)

        self.State_And_Result_2 = QLabel(self.Home_Page)
        self.State_And_Result_2.setObjectName(u"State_And_Result_2")
        self.State_And_Result_2.setMaximumSize(QSize(240, 16777215))
        self.State_And_Result_2.setStyleSheet(u"font: 16pt \"Arial\";\n"
"color: rgb(34, 197, 94);\n"
"")
        self.State_And_Result_2.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self.State_And_Result_2.setWordWrap(True)

        self.verticalLayout_10.addWidget(self.State_And_Result_2)

        self.verticalSpacer_22 = QSpacerItem(20, 50, QSizePolicy.Policy.Minimum, QSizePolicy.Policy.Fixed)

        self.verticalLayout_10.addItem(self.verticalSpacer_22)


        self.horizontalLayout_16.addLayout(self.verticalLayout_10)


        self.verticalLayout_9.addLayout(self.horizontalLayout_16)

        self.horizontalLayout_19 = QHBoxLayout()
        self.horizontalLayout_19.setObjectName(u"horizontalLayout_19")
        self.horizontalSpacer_9 = QSpacerItem(50, 20, QSizePolicy.Policy.Fixed, QSizePolicy.Policy.Minimum)

        self.horizontalLayout_19.addItem(self.horizontalSpacer_9)

        self.Start_2 = QPushButton(self.Home_Page)
        self.Start_2.setObjectName(u"Start_2")
        self.Start_2.setMinimumSize(QSize(120, 30))
        self.Start_2.setMaximumSize(QSize(120, 30))
        self.Start_2.setCursor(QCursor(Qt.CursorShape.PointingHandCursor))
        self.Start_2.setStyleSheet(u"\n"
"QPushButton {\n"
"    border: none;\n"
"background-color: rgb(101, 147, 74);\n"
"    border-radius: 5px;\n"
"}\n"
"\n"
"QPushButton:hover {\n"
"    background-color: rgba(255, 255, 255, 40);\n"
"}\n"
"\n"
"QPushButton:pressed {\n"
"    background-color: rgba(255, 255, 255, 70);\n"
"}")
        self.Start_2.setIcon(icon15)

        self.horizontalLayout_19.addWidget(self.Start_2)

        self.horizontalSpacer_11 = QSpacerItem(40, 20, QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Minimum)

        self.horizontalLayout_19.addItem(self.horizontalSpacer_11)

        self.Stop_2 = QPushButton(self.Home_Page)
        self.Stop_2.setObjectName(u"Stop_2")
        self.Stop_2.setMinimumSize(QSize(120, 30))
        self.Stop_2.setMaximumSize(QSize(120, 30))
        self.Stop_2.setCursor(QCursor(Qt.CursorShape.PointingHandCursor))
        self.Stop_2.setStyleSheet(u"\n"
"QPushButton {\n"
"    border: none;\n"
"background-color: rgb(209, 72, 79);\n"
"\n"
"    border-radius: 5px;\n"
"}\n"
"\n"
"QPushButton:hover {\n"
"    background-color: rgba(255, 255, 255, 40);\n"
"}\n"
"\n"
"QPushButton:pressed {\n"
"    background-color: rgba(255, 255, 255, 70);\n"
"}")
        self.Stop_2.setIcon(icon17)

        self.horizontalLayout_19.addWidget(self.Stop_2)

        self.horizontalSpacer_12 = QSpacerItem(40, 20, QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Minimum)

        self.horizontalLayout_19.addItem(self.horizontalSpacer_12)

        self.Reset_2 = QPushButton(self.Home_Page)
        self.Reset_2.setObjectName(u"Reset_2")
        self.Reset_2.setMinimumSize(QSize(120, 30))
        self.Reset_2.setMaximumSize(QSize(120, 30))
        self.Reset_2.setCursor(QCursor(Qt.CursorShape.PointingHandCursor))
        self.Reset_2.setStyleSheet(u"QPushButton {\n"
"    border: none;\n"
"\n"
"background-color: rgb(159, 125, 80);\n"
"\n"
"    border-radius: 5px;\n"
"}\n"
"\n"
"QPushButton:hover {\n"
"    background-color: rgba(255, 255, 255, 40);\n"
"}\n"
"\n"
"QPushButton:pressed {\n"
"    background-color: rgba(255, 255, 255, 70);\n"
"}")
        self.Reset_2.setIcon(icon18)

        self.horizontalLayout_19.addWidget(self.Reset_2)

        self.horizontalSpacer_13 = QSpacerItem(150, 20, QSizePolicy.Policy.Fixed, QSizePolicy.Policy.Minimum)

        self.horizontalLayout_19.addItem(self.horizontalSpacer_13)


        self.verticalLayout_9.addLayout(self.horizontalLayout_19)

        self.verticalSpacer_31 = QSpacerItem(20, 20, QSizePolicy.Policy.Minimum, QSizePolicy.Policy.Fixed)

        self.verticalLayout_9.addItem(self.verticalSpacer_31)


        self.horizontalLayout_15.addLayout(self.verticalLayout_9)


        self.verticalLayout_14.addLayout(self.horizontalLayout_15)

        self.horizontalLayout_20 = QHBoxLayout()
        self.horizontalLayout_20.setObjectName(u"horizontalLayout_20")
        self.verticalLayout_11 = QVBoxLayout()
        self.verticalLayout_11.setObjectName(u"verticalLayout_11")
        self.verticalSpacer_23 = QSpacerItem(20, 120, QSizePolicy.Policy.Minimum, QSizePolicy.Policy.Fixed)

        self.verticalLayout_11.addItem(self.verticalSpacer_23)

        self.Station_Name_3 = QLabel(self.Home_Page)
        self.Station_Name_3.setObjectName(u"Station_Name_3")
        sizePolicy3.setHeightForWidth(self.Station_Name_3.sizePolicy().hasHeightForWidth())
        self.Station_Name_3.setSizePolicy(sizePolicy3)
        self.Station_Name_3.setMinimumSize(QSize(70, 0))
        self.Station_Name_3.setMaximumSize(QSize(150, 16777215))
        self.Station_Name_3.setStyleSheet(u"font: 20pt \"Microsoft YaHei UI\";\n"
"color: rgb(239, 239, 202);")
        self.Station_Name_3.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self.Station_Name_3.setWordWrap(True)

        self.verticalLayout_11.addWidget(self.Station_Name_3)

        self.verticalSpacer_24 = QSpacerItem(20, 40, QSizePolicy.Policy.Minimum, QSizePolicy.Policy.Expanding)

        self.verticalLayout_11.addItem(self.verticalSpacer_24)

        self.horizontalSpacer_23 = QSpacerItem(40, 20, QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Minimum)

        self.verticalLayout_11.addItem(self.horizontalSpacer_23)

        self.Run_Time_3 = QLabel(self.Home_Page)
        self.Run_Time_3.setObjectName(u"Run_Time_3")
        sizePolicy3.setHeightForWidth(self.Run_Time_3.sizePolicy().hasHeightForWidth())
        self.Run_Time_3.setSizePolicy(sizePolicy3)
        self.Run_Time_3.setMinimumSize(QSize(70, 0))
        self.Run_Time_3.setMaximumSize(QSize(150, 16777215))
        self.Run_Time_3.setStyleSheet(u"font: 10pt \"Microsoft YaHei UI\";\n"
"color: rgb(167, 220, 224);")
        self.Run_Time_3.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self.Run_Time_3.setWordWrap(True)

        self.verticalLayout_11.addWidget(self.Run_Time_3)

        self.verticalSpacer_25 = QSpacerItem(20, 20, QSizePolicy.Policy.Minimum, QSizePolicy.Policy.Fixed)

        self.verticalLayout_11.addItem(self.verticalSpacer_25)


        self.horizontalLayout_20.addLayout(self.verticalLayout_11)

        self.Plot_Graph_3 = QWidget(self.Home_Page)
        self.Plot_Graph_3.setObjectName(u"Plot_Graph_3")
        self.Plot_Graph_3.setEnabled(True)
        self.Plot_Graph_3.setMinimumSize(QSize(1050, 300))
        self.Plot_Graph_3.setMaximumSize(QSize(1050, 300))
        self.Plot_Graph_3.setStyleSheet(u"background-color: rgb(73, 73, 75);")
        self.Plot_Layout_3 = QVBoxLayout(self.Plot_Graph_3)
        self.Plot_Layout_3.setSpacing(0)
        self.Plot_Layout_3.setObjectName(u"Plot_Layout_3")
        self.Plot_Layout_3.setContentsMargins(0, 0, 0, 0)

        self.horizontalLayout_20.addWidget(self.Plot_Graph_3)

        self.verticalLayout_12 = QVBoxLayout()
        self.verticalLayout_12.setObjectName(u"verticalLayout_12")
        self.verticalSpacer_26 = QSpacerItem(20, 40, QSizePolicy.Policy.Minimum, QSizePolicy.Policy.Expanding)

        self.verticalLayout_12.addItem(self.verticalSpacer_26)

        self.horizontalLayout_21 = QHBoxLayout()
        self.horizontalLayout_21.setObjectName(u"horizontalLayout_21")
        self.horizontalLayout_22 = QHBoxLayout()
        self.horizontalLayout_22.setObjectName(u"horizontalLayout_22")
        self.horizontalSpacer_14 = QSpacerItem(30, 20, QSizePolicy.Policy.Fixed, QSizePolicy.Policy.Minimum)

        self.horizontalLayout_22.addItem(self.horizontalSpacer_14)

        self.Plot_Log_3 = QTextBrowser(self.Home_Page)
        self.Plot_Log_3.setObjectName(u"Plot_Log_3")
        self.Plot_Log_3.setMinimumSize(QSize(500, 0))
        self.Plot_Log_3.setMaximumSize(QSize(600, 16777215))
        self.Plot_Log_3.setStyleSheet(u"QTextBrowser {\n"
"    color: rgb(174, 220, 129);\n"
"    border: none;\n"
"}")

        self.horizontalLayout_22.addWidget(self.Plot_Log_3)


        self.horizontalLayout_21.addLayout(self.horizontalLayout_22)

        self.verticalLayout_13 = QVBoxLayout()
        self.verticalLayout_13.setObjectName(u"verticalLayout_13")
        self.verticalSpacer_27 = QSpacerItem(20, 30, QSizePolicy.Policy.Minimum, QSizePolicy.Policy.Fixed)

        self.verticalLayout_13.addItem(self.verticalSpacer_27)

        self.horizontalLayout_24 = QHBoxLayout()
        self.horizontalLayout_24.setObjectName(u"horizontalLayout_24")
        self.label_4 = QLabel(self.Home_Page)
        self.label_4.setObjectName(u"label_4")
        self.label_4.setMinimumSize(QSize(50, 50))
        self.label_4.setMaximumSize(QSize(50, 50))
        self.label_4.setStyleSheet(u"QLabel {\n"
"    background-color: #22C55E;\n"
"    border: none;\n"
"    border-radius: 25px;\n"
"}")

        self.horizontalLayout_24.addWidget(self.label_4)


        self.verticalLayout_13.addLayout(self.horizontalLayout_24)

        self.horizontalSpacer_24 = QSpacerItem(150, 20, QSizePolicy.Policy.Fixed, QSizePolicy.Policy.Minimum)

        self.verticalLayout_13.addItem(self.horizontalSpacer_24)

        self.verticalSpacer_28 = QSpacerItem(20, 40, QSizePolicy.Policy.Minimum, QSizePolicy.Policy.Expanding)

        self.verticalLayout_13.addItem(self.verticalSpacer_28)

        self.State_And_Result_3 = QLabel(self.Home_Page)
        self.State_And_Result_3.setObjectName(u"State_And_Result_3")
        self.State_And_Result_3.setMaximumSize(QSize(240, 16777215))
        self.State_And_Result_3.setStyleSheet(u"font: 16pt \"Arial\";\n"
"color: rgb(34, 197, 94);\n"
"")
        self.State_And_Result_3.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self.State_And_Result_3.setWordWrap(True)

        self.verticalLayout_13.addWidget(self.State_And_Result_3)

        self.verticalSpacer_29 = QSpacerItem(20, 50, QSizePolicy.Policy.Minimum, QSizePolicy.Policy.Fixed)

        self.verticalLayout_13.addItem(self.verticalSpacer_29)


        self.horizontalLayout_21.addLayout(self.verticalLayout_13)


        self.verticalLayout_12.addLayout(self.horizontalLayout_21)

        self.horizontalLayout_25 = QHBoxLayout()
        self.horizontalLayout_25.setObjectName(u"horizontalLayout_25")
        self.horizontalSpacer_15 = QSpacerItem(50, 20, QSizePolicy.Policy.Fixed, QSizePolicy.Policy.Minimum)

        self.horizontalLayout_25.addItem(self.horizontalSpacer_15)

        self.Start_3 = QPushButton(self.Home_Page)
        self.Start_3.setObjectName(u"Start_3")
        self.Start_3.setMinimumSize(QSize(120, 30))
        self.Start_3.setMaximumSize(QSize(120, 30))
        self.Start_3.setCursor(QCursor(Qt.CursorShape.PointingHandCursor))
        self.Start_3.setStyleSheet(u"\n"
"QPushButton {\n"
"    border: none;\n"
"background-color: rgb(101, 147, 74);\n"
"    border-radius: 5px;\n"
"}\n"
"\n"
"QPushButton:hover {\n"
"    background-color: rgba(255, 255, 255, 40);\n"
"}\n"
"\n"
"QPushButton:pressed {\n"
"    background-color: rgba(255, 255, 255, 70);\n"
"}")
        self.Start_3.setIcon(icon15)

        self.horizontalLayout_25.addWidget(self.Start_3)

        self.horizontalSpacer_16 = QSpacerItem(40, 20, QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Minimum)

        self.horizontalLayout_25.addItem(self.horizontalSpacer_16)

        self.Stop_3 = QPushButton(self.Home_Page)
        self.Stop_3.setObjectName(u"Stop_3")
        self.Stop_3.setMinimumSize(QSize(120, 30))
        self.Stop_3.setMaximumSize(QSize(120, 30))
        self.Stop_3.setCursor(QCursor(Qt.CursorShape.PointingHandCursor))
        self.Stop_3.setStyleSheet(u"\n"
"QPushButton {\n"
"    border: none;\n"
"background-color: rgb(209, 72, 79);\n"
"\n"
"    border-radius: 5px;\n"
"}\n"
"\n"
"QPushButton:hover {\n"
"    background-color: rgba(255, 255, 255, 40);\n"
"}\n"
"\n"
"QPushButton:pressed {\n"
"    background-color: rgba(255, 255, 255, 70);\n"
"}")
        self.Stop_3.setIcon(icon17)

        self.horizontalLayout_25.addWidget(self.Stop_3)

        self.horizontalSpacer_17 = QSpacerItem(40, 20, QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Minimum)

        self.horizontalLayout_25.addItem(self.horizontalSpacer_17)

        self.Reset_3 = QPushButton(self.Home_Page)
        self.Reset_3.setObjectName(u"Reset_3")
        self.Reset_3.setMinimumSize(QSize(120, 30))
        self.Reset_3.setMaximumSize(QSize(120, 30))
        self.Reset_3.setCursor(QCursor(Qt.CursorShape.PointingHandCursor))
        self.Reset_3.setStyleSheet(u"QPushButton {\n"
"    border: none;\n"
"\n"
"background-color: rgb(159, 125, 80);\n"
"\n"
"    border-radius: 5px;\n"
"}\n"
"\n"
"QPushButton:hover {\n"
"    background-color: rgba(255, 255, 255, 40);\n"
"}\n"
"\n"
"QPushButton:pressed {\n"
"    background-color: rgba(255, 255, 255, 70);\n"
"}")
        self.Reset_3.setIcon(icon18)

        self.horizontalLayout_25.addWidget(self.Reset_3)

        self.horizontalSpacer_18 = QSpacerItem(150, 20, QSizePolicy.Policy.Fixed, QSizePolicy.Policy.Minimum)

        self.horizontalLayout_25.addItem(self.horizontalSpacer_18)


        self.verticalLayout_12.addLayout(self.horizontalLayout_25)

        self.verticalSpacer_32 = QSpacerItem(20, 20, QSizePolicy.Policy.Minimum, QSizePolicy.Policy.Fixed)

        self.verticalLayout_12.addItem(self.verticalSpacer_32)


        self.horizontalLayout_20.addLayout(self.verticalLayout_12)


        self.verticalLayout_14.addLayout(self.horizontalLayout_20)


        self.gridLayout_3.addLayout(self.verticalLayout_14, 0, 0, 1, 1)

        self.stackedWidget.addWidget(self.Home_Page)

        self.horizontalLayout_23.addWidget(self.stackedWidget)


        self.horizontalLayout_4.addWidget(self.pagesContainer)


        self.verticalLayout_6.addWidget(self.content)

        self.bottomBar = QFrame(self.contentBottom)
        self.bottomBar.setObjectName(u"bottomBar")
        self.bottomBar.setMinimumSize(QSize(0, 22))
        self.bottomBar.setMaximumSize(QSize(16777215, 22))
        self.bottomBar.setFrameShape(QFrame.Shape.NoFrame)
        self.bottomBar.setFrameShadow(QFrame.Shadow.Raised)
        self.horizontalLayout_5 = QHBoxLayout(self.bottomBar)
        self.horizontalLayout_5.setSpacing(0)
        self.horizontalLayout_5.setObjectName(u"horizontalLayout_5")
        self.horizontalLayout_5.setContentsMargins(0, 0, 0, 0)
        self.horizontalSpacer = QSpacerItem(40, 20, QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Minimum)

        self.horizontalLayout_5.addItem(self.horizontalSpacer)

        self.creditsLabel = QLabel(self.bottomBar)
        self.creditsLabel.setObjectName(u"creditsLabel")
        self.creditsLabel.setMaximumSize(QSize(16777215, 16))
        font7 = QFont()
        font7.setFamilies([u"Segoe UI"])
        font7.setBold(False)
        font7.setItalic(False)
        self.creditsLabel.setFont(font7)
        self.creditsLabel.setAlignment(Qt.AlignmentFlag.AlignLeading|Qt.AlignmentFlag.AlignLeft|Qt.AlignmentFlag.AlignVCenter)

        self.horizontalLayout_5.addWidget(self.creditsLabel)

        self.horizontalSpacer_2 = QSpacerItem(50, 20, QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Minimum)

        self.horizontalLayout_5.addItem(self.horizontalSpacer_2)

        self.version = QLabel(self.bottomBar)
        self.version.setObjectName(u"version")
        self.version.setAlignment(Qt.AlignmentFlag.AlignRight|Qt.AlignmentFlag.AlignTrailing|Qt.AlignmentFlag.AlignVCenter)

        self.horizontalLayout_5.addWidget(self.version)

        self.Activate_Button = QPushButton(self.bottomBar)
        self.Activate_Button.setObjectName(u"Activate_Button")
        self.Activate_Button.setMinimumSize(QSize(70, 0))
        self.Activate_Button.setMaximumSize(QSize(70, 16777215))
        self.Activate_Button.setCursor(QCursor(Qt.CursorShape.PointingHandCursor))
        self.Activate_Button.setStyleSheet(u"border: none;           \n"
"background-color:  #2C313A;  \n"
"color: rgb(113, 126, 149); \n"
"font: 8pt \"Segoe UI\";")

        self.horizontalLayout_5.addWidget(self.Activate_Button)


        self.verticalLayout_6.addWidget(self.bottomBar)


        self.verticalLayout_2.addWidget(self.contentBottom)


        self.appLayout.addWidget(self.contentBox)


        self.gridLayout_2.addWidget(self.bgApp, 0, 0, 1, 1)

        Torque_Measure_Main_UI.setCentralWidget(self.styleSheet)

        self.retranslateUi(Torque_Measure_Main_UI)

        self.stackedWidget.setCurrentIndex(2)


        QMetaObject.connectSlotsByName(Torque_Measure_Main_UI)
    # setupUi

    def retranslateUi(self, Torque_Measure_Main_UI):
        Torque_Measure_Main_UI.setWindowTitle(QCoreApplication.translate("Torque_Measure_Main_UI", u"MainWindow", None))
        self.label_44.setText("")
#if QT_CONFIG(tooltip)
        self.Button_Home.setToolTip(QCoreApplication.translate("Torque_Measure_Main_UI", u"Home Page", None))
#endif // QT_CONFIG(tooltip)
        self.Button_Home.setText("")
#if QT_CONFIG(tooltip)
        self.Button_Workstation_1.setToolTip(QCoreApplication.translate("Torque_Measure_Main_UI", u"\u6d4b\u529b\u6d41\u7a0b\u914d\u7f6e", None))
#endif // QT_CONFIG(tooltip)
        self.Button_Workstation_1.setText("")
#if QT_CONFIG(tooltip)
        self.Button_Workstation_2.setToolTip(QCoreApplication.translate("Torque_Measure_Main_UI", u"\u6d4b\u529b\u6d41\u7a0b\u914d\u7f6e", None))
#endif // QT_CONFIG(tooltip)
        self.Button_Workstation_2.setText("")
#if QT_CONFIG(tooltip)
        self.Button_Workstation_3.setToolTip(QCoreApplication.translate("Torque_Measure_Main_UI", u"\u6d4b\u529b\u6d41\u7a0b\u914d\u7f6e", None))
#endif // QT_CONFIG(tooltip)
        self.Button_Workstation_3.setText("")
#if QT_CONFIG(tooltip)
        self.Button_Theme.setToolTip(QCoreApplication.translate("Torque_Measure_Main_UI", u"\u754c\u9762\u914d\u8272\u7531 Qt Designer \u5b9a\u4e49", None))
#endif // QT_CONFIG(tooltip)
        self.Button_Theme.setText("")
#if QT_CONFIG(tooltip)
        self.Button_Author_Info.setToolTip(QCoreApplication.translate("Torque_Measure_Main_UI", u"Developers", None))
#endif // QT_CONFIG(tooltip)
        self.Button_Author_Info.setText("")
        self.titleRightInfo.setText(QCoreApplication.translate("Torque_Measure_Main_UI", u"<html><head/><body><p><span style=\" font-size:16pt; color:#e3e6c3;\">Three_Station_Torque_System</span></p></body></html>", None))
#if QT_CONFIG(tooltip)
        self.Button_Minimize.setToolTip(QCoreApplication.translate("Torque_Measure_Main_UI", u"Minimize", None))
#endif // QT_CONFIG(tooltip)
        self.Button_Minimize.setText("")
#if QT_CONFIG(tooltip)
        self.Button_Maximize.setToolTip(QCoreApplication.translate("Torque_Measure_Main_UI", u"Maximize", None))
#endif // QT_CONFIG(tooltip)
        self.Button_Maximize.setText("")
#if QT_CONFIG(tooltip)
        self.Button_Close.setToolTip(QCoreApplication.translate("Torque_Measure_Main_UI", u"Close", None))
#endif // QT_CONFIG(tooltip)
        self.Button_Close.setText("")
        self.Settings_Title_1.setText(QCoreApplication.translate("Torque_Measure_Main_UI", u"\u5de5\u4f4d 1 \u00b7 \u6d4b\u529b\u6d41\u7a0b\u914d\u7f6e", None))
        self.Add_Step_1.setText(QCoreApplication.translate("Torque_Measure_Main_UI", u"  \u6dfb\u52a0", None))
        self.Duplicate_Step_1.setText(QCoreApplication.translate("Torque_Measure_Main_UI", u"   \u590d\u5236", None))
        self.Delete_Step_1.setText(QCoreApplication.translate("Torque_Measure_Main_UI", u"   \u5220\u9664", None))
        self.Move_Up_1.setText(QCoreApplication.translate("Torque_Measure_Main_UI", u"   \u4e0a\u79fb", None))
        self.Move_Down_1.setText(QCoreApplication.translate("Torque_Measure_Main_UI", u"   \u4e0b\u79fb", None))
        self.Export_Recipe_1.setText(QCoreApplication.translate("Torque_Measure_Main_UI", u"   \u5bfc\u51fa", None))
        self.Import_Recipe_1.setText(QCoreApplication.translate("Torque_Measure_Main_UI", u"   \u5bfc\u5165", None))
        ___qtablewidgetitem = self.Recipe_Table_1.horizontalHeaderItem(0)
        ___qtablewidgetitem.setText(QCoreApplication.translate("Torque_Measure_Main_UI", u"\u6b65\u9aa4", None))
        ___qtablewidgetitem1 = self.Recipe_Table_1.horizontalHeaderItem(1)
        ___qtablewidgetitem1.setText(QCoreApplication.translate("Torque_Measure_Main_UI", u"\u52a8\u4f5c", None))
        ___qtablewidgetitem2 = self.Recipe_Table_1.horizontalHeaderItem(2)
        ___qtablewidgetitem2.setText(QCoreApplication.translate("Torque_Measure_Main_UI", u"\u76ee\u6807\u4f4d\u7f6e", None))
        ___qtablewidgetitem3 = self.Recipe_Table_1.horizontalHeaderItem(3)
        ___qtablewidgetitem3.setText(QCoreApplication.translate("Torque_Measure_Main_UI", u"\u901f\u5ea6", None))
        ___qtablewidgetitem4 = self.Recipe_Table_1.horizontalHeaderItem(4)
        ___qtablewidgetitem4.setText(QCoreApplication.translate("Torque_Measure_Main_UI", u"\u7b49\u5f85/\u91c7\u6837", None))
        ___qtablewidgetitem5 = self.Recipe_Table_1.horizontalHeaderItem(5)
        ___qtablewidgetitem5.setText(QCoreApplication.translate("Torque_Measure_Main_UI", u"\u91c7\u96c6\u529b\u503c", None))
        ___qtablewidgetitem6 = self.Recipe_Table_1.horizontalHeaderItem(6)
        ___qtablewidgetitem6.setText(QCoreApplication.translate("Torque_Measure_Main_UI", u"\u5b8c\u6210\u6761\u4ef6", None))
        ___qtablewidgetitem7 = self.Recipe_Table_1.horizontalHeaderItem(7)
        ___qtablewidgetitem7.setText(QCoreApplication.translate("Torque_Measure_Main_UI", u"\u5907\u6ce8", None))

        __sortingEnabled = self.Recipe_Table_1.isSortingEnabled()
        self.Recipe_Table_1.setSortingEnabled(False)
        self.Recipe_Table_1.setSortingEnabled(__sortingEnabled)

#if QT_CONFIG(tooltip)
        self.Calibration_Open_1.setToolTip(QCoreApplication.translate("Torque_Measure_Main_UI", u"Z \u8f74\u5148\u79fb\u52a8\u5230 -2400\uff0c\u5230\u4f4d\u540e\u6253\u5f00\u6240\u9009\u53d8\u9001\u5668\u7684\u5206\u6b65\u6807\u5b9a\u7a97\u53e3", None))
#endif // QT_CONFIG(tooltip)
        self.Calibration_Open_1.setText(QCoreApplication.translate("Torque_Measure_Main_UI", u"   \u6807\u5b9a", None))
#if QT_CONFIG(tooltip)
        self.Run_Time_Label_1.setToolTip(QCoreApplication.translate("Torque_Measure_Main_UI", u"\u81ea\u52a8\u6d4b\u529b\u5f00\u59cb\u540e\u8ba1\u65f6\uff1b45 \u79d2\u672a\u8fde\u7eed\u4e94\u7ec4\u8fbe\u6807\u5219\u6807\u8bb0\u96f6\u4ef6\u5f02\u5e38\uff0c\u786e\u8ba4\u505c\u6b62\u540e\u7ee7\u7eed\u540e\u7eed\u6b65\u9aa4\u3002\u8303\u56f4\u968f\u6267\u884c\u6b65\u9aa4\u4e00\u8d77\u4fdd\u5b58\u3002", None))
#endif // QT_CONFIG(tooltip)
        self.Run_Time_Label_1.setText(QCoreApplication.translate("Torque_Measure_Main_UI", u"\u6d4b\u529b\u8ba1\u65f6\uff1a0.0 / 45 s", None))
        self.Current_F_1.setText(QCoreApplication.translate("Torque_Measure_Main_UI", u"\u5f53\u524d\u529b\u503c\uff1a-- kgf.cm", None))
        self.label_12.setText(QCoreApplication.translate("Torque_Measure_Main_UI", u"\u6b65\u9aa4\u53c2\u6570", None))
        self.Step_Action_Label_1.setText(QCoreApplication.translate("Torque_Measure_Main_UI", u"\u52a8\u4f5c", None))
        self.Step_Action_1.setItemText(0, QCoreApplication.translate("Torque_Measure_Main_UI", u"Z \u8f74\u5347\u964d", None))
        self.Step_Action_1.setItemText(1, QCoreApplication.translate("Torque_Measure_Main_UI", u"\u87ba\u6bcd\u8f74\u65cb\u8f6c", None))
        self.Step_Action_1.setItemText(2, QCoreApplication.translate("Torque_Measure_Main_UI", u"\u6d4b\u529b\u8f74\u65cb\u8f6c", None))
        self.Step_Action_1.setItemText(3, QCoreApplication.translate("Torque_Measure_Main_UI", u"\u53cc\u8f74\u540c\u6b65\u65cb\u8f6c", None))
        self.Step_Action_1.setItemText(4, QCoreApplication.translate("Torque_Measure_Main_UI", u"\u81ea\u52a8\u6d4b\u529b\u62e7\u87ba\u4e1d", None))

        self.Step_Target_Label_1.setText(QCoreApplication.translate("Torque_Measure_Main_UI", u"\u76ee\u6807\u4f4d\u7f6e", None))
        self.Step_Speed_Label_1.setText(QCoreApplication.translate("Torque_Measure_Main_UI", u"\u5b9a\u4f4d\u901f\u5ea6", None))
        self.Step_Completion_Label_1.setText(QCoreApplication.translate("Torque_Measure_Main_UI", u"\u5b8c\u6210\u6761\u4ef6", None))
        self.Step_Completion_1.setItemText(0, QCoreApplication.translate("Torque_Measure_Main_UI", u"\u5230\u4f4d\u5373\u5b8c\u6210", None))
        self.Step_Completion_1.setItemText(1, QCoreApplication.translate("Torque_Measure_Main_UI", u"\u5230\u4f4d\u540e\u7b49\u5f85", None))

#if QT_CONFIG(tooltip)
        self.Step_Completion_1.setToolTip(QCoreApplication.translate("Torque_Measure_Main_UI", u"\u5230\u4f4d\u5373\u5b8c\u6210\uff1aPLC \u786e\u8ba4\u5230\u4f4d\u540e\u7ed3\u675f\u672c\u6b65\uff1b\u5230\u4f4d\u540e\u7b49\u5f85\uff1a\u5230\u4f4d\u540e\u518d\u7b49\u5f85\u6307\u5b9a\u65f6\u95f4\u3002", None))
#endif // QT_CONFIG(tooltip)
        self.Step_Field_Label_4_1.setText(QCoreApplication.translate("Torque_Measure_Main_UI", u"\u7b49\u5f85 / \u91c7\u6837\u65f6\u95f4", None))
        self.Step_Dwell_1.setSuffix(QCoreApplication.translate("Torque_Measure_Main_UI", u" s", None))
        self.Step_Field_Label_5_1.setText(QCoreApplication.translate("Torque_Measure_Main_UI", u"\u91c7\u6837", None))
        self.Step_Sample_1.setText(QCoreApplication.translate("Torque_Measure_Main_UI", u"\u91c7\u96c6\u529b\u503c", None))
        self.Step_Field_Label_6_1.setText(QCoreApplication.translate("Torque_Measure_Main_UI", u"\u5907\u6ce8", None))
        self.Step_Force_Target_Label_1.setText(QCoreApplication.translate("Torque_Measure_Main_UI", u"\u6d4b\u529b\u8f74\u76ee\u6807\u4f4d\u7f6e", None))
        self.Step_Force_Target_1.setSuffix(QCoreApplication.translate("Torque_Measure_Main_UI", u" \u00b0", None))
        self.Step_Force_Speed_Label_1.setText(QCoreApplication.translate("Torque_Measure_Main_UI", u"\u6d4b\u529b\u8f74\u901f\u5ea6", None))
        self.Step_Force_Speed_1.setSuffix(QCoreApplication.translate("Torque_Measure_Main_UI", u" \u00b0/s", None))
        self.label_11.setText(QCoreApplication.translate("Torque_Measure_Main_UI", u"\u5224\u5b9a\u6761\u4ef6", None))
        self.Torque_Min_Label_1.setText(QCoreApplication.translate("Torque_Measure_Main_UI", u"\u5e73\u7a33\u533a\u529b\u503c\u4e0b\u9650", None))
        self.Torque_Min_1.setSuffix(QCoreApplication.translate("Torque_Measure_Main_UI", u" kgf\u00b7cm", None))
        self.Torque_Max_Label_1.setText(QCoreApplication.translate("Torque_Measure_Main_UI", u"\u5e73\u7a33\u533a\u529b\u503c\u4e0a\u9650", None))
        self.Torque_Max_1.setSuffix(QCoreApplication.translate("Torque_Measure_Main_UI", u" kgf\u00b7cm", None))
        self.Torque_Min_Label_4.setText(QCoreApplication.translate("Torque_Measure_Main_UI", u"\u8fc7\u70b9\u533a\u529b\u503c\u4e0b\u9650", None))
        self.Tickpoint_Torque_Min_1.setSuffix(QCoreApplication.translate("Torque_Measure_Main_UI", u" kgf\u00b7cm", None))
#if QT_CONFIG(tooltip)
        self.Run_Step_1.setToolTip(QCoreApplication.translate("Torque_Measure_Main_UI", u"\u6267\u884c\u9009\u4e2d\u6b65\u9aa4\uff0c\u6210\u529f\u540e\u9009\u4e2d\u4e0b\u4e00\u6b65\uff1b\u6700\u540e\u4e00\u6b65\u5b8c\u6210\u540e\u56de\u5230\u7b2c\u4e00\u6b65\uff0c\u7b49\u5f85\u518d\u6b21\u70b9\u51fb\u3002", None))
#endif // QT_CONFIG(tooltip)
        self.Run_Step_1.setText(QCoreApplication.translate("Torque_Measure_Main_UI", u"   \u70b9\u52a8\uff08\u5355\u6b65\uff09", None))
#if QT_CONFIG(tooltip)
        self.Run_Flow_1.setToolTip(QCoreApplication.translate("Torque_Measure_Main_UI", u"\u4ece\u7b2c\u4e00\u6b65\u5f00\u59cb\uff0c\u6309\u987a\u5e8f\u6267\u884c\u6574\u4e2a\u6d41\u7a0b\u3002", None))
#endif // QT_CONFIG(tooltip)
        self.Run_Flow_1.setText(QCoreApplication.translate("Torque_Measure_Main_UI", u"  \u8fde\u52a8\uff08\u5168\u6d41\u7a0b\uff09", None))
        self.Stop_Motion_1.setText(QCoreApplication.translate("Torque_Measure_Main_UI", u"   \u505c\u6b62\u5de5\u4f4d", None))
        self.Station_Reset_1.setText(QCoreApplication.translate("Torque_Measure_Main_UI", u"   \u590d\u4f4d", None))
        self.Save_Recipe_1.setText(QCoreApplication.translate("Torque_Measure_Main_UI", u"   \u4fdd\u5b58\u53c2\u6570", None))
        self.label_6.setText("")
        self.Settings_Title_2.setText(QCoreApplication.translate("Torque_Measure_Main_UI", u"\u5de5\u4f4d 2 \u00b7 \u6d4b\u529b\u6d41\u7a0b\u914d\u7f6e", None))
        self.Add_Step_2.setText(QCoreApplication.translate("Torque_Measure_Main_UI", u"  \u6dfb\u52a0", None))
        self.Duplicate_Step_2.setText(QCoreApplication.translate("Torque_Measure_Main_UI", u"   \u590d\u5236", None))
        self.Delete_Step_2.setText(QCoreApplication.translate("Torque_Measure_Main_UI", u"   \u5220\u9664", None))
        self.Move_Up_2.setText(QCoreApplication.translate("Torque_Measure_Main_UI", u"   \u4e0a\u79fb", None))
        self.Move_Down_2.setText(QCoreApplication.translate("Torque_Measure_Main_UI", u"   \u4e0b\u79fb", None))
        self.Export_Recipe_2.setText(QCoreApplication.translate("Torque_Measure_Main_UI", u"   \u5bfc\u51fa", None))
        self.Import_Recipe_2.setText(QCoreApplication.translate("Torque_Measure_Main_UI", u"   \u5bfc\u5165", None))
        ___qtablewidgetitem35 = self.Recipe_Table_2.horizontalHeaderItem(0)
        ___qtablewidgetitem35.setText(QCoreApplication.translate("Torque_Measure_Main_UI", u"\u6b65\u9aa4", None))
        ___qtablewidgetitem36 = self.Recipe_Table_2.horizontalHeaderItem(1)
        ___qtablewidgetitem36.setText(QCoreApplication.translate("Torque_Measure_Main_UI", u"\u52a8\u4f5c", None))
        ___qtablewidgetitem37 = self.Recipe_Table_2.horizontalHeaderItem(2)
        ___qtablewidgetitem37.setText(QCoreApplication.translate("Torque_Measure_Main_UI", u"\u76ee\u6807\u4f4d\u7f6e", None))
        ___qtablewidgetitem38 = self.Recipe_Table_2.horizontalHeaderItem(3)
        ___qtablewidgetitem38.setText(QCoreApplication.translate("Torque_Measure_Main_UI", u"\u901f\u5ea6", None))
        ___qtablewidgetitem39 = self.Recipe_Table_2.horizontalHeaderItem(4)
        ___qtablewidgetitem39.setText(QCoreApplication.translate("Torque_Measure_Main_UI", u"\u7b49\u5f85/\u91c7\u6837", None))
        ___qtablewidgetitem40 = self.Recipe_Table_2.horizontalHeaderItem(5)
        ___qtablewidgetitem40.setText(QCoreApplication.translate("Torque_Measure_Main_UI", u"\u91c7\u96c6\u529b\u503c", None))
        ___qtablewidgetitem41 = self.Recipe_Table_2.horizontalHeaderItem(6)
        ___qtablewidgetitem41.setText(QCoreApplication.translate("Torque_Measure_Main_UI", u"\u5b8c\u6210\u6761\u4ef6", None))
        ___qtablewidgetitem42 = self.Recipe_Table_2.horizontalHeaderItem(7)
        ___qtablewidgetitem42.setText(QCoreApplication.translate("Torque_Measure_Main_UI", u"\u5907\u6ce8", None))

        __sortingEnabled1 = self.Recipe_Table_2.isSortingEnabled()
        self.Recipe_Table_2.setSortingEnabled(False)
        self.Recipe_Table_2.setSortingEnabled(__sortingEnabled1)

#if QT_CONFIG(tooltip)
        self.Calibration_Open_2.setToolTip(QCoreApplication.translate("Torque_Measure_Main_UI", u"Z \u8f74\u5148\u79fb\u52a8\u5230 -2400\uff0c\u5230\u4f4d\u540e\u6253\u5f00\u6240\u9009\u53d8\u9001\u5668\u7684\u5206\u6b65\u6807\u5b9a\u7a97\u53e3", None))
#endif // QT_CONFIG(tooltip)
        self.Calibration_Open_2.setText(QCoreApplication.translate("Torque_Measure_Main_UI", u"   \u6807\u5b9a", None))
#if QT_CONFIG(tooltip)
        self.Run_Time_Label_2.setToolTip(QCoreApplication.translate("Torque_Measure_Main_UI", u"\u81ea\u52a8\u6d4b\u529b\u5f00\u59cb\u540e\u8ba1\u65f6\uff1b45 \u79d2\u672a\u8fde\u7eed\u4e94\u7ec4\u8fbe\u6807\u5219\u6807\u8bb0\u96f6\u4ef6\u5f02\u5e38\uff0c\u786e\u8ba4\u505c\u6b62\u540e\u7ee7\u7eed\u540e\u7eed\u6b65\u9aa4\u3002\u8303\u56f4\u968f\u6267\u884c\u6b65\u9aa4\u4e00\u8d77\u4fdd\u5b58\u3002", None))
#endif // QT_CONFIG(tooltip)
        self.Run_Time_Label_2.setText(QCoreApplication.translate("Torque_Measure_Main_UI", u"\u6d4b\u529b\u8ba1\u65f6\uff1a0.0 / 45 s", None))
        self.Current_F_2.setText(QCoreApplication.translate("Torque_Measure_Main_UI", u"\u5f53\u524d\u529b\u503c\uff1a-- kgf.cm", None))
        self.label_13.setText(QCoreApplication.translate("Torque_Measure_Main_UI", u"\u6b65\u9aa4\u53c2\u6570", None))
        self.Step_Action_Label_2.setText(QCoreApplication.translate("Torque_Measure_Main_UI", u"\u52a8\u4f5c", None))
        self.Step_Action_2.setItemText(0, QCoreApplication.translate("Torque_Measure_Main_UI", u"Z \u8f74\u5347\u964d", None))
        self.Step_Action_2.setItemText(1, QCoreApplication.translate("Torque_Measure_Main_UI", u"\u87ba\u6bcd\u8f74\u65cb\u8f6c", None))
        self.Step_Action_2.setItemText(2, QCoreApplication.translate("Torque_Measure_Main_UI", u"\u6d4b\u529b\u8f74\u65cb\u8f6c", None))
        self.Step_Action_2.setItemText(3, QCoreApplication.translate("Torque_Measure_Main_UI", u"\u53cc\u8f74\u540c\u6b65\u65cb\u8f6c", None))
        self.Step_Action_2.setItemText(4, QCoreApplication.translate("Torque_Measure_Main_UI", u"\u81ea\u52a8\u6d4b\u529b\u62e7\u87ba\u4e1d", None))

        self.Step_Target_Label_2.setText(QCoreApplication.translate("Torque_Measure_Main_UI", u"\u76ee\u6807\u4f4d\u7f6e", None))
        self.Step_Speed_Label_2.setText(QCoreApplication.translate("Torque_Measure_Main_UI", u"\u5b9a\u4f4d\u901f\u5ea6", None))
        self.Step_Completion_Label_2.setText(QCoreApplication.translate("Torque_Measure_Main_UI", u"\u5b8c\u6210\u6761\u4ef6", None))
        self.Step_Completion_2.setItemText(0, QCoreApplication.translate("Torque_Measure_Main_UI", u"\u5230\u4f4d\u5373\u5b8c\u6210", None))
        self.Step_Completion_2.setItemText(1, QCoreApplication.translate("Torque_Measure_Main_UI", u"\u5230\u4f4d\u540e\u7b49\u5f85", None))

#if QT_CONFIG(tooltip)
        self.Step_Completion_2.setToolTip(QCoreApplication.translate("Torque_Measure_Main_UI", u"\u5230\u4f4d\u5373\u5b8c\u6210\uff1aPLC \u786e\u8ba4\u5230\u4f4d\u540e\u7ed3\u675f\u672c\u6b65\uff1b\u5230\u4f4d\u540e\u7b49\u5f85\uff1a\u5230\u4f4d\u540e\u518d\u7b49\u5f85\u6307\u5b9a\u65f6\u95f4\u3002", None))
#endif // QT_CONFIG(tooltip)
        self.Step_Field_Label_4_2.setText(QCoreApplication.translate("Torque_Measure_Main_UI", u"\u7b49\u5f85 / \u91c7\u6837\u65f6\u95f4", None))
        self.Step_Dwell_2.setSuffix(QCoreApplication.translate("Torque_Measure_Main_UI", u" s", None))
        self.Step_Field_Label_5_2.setText(QCoreApplication.translate("Torque_Measure_Main_UI", u"\u91c7\u6837", None))
        self.Step_Sample_2.setText(QCoreApplication.translate("Torque_Measure_Main_UI", u"\u91c7\u96c6\u529b\u503c", None))
        self.Step_Field_Label_6_2.setText(QCoreApplication.translate("Torque_Measure_Main_UI", u"\u5907\u6ce8", None))
        self.Step_Force_Target_Label_2.setText(QCoreApplication.translate("Torque_Measure_Main_UI", u"\u6d4b\u529b\u8f74\u76ee\u6807\u4f4d\u7f6e", None))
        self.Step_Force_Target_2.setSuffix(QCoreApplication.translate("Torque_Measure_Main_UI", u" \u00b0", None))
        self.Step_Force_Speed_Label_2.setText(QCoreApplication.translate("Torque_Measure_Main_UI", u"\u6d4b\u529b\u8f74\u901f\u5ea6", None))
        self.Step_Force_Speed_2.setSuffix(QCoreApplication.translate("Torque_Measure_Main_UI", u" \u00b0/s", None))
        self.label_14.setText(QCoreApplication.translate("Torque_Measure_Main_UI", u"\u5224\u5b9a\u6761\u4ef6", None))
        self.Torque_Min_Label_2.setText(QCoreApplication.translate("Torque_Measure_Main_UI", u"\u5e73\u7a33\u533a\u529b\u503c\u4e0b\u9650", None))
        self.Torque_Min_2.setSuffix(QCoreApplication.translate("Torque_Measure_Main_UI", u" kgf\u00b7cm", None))
        self.Torque_Max_Label_2.setText(QCoreApplication.translate("Torque_Measure_Main_UI", u"\u5e73\u7a33\u533a\u529b\u503c\u4e0a\u9650", None))
        self.Torque_Max_2.setSuffix(QCoreApplication.translate("Torque_Measure_Main_UI", u" kgf\u00b7cm", None))
        self.Torque_Min_Label_5.setText(QCoreApplication.translate("Torque_Measure_Main_UI", u"\u8fc7\u70b9\u533a\u529b\u503c\u4e0b\u9650", None))
        self.Tickpoint_Torque_Min_2.setSuffix(QCoreApplication.translate("Torque_Measure_Main_UI", u" kgf\u00b7cm", None))
#if QT_CONFIG(tooltip)
        self.Run_Step_2.setToolTip(QCoreApplication.translate("Torque_Measure_Main_UI", u"\u6267\u884c\u9009\u4e2d\u6b65\u9aa4\uff0c\u6210\u529f\u540e\u9009\u4e2d\u4e0b\u4e00\u6b65\uff1b\u6700\u540e\u4e00\u6b65\u5b8c\u6210\u540e\u56de\u5230\u7b2c\u4e00\u6b65\uff0c\u7b49\u5f85\u518d\u6b21\u70b9\u51fb\u3002", None))
#endif // QT_CONFIG(tooltip)
        self.Run_Step_2.setText(QCoreApplication.translate("Torque_Measure_Main_UI", u"   \u70b9\u52a8\uff08\u5355\u6b65\uff09", None))
#if QT_CONFIG(tooltip)
        self.Run_Flow_2.setToolTip(QCoreApplication.translate("Torque_Measure_Main_UI", u"\u4ece\u7b2c\u4e00\u6b65\u5f00\u59cb\uff0c\u6309\u987a\u5e8f\u6267\u884c\u6574\u4e2a\u6d41\u7a0b\u3002", None))
#endif // QT_CONFIG(tooltip)
        self.Run_Flow_2.setText(QCoreApplication.translate("Torque_Measure_Main_UI", u"  \u8fde\u52a8\uff08\u5168\u6d41\u7a0b\uff09", None))
        self.Stop_Motion_2.setText(QCoreApplication.translate("Torque_Measure_Main_UI", u"   \u505c\u6b62\u5de5\u4f4d", None))
        self.Station_Reset_2.setText(QCoreApplication.translate("Torque_Measure_Main_UI", u"   \u590d\u4f4d", None))
        self.Save_Recipe_2.setText(QCoreApplication.translate("Torque_Measure_Main_UI", u"   \u4fdd\u5b58\u53c2\u6570", None))
        self.label_15.setText("")
        self.Settings_Title_3.setText(QCoreApplication.translate("Torque_Measure_Main_UI", u"\u5de5\u4f4d 3 \u00b7 \u6d4b\u529b\u6d41\u7a0b\u914d\u7f6e", None))
        self.Add_Step_3.setText(QCoreApplication.translate("Torque_Measure_Main_UI", u"  \u6dfb\u52a0", None))
        self.Duplicate_Step_3.setText(QCoreApplication.translate("Torque_Measure_Main_UI", u"   \u590d\u5236", None))
        self.Delete_Step_3.setText(QCoreApplication.translate("Torque_Measure_Main_UI", u"   \u5220\u9664", None))
        self.Move_Up_3.setText(QCoreApplication.translate("Torque_Measure_Main_UI", u"   \u4e0a\u79fb", None))
        self.Move_Down_3.setText(QCoreApplication.translate("Torque_Measure_Main_UI", u"   \u4e0b\u79fb", None))
        self.Export_Recipe_3.setText(QCoreApplication.translate("Torque_Measure_Main_UI", u"   \u5bfc\u51fa", None))
        self.Import_Recipe_3.setText(QCoreApplication.translate("Torque_Measure_Main_UI", u"   \u5bfc\u5165", None))
        ___qtablewidgetitem70 = self.Recipe_Table_3.horizontalHeaderItem(0)
        ___qtablewidgetitem70.setText(QCoreApplication.translate("Torque_Measure_Main_UI", u"\u6b65\u9aa4", None))
        ___qtablewidgetitem71 = self.Recipe_Table_3.horizontalHeaderItem(1)
        ___qtablewidgetitem71.setText(QCoreApplication.translate("Torque_Measure_Main_UI", u"\u52a8\u4f5c", None))
        ___qtablewidgetitem72 = self.Recipe_Table_3.horizontalHeaderItem(2)
        ___qtablewidgetitem72.setText(QCoreApplication.translate("Torque_Measure_Main_UI", u"\u76ee\u6807\u4f4d\u7f6e", None))
        ___qtablewidgetitem73 = self.Recipe_Table_3.horizontalHeaderItem(3)
        ___qtablewidgetitem73.setText(QCoreApplication.translate("Torque_Measure_Main_UI", u"\u901f\u5ea6", None))
        ___qtablewidgetitem74 = self.Recipe_Table_3.horizontalHeaderItem(4)
        ___qtablewidgetitem74.setText(QCoreApplication.translate("Torque_Measure_Main_UI", u"\u7b49\u5f85/\u91c7\u6837", None))
        ___qtablewidgetitem75 = self.Recipe_Table_3.horizontalHeaderItem(5)
        ___qtablewidgetitem75.setText(QCoreApplication.translate("Torque_Measure_Main_UI", u"\u91c7\u96c6\u529b\u503c", None))
        ___qtablewidgetitem76 = self.Recipe_Table_3.horizontalHeaderItem(6)
        ___qtablewidgetitem76.setText(QCoreApplication.translate("Torque_Measure_Main_UI", u"\u5b8c\u6210\u6761\u4ef6", None))
        ___qtablewidgetitem77 = self.Recipe_Table_3.horizontalHeaderItem(7)
        ___qtablewidgetitem77.setText(QCoreApplication.translate("Torque_Measure_Main_UI", u"\u5907\u6ce8", None))

        __sortingEnabled2 = self.Recipe_Table_3.isSortingEnabled()
        self.Recipe_Table_3.setSortingEnabled(False)
        self.Recipe_Table_3.setSortingEnabled(__sortingEnabled2)

#if QT_CONFIG(tooltip)
        self.Calibration_Open_3.setToolTip(QCoreApplication.translate("Torque_Measure_Main_UI", u"Z \u8f74\u5148\u79fb\u52a8\u5230 -2400\uff0c\u5230\u4f4d\u540e\u6253\u5f00\u6240\u9009\u53d8\u9001\u5668\u7684\u5206\u6b65\u6807\u5b9a\u7a97\u53e3", None))
#endif // QT_CONFIG(tooltip)
        self.Calibration_Open_3.setText(QCoreApplication.translate("Torque_Measure_Main_UI", u"   \u6807\u5b9a", None))
#if QT_CONFIG(tooltip)
        self.Run_Time_Label_3.setToolTip(QCoreApplication.translate("Torque_Measure_Main_UI", u"\u81ea\u52a8\u6d4b\u529b\u5f00\u59cb\u540e\u8ba1\u65f6\uff1b45 \u79d2\u672a\u8fde\u7eed\u4e94\u7ec4\u8fbe\u6807\u5219\u6807\u8bb0\u96f6\u4ef6\u5f02\u5e38\uff0c\u786e\u8ba4\u505c\u6b62\u540e\u7ee7\u7eed\u540e\u7eed\u6b65\u9aa4\u3002\u8303\u56f4\u968f\u6267\u884c\u6b65\u9aa4\u4e00\u8d77\u4fdd\u5b58\u3002", None))
#endif // QT_CONFIG(tooltip)
        self.Run_Time_Label_3.setText(QCoreApplication.translate("Torque_Measure_Main_UI", u"\u6d4b\u529b\u8ba1\u65f6\uff1a0.0 / 45 s", None))
        self.Current_F_3.setText(QCoreApplication.translate("Torque_Measure_Main_UI", u"\u5f53\u524d\u529b\u503c\uff1a-- kgf.cm", None))
        self.label_16.setText(QCoreApplication.translate("Torque_Measure_Main_UI", u"\u6b65\u9aa4\u53c2\u6570", None))
        self.Step_Action_Label_3.setText(QCoreApplication.translate("Torque_Measure_Main_UI", u"\u52a8\u4f5c", None))
        self.Step_Action_3.setItemText(0, QCoreApplication.translate("Torque_Measure_Main_UI", u"Z \u8f74\u5347\u964d", None))
        self.Step_Action_3.setItemText(1, QCoreApplication.translate("Torque_Measure_Main_UI", u"\u87ba\u6bcd\u8f74\u65cb\u8f6c", None))
        self.Step_Action_3.setItemText(2, QCoreApplication.translate("Torque_Measure_Main_UI", u"\u6d4b\u529b\u8f74\u65cb\u8f6c", None))
        self.Step_Action_3.setItemText(3, QCoreApplication.translate("Torque_Measure_Main_UI", u"\u53cc\u8f74\u540c\u6b65\u65cb\u8f6c", None))
        self.Step_Action_3.setItemText(4, QCoreApplication.translate("Torque_Measure_Main_UI", u"\u81ea\u52a8\u6d4b\u529b\u62e7\u87ba\u4e1d", None))

        self.Step_Target_Label_3.setText(QCoreApplication.translate("Torque_Measure_Main_UI", u"\u76ee\u6807\u4f4d\u7f6e", None))
        self.Step_Speed_Label_3.setText(QCoreApplication.translate("Torque_Measure_Main_UI", u"\u5b9a\u4f4d\u901f\u5ea6", None))
        self.Step_Completion_Label_3.setText(QCoreApplication.translate("Torque_Measure_Main_UI", u"\u5b8c\u6210\u6761\u4ef6", None))
        self.Step_Completion_3.setItemText(0, QCoreApplication.translate("Torque_Measure_Main_UI", u"\u5230\u4f4d\u5373\u5b8c\u6210", None))
        self.Step_Completion_3.setItemText(1, QCoreApplication.translate("Torque_Measure_Main_UI", u"\u5230\u4f4d\u540e\u7b49\u5f85", None))

#if QT_CONFIG(tooltip)
        self.Step_Completion_3.setToolTip(QCoreApplication.translate("Torque_Measure_Main_UI", u"\u5230\u4f4d\u5373\u5b8c\u6210\uff1aPLC \u786e\u8ba4\u5230\u4f4d\u540e\u7ed3\u675f\u672c\u6b65\uff1b\u5230\u4f4d\u540e\u7b49\u5f85\uff1a\u5230\u4f4d\u540e\u518d\u7b49\u5f85\u6307\u5b9a\u65f6\u95f4\u3002", None))
#endif // QT_CONFIG(tooltip)
        self.Step_Field_Label_4_3.setText(QCoreApplication.translate("Torque_Measure_Main_UI", u"\u7b49\u5f85 / \u91c7\u6837\u65f6\u95f4", None))
        self.Step_Dwell_3.setSuffix(QCoreApplication.translate("Torque_Measure_Main_UI", u" s", None))
        self.Step_Field_Label_5_3.setText(QCoreApplication.translate("Torque_Measure_Main_UI", u"\u91c7\u6837", None))
        self.Step_Sample_3.setText(QCoreApplication.translate("Torque_Measure_Main_UI", u"\u91c7\u96c6\u529b\u503c", None))
        self.Step_Field_Label_6_3.setText(QCoreApplication.translate("Torque_Measure_Main_UI", u"\u5907\u6ce8", None))
        self.Step_Force_Target_Label_3.setText(QCoreApplication.translate("Torque_Measure_Main_UI", u"\u6d4b\u529b\u8f74\u76ee\u6807\u4f4d\u7f6e", None))
        self.Step_Force_Target_3.setSuffix(QCoreApplication.translate("Torque_Measure_Main_UI", u" \u00b0", None))
        self.Step_Force_Speed_Label_3.setText(QCoreApplication.translate("Torque_Measure_Main_UI", u"\u6d4b\u529b\u8f74\u901f\u5ea6", None))
        self.Step_Force_Speed_3.setSuffix(QCoreApplication.translate("Torque_Measure_Main_UI", u" \u00b0/s", None))
        self.label_17.setText(QCoreApplication.translate("Torque_Measure_Main_UI", u"\u5224\u5b9a\u6761\u4ef6", None))
        self.Torque_Min_Label_3.setText(QCoreApplication.translate("Torque_Measure_Main_UI", u"\u5e73\u7a33\u533a\u529b\u503c\u4e0b\u9650", None))
        self.Torque_Min_3.setSuffix(QCoreApplication.translate("Torque_Measure_Main_UI", u" kgf\u00b7cm", None))
        self.Torque_Max_Label_3.setText(QCoreApplication.translate("Torque_Measure_Main_UI", u"\u5e73\u7a33\u533a\u529b\u503c\u4e0a\u9650", None))
        self.Torque_Max_3.setSuffix(QCoreApplication.translate("Torque_Measure_Main_UI", u" kgf\u00b7cm", None))
        self.Torque_Min_Label_6.setText(QCoreApplication.translate("Torque_Measure_Main_UI", u"\u8fc7\u70b9\u533a\u529b\u503c\u4e0b\u9650", None))
        self.Tickpoint_Torque_Min_3.setSuffix(QCoreApplication.translate("Torque_Measure_Main_UI", u" kgf\u00b7cm", None))
#if QT_CONFIG(tooltip)
        self.Run_Step_3.setToolTip(QCoreApplication.translate("Torque_Measure_Main_UI", u"\u6267\u884c\u9009\u4e2d\u6b65\u9aa4\uff0c\u6210\u529f\u540e\u9009\u4e2d\u4e0b\u4e00\u6b65\uff1b\u6700\u540e\u4e00\u6b65\u5b8c\u6210\u540e\u56de\u5230\u7b2c\u4e00\u6b65\uff0c\u7b49\u5f85\u518d\u6b21\u70b9\u51fb\u3002", None))
#endif // QT_CONFIG(tooltip)
        self.Run_Step_3.setText(QCoreApplication.translate("Torque_Measure_Main_UI", u"   \u70b9\u52a8\uff08\u5355\u6b65\uff09", None))
#if QT_CONFIG(tooltip)
        self.Run_Flow_3.setToolTip(QCoreApplication.translate("Torque_Measure_Main_UI", u"\u4ece\u7b2c\u4e00\u6b65\u5f00\u59cb\uff0c\u6309\u987a\u5e8f\u6267\u884c\u6574\u4e2a\u6d41\u7a0b\u3002", None))
#endif // QT_CONFIG(tooltip)
        self.Run_Flow_3.setText(QCoreApplication.translate("Torque_Measure_Main_UI", u"  \u8fde\u52a8\uff08\u5168\u6d41\u7a0b\uff09", None))
        self.Stop_Motion_3.setText(QCoreApplication.translate("Torque_Measure_Main_UI", u"   \u505c\u6b62\u5de5\u4f4d", None))
        self.Station_Reset_3.setText(QCoreApplication.translate("Torque_Measure_Main_UI", u"   \u590d\u4f4d", None))
        self.Save_Recipe_3.setText(QCoreApplication.translate("Torque_Measure_Main_UI", u"   \u4fdd\u5b58\u53c2\u6570", None))
        self.label_18.setText("")
        self.label_7.setText(QCoreApplication.translate("Torque_Measure_Main_UI", u"Developed By: Stronkin Germany GmbH", None))
        self.label_33.setText("")
        self.label_8.setText(QCoreApplication.translate("Torque_Measure_Main_UI", u"\u6c5f\u82cf\u7701\u6cf0\u5dde\u5e02\u9ad8\u6e2f\u533a\u4e34\u6e2f\u7ecf\u6d4e\u56ed\u53cb\u8c0a\u6e2f\u8def189\u53f7", None))
        self.label_2.setText("")
        self.label_10.setText(QCoreApplication.translate("Torque_Measure_Main_UI", u"Phone: 157-1526-0113", None))
        self.label_9.setText(QCoreApplication.translate("Torque_Measure_Main_UI", u"Email: xiangyu.xu@stronkin.com", None))
        self.Professional_GIF.setText("")
        self.Station_Name_1.setText(QCoreApplication.translate("Torque_Measure_Main_UI", u"1\u53f7", None))
        self.Run_Time_1.setText(QCoreApplication.translate("Torque_Measure_Main_UI", u"T: 20.5 s", None))
        self.Plot_Log_1.setHtml(QCoreApplication.translate("Torque_Measure_Main_UI", u"<!DOCTYPE HTML PUBLIC \"-//W3C//DTD HTML 4.0//EN\" \"http://www.w3.org/TR/REC-html40/strict.dtd\">\n"
"<html><head><meta name=\"qrichtext\" content=\"1\" /><meta charset=\"utf-8\" /><style type=\"text/css\">\n"
"p, li { white-space: pre-wrap; }\n"
"hr { height: 1px; border-width: 0; }\n"
"li.unchecked::marker { content: \"\\2610\"; }\n"
"li.checked::marker { content: \"\\2612\"; }\n"
"</style></head><body style=\" font-family:'Microsoft YaHei UI'; font-size:9pt; font-weight:400; font-style:normal;\">\n"
"<p style=\" margin-top:0px; margin-bottom:0px; margin-left:0px; margin-right:0px; -qt-block-indent:0; text-indent:0px;\">2026-11-08 / 15:52:36: \u767b\u5f55\u4fe1\u606fccccc\uff0csssssss\u7684\u9876\u9876\u9876\u9876\u9876</p></body></html>", None))
        self.label.setText("")
        self.State_And_Result_1.setText(QCoreApplication.translate("Torque_Measure_Main_UI", u"\u5f85\u673a", None))
        self.Start_1.setText(QCoreApplication.translate("Torque_Measure_Main_UI", u"   \u673a\u5668\u8fde\u52a8", None))
        self.Stop_1.setText(QCoreApplication.translate("Torque_Measure_Main_UI", u"   \u673a\u5668\u505c\u6b62", None))
        self.Reset_1.setText(QCoreApplication.translate("Torque_Measure_Main_UI", u"   \u590d\u4f4d", None))
        self.Station_Name_2.setText(QCoreApplication.translate("Torque_Measure_Main_UI", u"2\u53f7", None))
        self.Run_Time_2.setText(QCoreApplication.translate("Torque_Measure_Main_UI", u"T: 20.5 s", None))
        self.Plot_Log_2.setHtml(QCoreApplication.translate("Torque_Measure_Main_UI", u"<!DOCTYPE HTML PUBLIC \"-//W3C//DTD HTML 4.0//EN\" \"http://www.w3.org/TR/REC-html40/strict.dtd\">\n"
"<html><head><meta name=\"qrichtext\" content=\"1\" /><meta charset=\"utf-8\" /><style type=\"text/css\">\n"
"p, li { white-space: pre-wrap; }\n"
"hr { height: 1px; border-width: 0; }\n"
"li.unchecked::marker { content: \"\\2610\"; }\n"
"li.checked::marker { content: \"\\2612\"; }\n"
"</style></head><body style=\" font-family:'Microsoft YaHei UI'; font-size:9pt; font-weight:400; font-style:normal;\">\n"
"<p style=\" margin-top:0px; margin-bottom:0px; margin-left:0px; margin-right:0px; -qt-block-indent:0; text-indent:0px;\">2026-11-08 / 15:52:36: \u767b\u5f55\u4fe1\u606fccccc\uff0csssssss\u7684\u9876\u9876\u9876\u9876\u9876</p></body></html>", None))
        self.label_3.setText("")
        self.State_And_Result_2.setText(QCoreApplication.translate("Torque_Measure_Main_UI", u"\u5f85\u673a", None))
        self.Start_2.setText(QCoreApplication.translate("Torque_Measure_Main_UI", u"   \u673a\u5668\u8fde\u52a8", None))
        self.Stop_2.setText(QCoreApplication.translate("Torque_Measure_Main_UI", u"   \u673a\u5668\u505c\u6b62", None))
        self.Reset_2.setText(QCoreApplication.translate("Torque_Measure_Main_UI", u"   \u590d\u4f4d", None))
        self.Station_Name_3.setText(QCoreApplication.translate("Torque_Measure_Main_UI", u"3\u53f7", None))
        self.Run_Time_3.setText(QCoreApplication.translate("Torque_Measure_Main_UI", u"T: 20.5 s", None))
        self.Plot_Log_3.setHtml(QCoreApplication.translate("Torque_Measure_Main_UI", u"<!DOCTYPE HTML PUBLIC \"-//W3C//DTD HTML 4.0//EN\" \"http://www.w3.org/TR/REC-html40/strict.dtd\">\n"
"<html><head><meta name=\"qrichtext\" content=\"1\" /><meta charset=\"utf-8\" /><style type=\"text/css\">\n"
"p, li { white-space: pre-wrap; }\n"
"hr { height: 1px; border-width: 0; }\n"
"li.unchecked::marker { content: \"\\2610\"; }\n"
"li.checked::marker { content: \"\\2612\"; }\n"
"</style></head><body style=\" font-family:'Microsoft YaHei UI'; font-size:9pt; font-weight:400; font-style:normal;\">\n"
"<p style=\" margin-top:0px; margin-bottom:0px; margin-left:0px; margin-right:0px; -qt-block-indent:0; text-indent:0px;\">2026-11-08 / 15:52:36: \u767b\u5f55\u4fe1\u606fccccc\uff0csssssss\u7684\u9876\u9876\u9876\u9876\u9876</p></body></html>", None))
        self.label_4.setText("")
        self.State_And_Result_3.setText(QCoreApplication.translate("Torque_Measure_Main_UI", u"\u5f85\u673a", None))
        self.Start_3.setText(QCoreApplication.translate("Torque_Measure_Main_UI", u"   \u673a\u5668\u8fde\u52a8", None))
        self.Stop_3.setText(QCoreApplication.translate("Torque_Measure_Main_UI", u"   \u673a\u5668\u505c\u6b62", None))
        self.Reset_3.setText(QCoreApplication.translate("Torque_Measure_Main_UI", u"   \u590d\u4f4d", None))
        self.creditsLabel.setText(QCoreApplication.translate("Torque_Measure_Main_UI", u"                                  By: Stronkin Germany GmbH", None))
        self.version.setText(QCoreApplication.translate("Torque_Measure_Main_UI", u"v2.0.0", None))
        self.Activate_Button.setText(QCoreApplication.translate("Torque_Measure_Main_UI", u"Activate", None))
    # retranslateUi

