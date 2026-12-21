"""Day 29 tasks - Lint & type-check. Nothing to code here: this file just prints the
commands for each task. Run them in PowerShell from the repo root and compare with the
Expected output in readme.md.
    python day_29_lint_typecheck/day29_tasks.py
"""

COMMANDS = {
    "task1_install": [
        "pip install ruff mypy",
        "ruff --version",
        "mypy --version",
    ],
    "task2_ruff_check": [
        "ruff check --select E,F --output-format=concise day_29_lint_typecheck/day29_buggy.py",
    ],
    "task3_ruff_fix_on_copy": [
        "copy day_29_lint_typecheck/day29_buggy.py day_29_lint_typecheck/day29_fixed.py",
        "ruff check --select E,F --fix day_29_lint_typecheck/day29_fixed.py",
    ],
    "task4_ruff_format": [
        "ruff format --diff day_29_lint_typecheck/day29_fixed.py",
        "ruff format day_29_lint_typecheck/day29_fixed.py",
    ],
    "task5_mypy": [
        "mypy day_29_lint_typecheck/day29_buggy.py",
    ],
    "task6_mypy_strict": [
        "mypy --strict day_29_lint_typecheck/day29_buggy.py",
    ],
    "task7_fix_everything": [
        "# edit day29_fixed.py by hand until all three are clean:",
        "ruff check --select E,F day_29_lint_typecheck/day29_fixed.py",
        "ruff format --check day_29_lint_typecheck/day29_fixed.py",
        "mypy --strict day_29_lint_typecheck/day29_fixed.py",
    ],
    "task8_earlier_days": [
        "ruff check --select E,F --statistics day_01_conditions_loops day_05_functions_args",
        "ruff check --select E,F --statistics .",
        "mypy day_05_functions_args/day05_tasks.py",
    ],
}


if __name__ == "__main__":
    for name, commands in COMMANDS.items():
        print(f"--- {name} ---")
        for command in commands:
            print(f"  {command}")
