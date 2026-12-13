"""变送器协议常量；设备编码和 PLC 邮箱地址保持原值。"""

# 界面可选分度；完整协议表的下标就是设备编码，不能删项或重排。
DIVISIONS = ("0.01", "0.1", "1", "2", "5", "10", "20")
# 例如 0.1 的设备编码为 9。
PROTOCOL_DIVISIONS = ("0.0001", "0.0002", "0.0005", "0.001", "0.002", "0.005",
                      "0.01", "0.02", "0.05", "0.1", "0.2", "0.5", "1", "2", "5", "10", "20", "50")
UNITS = {"g": 1, "kg": 2, "t": 3, "N": 4}
TORQUE_UNIT = "kgf.cm"
CALIBRATION_ARM_CM = 3.0  # User-selected trial factor: display 8 -> 24 kgf.cm; verify on hardware.
SLAVE_IDS = {1: 3, 2: 4, 3: 5}
PARAMETER = 6000                 # D6000..6005: slave, index, sub, size, low, high
STATUS = 6006
IDENTITY = 6010                 # D6010 magic, D6011 protocol version
MAGIC, VERSION = 0x5344, 1
CHALLENGE, ECHO = 6012, 6013     # MOV D6012 D6013 executed every PLC scan
READ_TRIGGER, WRITE_TRIGGER, DONE = 6000, 6001, 6002
ERRORS = {3: "PLC 不支持该指令", 4: "EtherCAT 从站不存在", 5: "从站忙",
          6: "SDO 通讯超时", 7: "SDO 参数错误", 8: "SDO 未知错误",
          20: "写入值过大", 21: "从站状态不允许访问", 22: "对象只写",
          23: "对象只读", 24: "SDO 对象不存在", 25: "SDO 子索引不存在"}
READ_OBJECTS = {(0x6000, 1): 4, (0x8000, 6): 4,
                (0x8120, 1): 1, (0x8120, 2): 1, (0x8120, 3): 4,
                (0x9020, 5): 2}
