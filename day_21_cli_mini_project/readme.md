# Day 21 — CLI Mini Project (argparse)

## Goal
Replace Java's `main(String[] args)` + manual parsing with `argparse`, `if __name__ == "__main__":`, and exit codes — and finish by building a small log filter tool.

## Files

| File | Purpose |
| :--- | :--- |
| `day21_tasks.py` | Starter stubs for all tasks below. Fill each `TODO`. Parsers are tested by passing an explicit `argv` list. |

## Java-to-Python Mapping

| Java | Python |
| :--- | :--- |
| `public static void main(String[] args)` | `def main(argv=None)` + `if __name__ == "__main__":` |
| `args[0]`, manual `switch` on flags | `parser.add_argument(...)` |
| picocli / commons-cli | `argparse` (stdlib) |
| `System.exit(1)` | `sys.exit(1)` |
| `System.err.println(...)` | `print(..., file=sys.stderr)` |
| `Integer.parseInt(s)` + try/catch | `type=int` (argparse reports the error) |
| enum of allowed values | `choices=[...]` |
| `String...` trailing args | `nargs="+"` / `nargs="*"` |
| `git commit`-style commands | `add_subparsers(dest="cmd")` |

Rules: `parse_args(argv)` uses `sys.argv[1:]` when `argv` is `None` — pass a list to test. `--dry-run` becomes `ns.dry_run`. Bad input makes argparse print usage to stderr and raise `SystemExit(2)`. Exit code `0` = success, non-zero = failure. `-h/--help` is built in.
**Pattern:** `main(argv=None) -> int` returns the exit code and `sys.exit(main())` runs only in the `__main__` block, so tests can call `main([...])` without killing the process.
**Pitfalls:** all CLI values are strings unless you set `type=`; `store_true` flags default to `False`; options with `nargs="+"` swallow following positionals (put positionals first or use `--`).

## Java vs Python Snippets

**Entry point + manual args (tasks 1, 4)**
```java
public static void main(String[] args) {
    String name = args.length > 0 ? args[0] : "World";
    System.out.println("Hello, " + name + "!");
}
```
```python
import sys

def main(argv=None) -> int:
    argv = sys.argv[1:] if argv is None else argv
    name = argv[0] if argv else "World"
    print(f"Hello, {name}!")
    return 0

if __name__ == "__main__":
    sys.exit(main())
```

**Declarative parsing (tasks 1, 2, 3)**
```java
// picocli
@Command(name = "greet")
class Greet implements Callable<Integer> {
    @Parameters String name;
    @Option(names = {"-g", "--greeting"}, defaultValue = "Hello") String greeting;
    @Option(names = {"-v", "--verbose"}) boolean verbose;
    public Integer call() { System.out.println(greeting + ", " + name + "!"); return 0; }
}
```
```python
import argparse

parser = argparse.ArgumentParser(description="Greeter")
parser.add_argument("name")                                   # positional
parser.add_argument("-g", "--greeting", default="Hello")      # option with value
parser.add_argument("-v", "--verbose", action="store_true")   # boolean flag
ns = parser.parse_args(["Asha", "-v"])
print(ns.greeting, ns.name, ns.verbose)                       # Hello Asha True
```

**Exit codes (task 4)**
```java
if (n < 0) {
    System.err.println("error: n must be >= 0");
    System.exit(1);
}
```
```python
if ns.n < 0:
    print("error: n must be >= 0", file=sys.stderr)
    return 1          # main() returns it; sys.exit(main()) applies it
```

**Subcommands (task 5)**
```java
// git-style: picocli @Command(subcommands = {AddCmd.class, MulCmd.class})
```
```python
parser = argparse.ArgumentParser(prog="calc")
sub = parser.add_subparsers(dest="cmd", required=True)
add = sub.add_parser("add")
add.add_argument("a", type=int)
add.add_argument("b", type=int)
ns = parser.parse_args(["add", "2", "3"])    # ns.cmd == "add", ns.a == 2
```

