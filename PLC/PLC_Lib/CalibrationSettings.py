from dataclasses import dataclass
from decimal import Decimal, InvalidOperation

from PLC.PLC_Lib.Transmitter_Constants import UNITS, PROTOCOL_DIVISIONS

@dataclass(frozen=True)
class CalibrationSettings:
    station: int
    unit: str
    division: str
    capacity: float

    @property
    def decimals(self):
        return max(0, -Decimal(self.division).as_tuple().exponent)

    def encode(self, value):
        """Integer representation follows decimal places, NOT division count."""
        try:
            number = Decimal(str(value))
            step = Decimal(self.division)
            if not number.is_finite() or number <= 0 or number % step:
                raise ValueError("数值必须大于零，且为所选分度的整数倍。")
            raw = number * (10 ** self.decimals)
            if raw > 8000000:
                raise ValueError("数值超出变送器范围，请减小数值或调整分度。")
            return int(raw)
        except InvalidOperation as exc:
            raise ValueError("请输入有效数值。") from exc

    def validate(self, weight=None):
        if self.station not in (1, 2, 3) or self.unit not in UNITS or self.division not in PROTOCOL_DIVISIONS:
            raise ValueError("标定对象或参数无效。")
        self.encode(self.capacity)
        if weight is not None:
            self.encode(weight)
            if Decimal(str(weight)) > Decimal(str(self.capacity)):
                raise ValueError("砝码值不能超过最大称量。")
