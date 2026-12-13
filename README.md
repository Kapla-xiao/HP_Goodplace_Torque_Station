# ThreeStation Torque System

三工位测力与扭矩检测设备的 Windows 上位机，使用 Python 和 PySide6 开发。上位机通过 Modbus TCP 与 PLC 通信，由 PLC 控制 EtherCAT 轴和变送器。当前工位 1 已实现 PLC 联动，工位 2、3 提供配方编辑和参数保存，运动控制暂未接入。

## 主要功能

- **配方管理**支持各工位增删、复制和排序执行步骤，配置测力上下限和过点力下限，以及导入、导出和保存 JSON 配方。
- **工位 1 运行**支持单步执行、整套流程、停止和复位，按配方执行 Z 轴升降、拧螺母和测力。
- **采样与判定**持续读取工位 1 PLC 状态，运行时显示测力曲线和日志，并将零件合格或不合格的结果反馈给 PLC。
- **变送器标定**通过 PLC 的 EtherCAT SDO 桥接执行零点和砝码标定，支持读取当前测量值。
- **多语言界面**支持中文、英文和德文切换。

## 从源码运行

项目的 Windows 打包脚本以 Python 3.13 为目标。请在项目根目录安装 Python 依赖。

```powershell
python -m pip install PySide6 pymodbus
```

启动前需在项目根目录提供与项目配套的 `License` 模块。当前仓库缺少 `License/license_manager.py`，直接启动会报 `ModuleNotFoundError: No module named 'License'`。授权私钥和已签发许可证应单独保管。

补齐模块后运行以下命令。程序启动后会自动尝试连接工位 1 的 PLC。现场连接参数定义在 [PLC_Modbus_Thread.py](QThread/PLC_Modbus_Thread.py)。

```powershell
python .\Torque_Adj_V3.py
```

## 项目结构

| 路径 | 用途 |
| --- | --- |
| [Torque_Adj_V3.py](Torque_Adj_V3.py) | 程序入口，负责初始化主窗口、业务控件和线程 |
| [GUI_Files/](GUI_Files/) | Qt Designer 界面、窗口框架、标定对话框和资源 |
| [QTools/](QTools/) | 配方表格、界面控制器、曲线和日志 |
| [QThread/](QThread/) | PLC 采样、运动、复位和变送器标定线程 |
| [PLC/](PLC/) | PLC 工程、指令表和联调说明，`PLC_Lib/` 提供上位机协议接口 |
| [Parameter/](Parameter/) | 配方与参数文件，主窗口使用 `Recipe_Table_1.json` 至 `Recipe_Table_3.json` 保存各工位配方 |
| [language/](language/) | Qt 翻译源文件、编译文件和维护脚本 |
| [tools/](tools/) | UI 生成、PLC 工程生成和 Python 代码检查工具 |
| [Installer.py](Installer.py) | 通过 `pyside6-deploy` 打包 Windows 应用 |

PLC 联调可查阅 [EtherCAT 工位寄存器配置](PLC_EtherCAT_Register_Configuration.md)、[PLC 寄存器分配](PLC/寄存器分配说明.txt)和 [SDO 标定接入说明](PLC/SDO_标定接入说明.txt)。

## 开发维护

修改主窗口请编辑 `GUI_Files/XXY_UI.ui`，再生成 `XXY_UI.py`。仅修改 `GUI_Files/resources.qrc` 或其中引用的资源时，可单独重新生成 `resources_rc.py`。

```powershell
python .\tools\compile_ui.py
pyside6-rcc .\GUI_Files\resources.qrc -o .\GUI_Files\resources_rc.py
```

翻译文件的更新流程见 [language/README.md](language/README.md)。Python 代码规范见 [AGENTS.md](AGENTS.md)，语法和类数量可通过以下命令离线检查。

```powershell
python .\tools\check_python_style.py
```
