#!/usr/bin/env python3
from typing import Callable
from functools import reduce
import operator


spell_powers = [19, 16, 13, 26, 45, 11]
operations = ['add', 'multiply', 'max', 'min']
fibonacci_tests = [20, 14, 13]


def spell_reducer(spells: list[int], operation: str) -> int:
    if not spells:
        return 0
    if operation == "add":
        return reduce(operator.add, spells)
    elif operation == "multiply":
        return reduce(operator.mul, spells)
    elif operation == "max":
        return reduce(operator.max, spells)
    elif operation == "min":
        return reduce(operator.min, spells)
    else:
        try:
            raise ValueError(
                "Use 'add', 'multiply', 'max', 'min' as the operation"
            )
        except Exception as e:
            print(e)


def partial_enchanter(base_enchantment: Callable) -> dict[str, Callable]:
    
def memoized_fibonacci(n: int) -> int
def spell_dispatcher() -> Callable[[Any], str]