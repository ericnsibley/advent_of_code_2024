from .registry import REGISTRY, register, run, available_days, parts_for_day

# looks like they're not used, but importing them runs the register decorator
from . import (
    day01,
    day02,
    day03,
    day04,
    day05,
    day06
)

__all__ = [
    "REGISTRY",
    "register",
    "run",
    "available_days",
    "parts_for_day",
]