from typing import Callable, Dict, Tuple

Solver = Callable[[str], str]  # (str) -> string

REGISTRY: Dict[Tuple[int, int], Solver] = {}

def register(day: int, part: int):
    def deco(fn: Solver):
        REGISTRY[(day, part)] = fn
        print(f"Registered soln for day {day} pt {part}")
        return fn
    return deco

def run(day: int, part: int, raw: str) -> str:
    try:
        return REGISTRY[(day, part)](raw)
    except KeyError:
        return f"Not implemented: Day {day} Part {part}"

def available_days() -> list[int]:
    return sorted( set(d for (d, _) in REGISTRY) )

def parts_for_day(day: int) -> list[int]:
    return sorted( set(p for (d, p) in REGISTRY if d == day) )