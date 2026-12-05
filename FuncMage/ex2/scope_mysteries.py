#!/usr/bin/env python3
from typing import Callable


def mage_counter() -> Callable:
    count = 0
    def counter() -> int:
        nonlocal count
        count += 1
        return count
    return counter


def spell_accumulator(initial_power: int) -> Callable:
    total_power = initial_power
    def accumulator(adder: int) -> int:
        nonlocal total_power
        total_power += adder
        return total_power
    return accumulator


def enchantment_factory(enchantment_type: str) -> Callable:
    def enchanter(item_name: str) -> str:
        return f"{enchantment_type} {item_name}"
    return enchanter


def memory_vault() -> dict[str, Callable]:
    memory = {}
    def store(key: str, value: int):
        memory[key] = value
    def recall(key: str) -> int | str:
        if key in memory:
            return memory[key]
        return "Memory not found"
    return {'store': store, 'recall': recall}


def main():
    print("\nTesting mage counter...")
    counter_a = mage_counter()
    counter_b = mage_counter()
    print(f"counter_a call 1: {counter_a()}")
    print(f"counter_a call 2: {counter_a()}")
    print(f"counter_b call 1: {counter_b()}")

    print("\nTesting spell accumulator...")
    accumulator = spell_accumulator(100)
    print(f"Base 100, add 20: {accumulator(20)}")
    print(f"Base 100, add 30: {accumulator(30)}")

    print("\nTesting enchantment factory...")
    enchanter_a = enchantment_factory("Flaming")
    enchanter_b = enchantment_factory("Frozen")
    print(enchanter_a("Sword"))
    print(enchanter_b("Shield"))

    print("\nTesting memory vault...")
    vault = memory_vault()
    vault["store"]("secret", 42)
    print("Store 'secret' = 42")
    print(f"Recall 'secret': {vault['recall']('secret')}")
    print(f"Recall 'unknown': {vault['recall']('unknown')}")


if __name__ == "__main__":
    main()
