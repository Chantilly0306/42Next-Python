#!/usr/bin/env python3
from typing import Callable, Any
from functools import reduce, partial, lru_cache, singledispatch
import operator


spell_powers = [2, 3, 5]
operations = ['add', 'multiply', 'max', 'min']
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
        return max(spells)
    elif operation == "min":
        return min(spells)
    else:
        raise ValueError(f"Use {operations} as the operation")


def partial_enchanter(base_enchantment: Callable) -> dict[str, Callable]:
    return {
        "lightning": partial(base_enchantment, 50, "lightning"),
        "shadow": partial(base_enchantment, 35, "shadow"),
        "wind": partial(base_enchantment, 12, "wind")
    }


@lru_cache
def memoized_fibonacci(n: int) -> int:
    if n <= 1:
        return n
    return memoized_fibonacci(n - 1) + memoized_fibonacci(n - 2)


def spell_dispatcher() -> Callable[[Any], str]:
    @singledispatch
    def dispatcher(spell: Any) -> str:
        return "Unknown spell type"

    @dispatcher.register
    def _(spell: int) -> str:
        return f"{spell} damage"

    @dispatcher.register
    def _(spell: str) -> str:
        return spell

    @dispatcher.register
    def _(spell: list) -> str:
        return f"{len(spell)} spells"

    return dispatcher


def base_enchantment(power: int, element: str, target: str) -> str:
        return f"Enchanting {power} power {element} attack on the {target}!"


def main():
    print("\nTesting spell reducer...")
    print(spell_reducer(spell_powers, operations[0]))
    print(spell_reducer(spell_powers, operations[1]))
    print(spell_reducer(spell_powers, operations[2]))
    print(spell_reducer(spell_powers, operations[3]))

    print("\nTesting partial enchanter...")
    enchanter = partial_enchanter(base_enchantment)
    print(enchanter["lightning"]("sword"))
    print(enchanter["lightning"]("shield"))
    print(enchanter["shadow"]("armor"))
    print(enchanter["shadow"]("bow"))
    print(enchanter["wind"]("king"))
    print(enchanter["wind"]("knight"))

    print("\nTesting memoized fibonacci...")
    print(f"Fib(0): {memoized_fibonacci(0)}")
    print(f"Fib(1): {memoized_fibonacci(1)}")
    print(f"Fib(10): {memoized_fibonacci(10)}")
    print(f"Fib(15): {memoized_fibonacci(15)}")
    # print(memoized_fibonacci.cache_info())

    print("\nTesting spell dispatcher...")
    dispatcher = spell_dispatcher()
    print(f"Damage spell: {dispatcher(42)}")
    print(f"Enchantment: {dispatcher('fireball')}")
    print(f"Multi-cast: {dispatcher(spell_powers)}")
    print(dispatcher(4.2))
    print()


if __name__ == "__main__":
    main()
