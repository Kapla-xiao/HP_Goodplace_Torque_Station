# PLC EtherCAT 工位寄存器配置说明

## 1. 文档目的

本文档用于记录 PLC 作为 EtherCAT 主站时，三个工位的变送器和电机 PDO 寄存器地址规划，便于 Python 上位机通过 Modbus TCP 读取并处理数据。

每个工位包含以下四个 EtherCAT 从站，并按此顺序排列：

1. 力值变送器（Loadcell Amplifier）
2. 升降电机
3. 拧螺母电机
4. 测力电机

当前地址规划依据现有 PLC EtherCAT 映射：

- 一个变送器占用 104 个 16 位寄存器。
- 一个电机占用 20 个 16 位寄存器。
- 一个工位共占用 `104 + 20 × 3 = 164` 个 16 位寄存器。
- HD 地址表中显示的是 32 位变量的起始地址。例如显示结束地址为 `HD5102` 时，该变量还会占用 `HD5103`。

> 本文地址是当前规划值。最终使用前，应在 PLC EtherCAT 地址监视界面确认新增电机的实际自动分配地址与本文一致。

## 2. 地址换算规则

当前 PLC 的 HD 地址转换为 pymodbus Holding Register 地址时使用：

```text
Modbus地址 = 0xA080 + HD地址
           = 41088 + HD地址
```

例如：

```text
HD5000 → 41088 + 5000 = 46088
HD5104 → 41088 + 5104 = 46192
```

建议统一预定义以下参数：

```python
HD_MODBUS_BASE = 0xA080              # 十进制41088

TRANSMITTER_WORD_COUNT = 104         # 一个变送器占104个WORD
MOTOR_WORD_COUNT = 20                # 一个电机占20个WORD
MOTOR_COUNT_PER_STATION = 3          # 每个工位3个电机
STATION_WORD_COUNT = 164             # 一个工位共164个WORD

STATION_HD_BASE = {
    1: 5000,
    2: 5164,
    3: 5328,
}

DEVICE_HD_OFFSET = {
    "transmitter": 0,
    "lift_motor": 104,
    "nut_motor": 124,
    "force_motor": 144,
}
```

## 3. 工位1地址配置

工位1从 `HD5000` 开始，完整实际占用范围为 `HD5000～HD5163`。

| EtherCAT设备 | 用途 | PLC显示地址 | 实际占用地址 | Modbus起始地址 | WORD数量 |
|---|---|---|---|---:|---:|
| Station ID:0 Loadcell Amplifier | 力值变送器 | HD5000～HD5102 | HD5000～HD5103 | 46088 | 104 |
| Station ID:1 XINJE-DS5C | 升降电机 | HD5104～HD5122 | HD5104～HD5123 | 46192 | 20 |
| Station ID:2 XINJE-DS5C | 拧螺母电机 | HD5124～HD5142 | HD5124～HD5143 | 46212 | 20 |
| Station ID:3 XINJE-DS5C | 测力电机 | HD5144～HD5162 | HD5144～HD5163 | 46232 | 20 |

工位1参数：

```python
STATION_1_HD_START = 5000
STATION_1_MODBUS_START = 46088

STATION_1_TRANSMITTER_ADDRESS = 46088
STATION_1_LIFT_MOTOR_ADDRESS = 46192
STATION_1_NUT_MOTOR_ADDRESS = 46212
STATION_1_FORCE_MOTOR_ADDRESS = 46232
```

## 4. 工位2地址配置

工位2紧接工位1，从 `HD5164` 开始，完整实际占用范围为 `HD5164～HD5327`。

| EtherCAT设备 | 用途 | PLC显示地址 | 实际占用地址 | Modbus起始地址 | WORD数量 |
|---|---|---|---|---:|---:|
| Station ID:4 Loadcell Amplifier | 力值变送器 | HD5164～HD5266 | HD5164～HD5267 | 46252 | 104 |
| Station ID:5 XINJE-DS5C | 升降电机 | HD5268～HD5286 | HD5268～HD5287 | 46356 | 20 |
| Station ID:6 XINJE-DS5C | 拧螺母电机 | HD5288～HD5306 | HD5288～HD5307 | 46376 | 20 |
| Station ID:7 XINJE-DS5C | 测力电机 | HD5308～HD5326 | HD5308～HD5327 | 46396 | 20 |

工位2参数：

```python
STATION_2_HD_START = 5164
STATION_2_MODBUS_START = 46252

STATION_2_TRANSMITTER_ADDRESS = 46252
STATION_2_LIFT_MOTOR_ADDRESS = 46356
STATION_2_NUT_MOTOR_ADDRESS = 46376
STATION_2_FORCE_MOTOR_ADDRESS = 46396
```

## 5. 工位3地址配置

工位3紧接工位2，从 `HD5328` 开始，完整实际占用范围为 `HD5328～HD5491`。

