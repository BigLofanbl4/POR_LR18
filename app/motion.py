"""Straight-line controller. Units: metres, seconds."""

from math import isfinite


def speed(position: float, goal: float = 1.0) -> float:
    if not isfinite(position) or not isfinite(goal):
        raise ValueError("Invalid coordinate")
    remaining = goal - position
    if remaining <= 0.015:
        return 0.0
    return min(0.20, remaining * 2)


def passed(x: float, y: float, seconds: float) -> bool:
    return abs(1 - x) <= 0.03 and abs(y) <= 0.05 and 0 < seconds <= 15
