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
            if kwargs.get("power") >= min_power:
                return func(*args, **kwargs)
            else:
                return "Insufficient power for this spell"
        return wrapper
    return decorator


# def retry_spell(max_attempts: int) -> Callable


# class MageGuild:
#     @staticmethod
#     def validate_mage_name(name: str) -> bool
#     def cast_spell(self, spell_name: str, power: int) -> str


def fibonacci(n: int) -> int:
    if n <= 1:
        return n
    return fibonacci(n - 1) + fibonacci(n - 2)


@power_validator(min_power=10)
def fireball(power):
    return f"Fireball damage: {power}"


def main():
    print("\nTesting spell timer...")
    fibonacci_time = spell_timer(fibonacci)
    print(f"Result: {fibonacci_time(25)}")

    print("\nTesting power validator...")
    print(fireball(power=20))
    print(fireball(power=5))
    print("\nTesting retrying spell...")
    print("\nTesting MageGuild...")


if __name__ == "__main__":
    main()
