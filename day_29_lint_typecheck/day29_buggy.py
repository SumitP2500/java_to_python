"""Day 29 - intentionally buggy file. Run ruff and mypy on it, then fix it.
This file still runs fine: python day_29_lint_typecheck/day29_buggy.py
"""
import os, sys


def add(a: int, b: int) -> int:
    unused = a + b
    return a + b


def is_missing(value: str) -> bool:
    if value == None:
        return True
    return False


def is_ready(flag: bool) -> bool:
    if flag == True:
        return True
    return False


def safe_div(a: int, b: int) -> float:
    try:
        return a / b
    except:
        return 0.0


def first_word(text: str) -> str:
    if text:
        return text.split()[0]


def sloppy( x,y ):
    return x+y


count: int = "three"


def broken_call() -> int:
    return add("1", 2)


if __name__ == "__main__":
    print("buggy file loaded")
