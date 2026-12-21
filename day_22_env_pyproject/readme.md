# Day 22 — Virtual Environments & pyproject.toml

## Goal
Replace `pom.xml`/`build.gradle` and the shared JDK/classpath with a per-project virtual environment (`venv` / `uv`), a `pyproject.toml`, and dependency pinning.

## Files

| File | Purpose |
| :--- | :--- |
| `pyproject.toml` | Template you complete (tasks 5, 6). |
| `day22_tasks.py` | Starter stubs that inspect the interpreter and read the template. No network, no installs. |

## Java-to-Python Mapping

| Java | Python |
| :--- | :--- |
| `pom.xml` / `build.gradle` | `pyproject.toml` |
| `<dependencies>` | `[project] dependencies = [...]` |
| `<scope>test</scope>` | `[project.optional-dependencies] dev = [...]` |
| `<properties>` Java version | `requires-python = ">=3.10"` |
| Maven Central | PyPI |
| `~/.m2` shared by all projects | one `.venv/` folder per project |
| `JAVA_HOME` / `jenv` | the interpreter inside `.venv` |
| `mvn dependency:tree` | `pip list`, `uv tree` |
| lock / BOM versions | `requirements.txt` (`pip freeze`) or `uv.lock` |
| `mvn package` | `python -m build` (builds wheel + sdist) |
| `Main-Class` in manifest | `[project.scripts] name = "pkg.mod:func"` |

Rules: never install into the system Python — create a venv first. `.venv/` goes into `.gitignore`; `pyproject.toml` and the lock file are committed. Activate (PowerShell): `.venv\Scripts\Activate.ps1`; deactivate with `deactivate`.
**Version specifiers:** `==1.2.3` exact pin; `>=1.2,<2` compatible range; `~=1.2` means `>=1.2,<2.0`. Apps pin exactly (lock file); libraries use ranges.
**Pitfalls:** forgetting to activate (packages land in the global Python); running `pip` instead of `python -m pip` (may hit another interpreter); PowerShell may block activation — `Set-ExecutionPolicy -Scope Process RemoteSigned`.

## Java vs Python Snippets

**Dependencies (tasks 5, 6, 7)**
```xml
<project>
  <groupId>com.example</groupId>
  <artifactId>java-to-python</artifactId>
  <version>0.1.0</version>
  <properties><maven.compiler.release>21</maven.compiler.release></properties>
  <dependencies>
    <dependency>
      <groupId>org.junit.jupiter</groupId>
      <artifactId>junit-jupiter</artifactId>
      <version>5.10.2</version>
      <scope>test</scope>
    </dependency>
  </dependencies>
</project>
```
```toml
[build-system]
requires = ["setuptools>=68"]
build-backend = "setuptools.build_meta"

[project]
name = "java-to-python"
version = "0.1.0"
requires-python = ">=3.10"
dependencies = ["requests>=2.31,<3"]

[project.optional-dependencies]
dev = ["pytest>=8"]
```

**Isolated environment (tasks 2, 3) — commands**
```bash
# Java: one JDK, deps resolved per project from ~/.m2
mvn dependency:tree
```
```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1          # prompt shows (.venv)
python -m pip install --upgrade pip
python -m pip install -e ".[dev]"   # editable install of this project + dev extras
python -m pip freeze > requirements.txt
deactivate
```

**Same with uv (a fast pip + venv + lock tool)**
```powershell
uv init                  # creates pyproject.toml
uv add requests          # edits pyproject.toml, creates .venv and uv.lock
uv add --dev pytest
uv sync                  # make .venv match the lock file
uv run python app.py     # run inside the venv without activating
```

**Detecting the environment (tasks 2, 4)**
```java
System.out.println(System.getProperty("java.version"));
System.out.println(System.getProperty("java.home"));
```
```python
import sys
from importlib import metadata

print(sys.version_info[:2])                 # (3, 10)
print(sys.prefix != sys.base_prefix)        # True inside a venv
print(sys.executable)                       # interpreter actually running
print(metadata.version("pip"))              # installed package version
```

**Reading a requirement string (task 7)**
```java
// Maven: <version>[2.31,3)</version>  -> range;   <version>5.10.2</version> -> soft pin
String[] gav = "org.junit:junit:5.10.2".split(":");
```
```python
import re
name, spec = re.match(r"^([A-Za-z0-9._-]+)\s*(.*)$", "requests>=2.31,<3").groups()
# name == "requests", spec == ">=2.31,<3"
```

## Tasks

1. **Version** — print `sys.version_info >= (3, 9)` and `sys.version_info.major`.
   Expected: `True`, `3`.
2. **Venv?** — `in_venv()` = `sys.prefix != sys.base_prefix`. First create and activate `.venv` (commands above) and run the file both ways.
   Expected: `False` with system Python, `True` inside `.venv`.
3. **Interpreter** — print `Path(sys.executable).stem.lower().startswith("python")`, then print `sys.executable` and check it points into `.venv` when active.
   Expected: `True`.
4. **Metadata** — `installed_version(name)` via `importlib.metadata` (return `None` on `PackageNotFoundError`). Print `installed_version("no-such-package-xyz")` and `installed_version("pip") is not None`.
   Expected: `None`, `True`.
5. **Template check** — complete `pyproject.toml` (add `requires-python = ">=3.10"`, `dependencies = []`, a `dev` optional-dependency of `pytest>=8`). `pyproject_checks(text)` returns three booleans.
   Expected: `{'build_system': True, 'project': True, 'requires_python': True}`.
6. **Read fields** — set `name = "java-to-python"` and `version = "0.1.0"`; extract them with `read_project_field` (regex, `re.MULTILINE`).
   Expected: `java-to-python 0.1.0`.
7. **Requirement parser** — `parse_requirement(spec)` -> `(name, specifier)`; `is_pinned(spec)` is true only for `==`.
   Expected: `('requests', '>=2.31,<3') ('pytest', '==8.2.0') ('rich', '')`, then `True False`.
8. **Doctor** — pure function `doctor(version_info, prefix, base_prefix, min_version=(3, 10))` returning a list of problems (version problem first).
   `doctor((3, 9, 1), "C:/py", "C:/py")` -> `['python 3.9 < required 3.10', 'not inside a virtual environment']`;
   `doctor((3, 12, 0), "C:/proj/.venv", "C:/py")` -> `[]`.
   Then run it on your real interpreter (output depends on your setup).

Command practice (no expected output): create `.venv`, activate it, `python -m pip install -e .` once the template is complete, `python -m pip freeze`, `deactivate`; optionally repeat with `uv`.

## Notes

- Tasks 2 and 8 print different values depending on whether a virtual environment is active (`sys.prefix != sys.base_prefix` only inside a venv).
- Stubs never run `pip` or use the network; the command practice is for you to run in the terminal.
- Java snippets in this readme assume Java 17+. Written and checked on Python 3.10.

## Run

```powershell
python day_22_env_pyproject/day22_tasks.py
```

## Done When
- All tasks run and print the expected values
- `.venv/` is not committed (add it to `.gitignore`)
- Commit message starts with `day22`
