#!/usr/bin/env python3
from typing import Callable


test_values = [13, 19, 16]
test_targets = ['Dragon', 'Goblin', 'Wizard', 'Knight']


def spell_combiner(spell1: Callable, spell2: Callable) -> Callable:
    def combined(target: str, power: int) -> tuple:
        return (spell1(target, power), spell2(target, power))
    return combined


def power_amplifier(base_spell: Callable, multiplier: int) -> Callable:
    def amplified_spell(target: str, power: int) -> str:
        return f"Amplified: {base_spell(target, power * multiplier)}"
    return amplified_spell


def conditional_caster(condition: Callable, spell: Callable) -> Callable:
    def casting(target: str, power: int) -> str:
        if condition(target, power):
            return spell(target, power)
        return "Spell fizzled"
    return casting


def spell_sequence(spells: list[Callable]) -> Callable:
    def casting_spell(target: str, power: int) -> list[str]:
        casting = []
        for spell in spells:
            casting.append(spell(target, power))
        return casting
    return casting_spell


def fireball(target: str, power: int) -> str:
    return f"Fireball hits {target} with {power} damage"


def heal(target: str, power: int) -> str:
    return f"Heals restores {target} for {power} HP"


def ice_blast(target: str, power: int) -> str:
    return f"Ice blast hits {target} with {power} damage"


def is_strong_enough(target: str, power: int) -> bool:
    return power >= 50


def main():
    print("\nTesting spell combiner...")
    combined = spell_combiner(fireball, heal)
    result = combined("Dragon", 15)
    print(f"Combined spell result: {result[0]}, {result[1]}")

    print("\nTesting power amplifier...")
    mega_fireball = power_amplifier(fireball, 3)
    print(mega_fireball("Goblin", 10))

    print("\nTesting conditional caster...")
    larger_power = conditional_caster(is_strong_enough, fireball)
    print(larger_power("Dragon", 80))
    smaller_power = conditional_caster(is_strong_enough, fireball)
    print(smaller_power("Dragon", 40))

    print("\nTesting spell sequence...")
    sequence = spell_sequence([fireball, heal, ice_blast])
    result = sequence("Dragon", 50)
    for res in result:
        print(res)


if __name__ == "__main__":
    main()
