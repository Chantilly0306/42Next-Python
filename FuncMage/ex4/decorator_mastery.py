#!/usr/bin/env python3
from functools import wraps
from typing import Callable, Any
import time


def spell_timer(func: Callable) -> Callable:
    @wraps(func)
    def execution_time(*args, **kwargs) -> Any:
        print(f"Casting {func.__name__}...")
        start = time.time()
        result = func(*args, **kwargs)
        end = time.time()
        elapsed = end - start
        print(f"Spell completed in {elapsed:.3f} seconds")
        return result
    return execution_time


def power_validator(min_power: int) -> Callable:
    def decorator(func: Callable) -> Callable:
        @wraps(func)
        def wrapper(*args, **kwargs):
            if kwargs.get("power") is None and args:
                power = args[-1]
            else:
                power = kwargs.get("power")
            if power >= min_power:
                return func(*args, **kwargs)
            else:
                return "Insufficient power for this spell"
        return wrapper
    return decorator


def retry_spell(max_attempts: int) -> Callable:
    def decorator(func: Callable) -> Callable:
        @wraps(func)
        def wrapper(*args, **kwargs):
            for attempt in range(1, max_attempts + 1):
                try:
                    return func(*args, **kwargs)
                except ZeroDivisionError:
                    if attempt < max_attempts:
                        print(
                            "Spell failed, retrying... (attempt "
                            f"{attempt}/{max_attempts})"
                        )
                    else:
                        return f"Spell casting failed after {attempt} attempts"
        return wrapper
    return decorator


class MageGuild:
    @staticmethod
    def validate_mage_name(name: str) -> bool:
        return len(name) >= 3 and name.replace(' ', '').isalpha()

    @power_validator(min_power=10)
    def cast_spell(self, spell_name: str, power: int) -> str:
        return f"Successfully cast {spell_name} with {power} power"


def fibonacci(n: int) -> int:
    if n <= 1:
        return n
    return fibonacci(n - 1) + fibonacci(n - 2)


@power_validator(min_power=10)
def fireball(power):
    return f"Fireball damage: {power}"


@retry_spell(max_attempts=3)
def casting_spell(devisor: int) -> str:
    10 / devisor
    return "Waaaaaaagh spelled !"


def main():
    print("\nTesting spell timer...")
    fibonacci_time = spell_timer(fibonacci)
    print(f"Result: {fibonacci_time(25)}")

    print("\nTesting power validator...")
    print(fireball(power=20))
    print(fireball(power=5))

    print("\nTesting retrying spell...")
    print(casting_spell(0))
    print(casting_spell(2))

    print("\nTesting MageGuild...")
    print(MageGuild.validate_mage_name("Mer lin"))
    print(MageGuild.validate_mage_name("Merlin123"))
    lightning = MageGuild()
    print(lightning.cast_spell("Lightning", 15))
    print(lightning.cast_spell("Lightning", 5))
    print()


if __name__ == "__main__":
    main()
