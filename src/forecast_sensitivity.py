"""Sensitivity helper for conditional AI milestone gaps.

This is a planning toy model, not a forecast. It shows how a baseline
month gap changes under progress multipliers.
"""
from dataclasses import dataclass


@dataclass(frozen=True)
class Scenario:
    name: str
    baseline_months: float
    multiplier: float

    def adjusted_months(self) -> float:
        if self.baseline_months < 0:
            raise ValueError("baseline_months must be non-negative")
        if self.multiplier <= 0:
            raise ValueError("multiplier must be positive")
        return self.baseline_months / self.multiplier


def sensitivity_table(baseline_months: float, multipliers: list[float]) -> list[dict]:
    return [
        {
            "multiplier": m,
            "adjusted_months": round(Scenario("scenario", baseline_months, m).adjusted_months(), 2),
        }
        for m in multipliers
    ]


if __name__ == "__main__":
    for row in sensitivity_table(13, [0.5, 1.0, 2.0, 4.0]):
        print(row)
