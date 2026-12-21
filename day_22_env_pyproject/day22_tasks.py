"""Day 22 tasks - venv, pyproject.toml, dependency pinning. Fill in each TODO, then run:
    python day_22_env_pyproject/day22_tasks.py
Also do the COMMAND parts of the readme in a terminal. These stubs never touch the network and
never install anything; they only inspect the interpreter and read the pyproject.toml next to this file.
"""
import re
import sys
from importlib import metadata
from pathlib import Path

PYPROJECT = Path(__file__).parent / "pyproject.toml"


# ---------- Warm-ups ----------

def task1_python_version():
    # TODO: print(sys.version_info >= (3, 9)) and print(sys.version_info.major)
    # Expected: True | 3
    pass


def in_venv() -> bool:
    # TODO: a venv is active when sys.prefix differs from sys.base_prefix
    return False


def task2_in_venv():
    # TODO: print(in_venv())
    # Expected: False with the system Python; True after `.venv\Scripts\Activate.ps1`
    pass


def task3_executable():
    # TODO: print(Path(sys.executable).stem.lower().startswith("python"))
    #       then print sys.executable and check by eye whether it points into your .venv folder
    # Expected: True
    pass


def installed_version(name: str):
    # TODO: return metadata.version(name); on metadata.PackageNotFoundError return None
    return None


def task4_metadata():
    # TODO: print(installed_version("no-such-package-xyz")) and print(installed_version("pip") is not None)
    # Expected: None | True
    pass


# ---------- Deeper problems ----------

def pyproject_checks(text: str) -> dict:
    # TODO: return {"build_system": ..., "project": ..., "requires_python": ...} as booleans:
    #   build_system    -> a line equal to "[build-system]" (after strip) exists
    #   project         -> a line equal to "[project]" exists
    #   requires_python -> a line that starts with "requires-python" exists (comments do NOT count)
    return {}


def task5_check_template():
    # TODO: edit pyproject.toml (add requires-python), then print(pyproject_checks(PYPROJECT.read_text(encoding="utf-8")))
    # Expected after you finish the template:
    #   {'build_system': True, 'project': True, 'requires_python': True}
    pass


def read_project_field(text: str, field: str):
    # TODO: regex  rf'^{field}\s*=\s*"([^"]*)"'  with re.MULTILINE; return group(1) or None
    #       (commented lines start with "#", so ^ + field will not match them)
    return None


def task6_read_name_version():
    # TODO: text = PYPROJECT.read_text(encoding="utf-8")
    #       print(read_project_field(text, "name"), read_project_field(text, "version"))
    # Expected after filling the template: java-to-python 0.1.0
    pass


def parse_requirement(spec: str) -> tuple:
    # TODO: split "requests>=2.31,<3" into ("requests", ">=2.31,<3"); no specifier -> ""
    #       Hint: re.match(r"^([A-Za-z0-9._-]+)\s*(.*)$", spec.strip())
    return ()


def is_pinned(spec: str) -> bool:
    # TODO: True only for an exact pin, i.e. the specifier part starts with "=="
    return False


def task7_requirements():
    # TODO: print(parse_requirement("requests>=2.31,<3"), parse_requirement("pytest==8.2.0"), parse_requirement("rich"))
    #       print(is_pinned("pytest==8.2.0"), is_pinned("requests>=2.31"))
    # Expected: ('requests', '>=2.31,<3') ('pytest', '==8.2.0') ('rich', '')
    #           True False
    pass


def doctor(version_info, prefix, base_prefix, min_version=(3, 10)) -> list:
    # TODO: return a list of problem strings (empty list = healthy):
    #   if tuple(version_info[:2]) < min_version -> f"python {v[0]}.{v[1]} < required {m[0]}.{m[1]}"
    #   if prefix == base_prefix                 -> "not inside a virtual environment"
    #   (version problem first)
    return []


def task8_doctor():
    # TODO: print(doctor((3, 9, 1), "C:/py", "C:/py"))
    #       print(doctor((3, 12, 0), "C:/proj/.venv", "C:/py"))
    #       finally run it on your real interpreter: print(doctor(sys.version_info, sys.prefix, sys.base_prefix))
    # Expected: ['python 3.9 < required 3.10', 'not inside a virtual environment']
    #           []
    #           (third line depends on your environment)
    pass


if __name__ == "__main__":
    for task in (task1_python_version, task2_in_venv, task3_executable, task4_metadata,
                 task5_check_template, task6_read_name_version, task7_requirements, task8_doctor):
        print(f"--- {task.__name__} ---")
        task()