**choices / nargs / append (task 6)**
```java
enum Level { DEBUG, INFO, WARN, ERROR }
@Option(names = "--level") Level level = Level.INFO;
@Option(names = "--tag") List<String> tags;          // repeatable
@Parameters(arity = "1..*") List<String> files;
```
```python
parser.add_argument("--level", choices=["DEBUG", "INFO", "WARN", "ERROR"], default="INFO")
parser.add_argument("--tag", action="append")        # -> list, None if never given
parser.add_argument("files", nargs="+")              # -> list, at least one
```

**Filtering with a level order (tasks 7, 8)**
```java
List<String> LEVELS = List.of("DEBUG", "INFO", "WARN", "ERROR");
List<String> out = lines.stream()
    .filter(l -> LEVELS.indexOf(l.split(" ", 2)[0]) >= LEVELS.indexOf(min))
    .toList();
```
```python
LEVELS = ["DEBUG", "INFO", "WARN", "ERROR"]
out = [l for l in lines
       if l.split(" ", 1)[0] in LEVELS
       and LEVELS.index(l.split(" ", 1)[0]) >= LEVELS.index(min_level)]
```

## Tasks

1. **Positional + option** — parser with `name` and `--greeting` (default `Hello`). Parse `["Asha"]` and `["Asha", "--greeting", "Hi"]`, print `f"{ns.greeting}, {ns.name}!"`.
   Expected: `Hello, Asha!`, `Hi, Asha!`.
2. **Flags** — `--verbose/-v` (`store_true`) and `--count/-n` (`type=int`, default 1). Parse `["-v", "-n", "3"]` then `[]`; print `verbose count`.
   Expected: `True 3`, `False 1`.
3. **Bad input** — `--port` with `type=int`; parse `["--port", "abc"]`, catch `SystemExit`, print `e.code`.
   Expected: `2` (usage + error go to stderr).
4. **Exit codes** — `main_n(argv)` with required `--n` int: negative -> message on stderr and `return 1`; else print `n=<value>` and `return 0`. Print `main_n(["--n", "5"])`, `main_n(["--n", "-1"])` results.
   Expected stdout: `n=5`, then `0 1`.
5. **Subcommands** — `run_calc(argv)` with `add` and `mul` taking two ints, returning the result.
   `run_calc(["add", "2", "3"])`, `run_calc(["mul", "4", "5"])`. Expected: `5 20`.
6. **choices / nargs / append** — `--level` (choices, default `INFO`), repeatable `--tag`, positional `files` (`nargs="+"`). Parse `["--level", "WARN", "--tag", "a", "--tag", "b", "x.log", "y.log"]`.
   Expected: `WARN ['a', 'b'] ['x.log', 'y.log']`.
7. **Filter core** — pure function `filter_lines(lines, level="DEBUG", contains=None)` keeping lines at or above `level` (and containing `contains`). Use `SAMPLE_LINES`.
   `filter_lines(SAMPLE_LINES, "WARN")` -> `['WARN disk 91%', 'ERROR db timeout', 'ERROR disk full']`;
   `filter_lines(SAMPLE_LINES, "ERROR", contains="disk")` -> `['ERROR disk full']`.
8. **Full tool** — `logtool_main(argv)`: `FILE [--level L] [--contains TEXT] [--json] [--count]`; missing file -> stderr + return `1`. Write `SAMPLE_LINES` to a temp file and call it 4 times (`--level WARN`; `--level ERROR --json`; `--count`; `missing.log`).
   Expected stdout:
   ```
   WARN disk 91%
   ERROR db timeout
   ERROR disk full
   [{"level": "ERROR", "msg": "db timeout"}, {"level": "ERROR", "msg": "disk full"}]
   5
   codes: 0 0 0 1
   ```

## Notes

- Errors from argparse and the tool go to **stderr**, so they can appear in between the stdout lines shown as expected.
- Pass an explicit argv list to `parse_args([...])` to test without a real command line.
- Java snippets in this readme assume Java 17+. Written and checked on Python 3.10.

## Run

```powershell
python day_21_cli_mini_project/day21_tasks.py
```

## Done When
- All tasks run and print the expected values
- Commit message starts with `day21`
