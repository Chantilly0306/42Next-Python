#!/usr/bin/env python3
from typing import Callable
from functools import reduce, partial
import operator


spell_powers = [2, 3, 5]
operations = ['add', 'multiply', 'max', 'min']
fibonacci_tests = [20, 14, 13]
ELEMENTS = [
        "fire",
        "ice",
        "lightning",
        "earth",
        "wind",
        "water",
        "light",
        "shadow"]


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
                f"Use {operations} as the operation"
            )
        except Exception as e:
            print(e)
            return 0


def partial_enchanter(base_enchantment: Callable) -> dict[str, Callable]:
    return {
        "lightning": partial(base_enchantment, 50, "lightning"),
        "lightning": partial(base_enchantment, 35, "shadow"),
        "lightning": partial(base_enchantment, 12, "wind")
    }


# def memoized_fibonacci(n: int) -> int
# def spell_dispatcher() -> Callable[[Any], str]


def base_enchantment(power: int, element: str, target: str) -> str:
    return f"Enchanting {power} power {element} attack on {target}!"


def main():
    print("\nTesting spell reducer...")
    print(spell_reducer(spell_powers, operations[0]))
    print(spell_reducer(spell_powers, operations[1]))
    # print(spell_reducer(spell_powers, operations[2]))
    # print(spell_reducer(spell_powers, operations[3]))

    print("\nTesting partial enchanter...")
    enchanter = partial_enchanter(base_enchantment)
    print(enchanter["lightning"]("sword"))
    print(enchanter["lightning"]("shield"))

    print("\nTesting memoized fibonacci...")
    print("\nTesting spell dispatcher...")

if __name__ == "__main__":
    main()