| EtherCAT设备 | 用途 | PLC显示地址 | 实际占用地址 | Modbus起始地址 | WORD数量 |
|---|---|---|---|---:|---:|
| Station ID:8 Loadcell Amplifier | 力值变送器 | HD5328～HD5430 | HD5328～HD5431 | 46416 | 104 |
| Station ID:9 XINJE-DS5C | 升降电机 | HD5432～HD5450 | HD5432～HD5451 | 46520 | 20 |
| Station ID:10 XINJE-DS5C | 拧螺母电机 | HD5452～HD5470 | HD5452～HD5471 | 46540 | 20 |
| Station ID:11 XINJE-DS5C | 测力电机 | HD5472～HD5490 | HD5472～HD5491 | 46560 | 20 |

工位3参数：

```python
STATION_3_HD_START = 5328
STATION_3_MODBUS_START = 46416

STATION_3_TRANSMITTER_ADDRESS = 46416
STATION_3_LIFT_MOTOR_ADDRESS = 46520
STATION_3_NUT_MOTOR_ADDRESS = 46540
STATION_3_FORCE_MOTOR_ADDRESS = 46560
```

## 6. 通用地址计算

使用工位基地址和设备偏移，可以避免为每个工位重复编写地址：

```python
station_hd_base = STATION_HD_BASE[station_id]

station_modbus_base = HD_MODBUS_BASE + station_hd_base
transmitter_address = station_modbus_base + DEVICE_HD_OFFSET["transmitter"]
lift_motor_address = station_modbus_base + DEVICE_HD_OFFSET["lift_motor"]
nut_motor_address = station_modbus_base + DEVICE_HD_OFFSET["nut_motor"]
force_motor_address = station_modbus_base + DEVICE_HD_OFFSET["force_motor"]
```

设备在一个工位完整数据中的寄存器偏移如下：

```python
TRANSMITTER_DATA_OFFSET = 0          # 0～103
LIFT_MOTOR_DATA_OFFSET = 104         # 104～123
NUT_MOTOR_DATA_OFFSET = 124          # 124～143
FORCE_MOTOR_DATA_OFFSET = 144        # 144～163
```

## 7. Modbus读取方式

标准 Modbus 功能码 03 单次最多读取 125 个 Holding Registers。一个工位共有 164 个寄存器，因此不能用一次标准 `read_holding_registers()` 调用读取完整原始 PDO 区域。

建议每个工位分两次读取：

```python
station_modbus_base = HD_MODBUS_BASE + STATION_HD_BASE[station_id]

# 第一次：读取变送器完整数据，共104个WORD
transmitter_response = client.read_holding_registers(
    address=station_modbus_base,
    count=TRANSMITTER_WORD_COUNT,
)

# 第二次：连续读取三个电机，共60个WORD
motors_response = client.read_holding_registers(
    address=station_modbus_base + TRANSMITTER_WORD_COUNT,
    count=MOTOR_WORD_COUNT * MOTOR_COUNT_PER_STATION,
)
```

读取成功后，可以合并为一个工位的完整数据：

```python
station_registers = (
    transmitter_response.registers
    + motors_response.registers
)
```

合并后的数据范围：

| 数据 | Python切片 |
|---|---|
| 变送器 | `station_registers[0:104]` |
| 升降电机 | `station_registers[104:124]` |
| 拧螺母电机 | `station_registers[124:144]` |
| 测力电机 | `station_registers[144:164]` |

如果上位机必须只发起一次读取，则需要在 PLC 中另外建立一个不超过 125 个 WORD 的精简数据镜像区，只复制三个电机和变送器中实际需要处理的数据。

## 8. 32位数据解析规则

当前 EtherCAT PDO 中的 `DINT` 和 `UDINT` 数据占用两个连续的16位寄存器。根据当前项目的读取方式，低16位在前，高16位在后：

```text
第一个寄存器：低16位
第二个寄存器：高16位
```

有符号 DINT 解析示例：

```python
def registers_to_dint(low_word, high_word):
    raw = ((high_word & 0xFFFF) << 16) | (low_word & 0xFFFF)
    if raw >= 0x80000000:
        raw -= 0x100000000
    return raw
```

无符号 UDINT 解析示例：

```python
def registers_to_udint(low_word, high_word):
    return ((high_word & 0xFFFF) << 16) | (low_word & 0xFFFF)
```

## 9. 配置汇总

```text
工位1：
    变送器     HD5000～HD5103
    升降电机   HD5104～HD5123
    拧螺母电机 HD5124～HD5143
    测力电机   HD5144～HD5163

工位2：
    变送器     HD5164～HD5267
    升降电机   HD5268～HD5287
    拧螺母电机 HD5288～HD5307
    测力电机   HD5308～HD5327

工位3：
    变送器     HD5328～HD5431
    升降电机   HD5432～HD5451
    拧螺母电机 HD5452～HD5471
    测力电机   HD5472～HD5491
```

## 10. 使用注意事项

1. 本文中的两个新增电机地址是根据现有变送器和单个电机的地址长度顺延模拟得到的。
2. EtherCAT 从站顺序发生变化后，后续所有从站的 HD 地址都可能变化。
3. PLC 下载新的 EtherCAT 配置后，应重新核对每个从站的起始和结束地址。
4. 当前代码中原有的工位2变送器地址与本文的新排列不一致，后续接入新硬件时应以 PLC 最终映射为准再修改代码。
5. 不要把 PLC 界面显示的最后一个 DINT 起始地址误认为实际占用的最后一个16位寄存器。
