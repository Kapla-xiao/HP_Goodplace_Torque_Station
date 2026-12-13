from dataclasses import dataclass

@dataclass(frozen=True)
class CalibrationReading:
    value: float
    unit: str
    decimals: int
    stable: bool
