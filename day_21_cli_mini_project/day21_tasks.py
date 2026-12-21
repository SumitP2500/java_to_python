"""Day 21 tasks - CLI mini project with argparse. Fill in each TODO, then run:
    python day_21_cli_mini_project/day21_tasks.py
Every parser is tested by passing an explicit argv LIST to parse_args(...) - no real command line needed.
Error messages meant for the user go to stderr, so they may appear between the expected stdout lines.
"""
import argparse
import json
import sys
import tempfile
from pathlib import Path

LEVELS = ["DEBUG", "INFO", "WARN", "ERROR"]   # lowest -> highest severity

SAMPLE_LINES = [
    "INFO server started",
    "DEBUG cache miss",
    "WARN disk 91%",
    "ERROR db timeout",
    "ERROR disk full",
]


# ---------- Warm-ups ----------

def build_greet_parser() -> argparse.ArgumentParser:
    # TODO: ArgumentParser(description="Greeter"); add positional "name"; add "--greeting" default "Hello"
    return argparse.ArgumentParser()


def task1_positional_and_option():
    # TODO: for argv in (["Asha"], ["Asha", "--greeting", "Hi"]):
    #           ns = build_greet_parser().parse_args(argv); print(f"{ns.greeting}, {ns.name}!")
    # Expected: Hello, Asha! | Hi, Asha!
    pass


def build_flag_parser() -> argparse.ArgumentParser:
    # TODO: "--verbose"/"-v" action="store_true"; "--count"/"-n" type=int default=1
    return argparse.ArgumentParser()


def task2_flags():
    # TODO: ns = build_flag_parser().parse_args(["-v", "-n", "3"]); print(ns.verbose, ns.count)
    #       ns = build_flag_parser().parse_args([]);                print(ns.verbose, ns.count)
    # Expected: True 3 | False 1
    pass


def build_port_parser() -> argparse.ArgumentParser:
    # TODO: "--port" with type=int
    return argparse.ArgumentParser()


def task3_bad_input_exits():
    # TODO: try: build_port_parser().parse_args(["--port", "abc"])
    #       except SystemExit as e: print(e.code)      # argparse prints usage to stderr, then exits
    # Expected: 2
    pass


def main_n(argv=None) -> int:
    # TODO: parser with "--n" type=int required; parse_args(argv)
    #       if ns.n < 0: print("error: n must be >= 0", file=sys.stderr); return 1
    #       print(f"n={ns.n}"); return 0
    return 0


def task4_exit_codes():
    # TODO: print(main_n(["--n", "5"]), main_n(["--n", "-1"]))
    # Expected stdout: n=5 | 0 1      (the error line goes to stderr)
    pass


# ---------- Deeper problems ----------

def run_calc(argv) -> int:
    # TODO: subcommands "add" and "mul", each with two int positionals "a" and "b"
    #   parser = argparse.ArgumentParser(prog="calc")
    #   sub = parser.add_subparsers(dest="cmd", required=True)
    #   p = sub.add_parser("add"); p.add_argument("a", type=int); p.add_argument("b", type=int)
    #   ... same for "mul"; then return a+b or a*b depending on ns.cmd
    return 0


def task5_subcommands():
    # TODO: print(run_calc(["add", "2", "3"]), run_calc(["mul", "4", "5"]))
    # Expected: 5 20
    pass


def build_multi_parser() -> argparse.ArgumentParser:
    # TODO: "--level" choices=LEVELS default "INFO"; "--tag" action="append";
    #       positional "files" with nargs="+"
    return argparse.ArgumentParser()


def task6_choices_nargs_append():
    # TODO: ns = build_multi_parser().parse_args(
    #           ["--level", "WARN", "--tag", "a", "--tag", "b", "x.log", "y.log"])
    #       print(ns.level, ns.tag, ns.files)
    # Expected: WARN ['a', 'b'] ['x.log', 'y.log']
    pass


def filter_lines(lines, level="DEBUG", contains=None):
    # TODO: keep lines whose first word is a level >= `level` (use LEVELS.index);
    #       if contains is given, also require it to be in the line. Return a list.
    return []


def task7_filter_core():
    # TODO: print(filter_lines(SAMPLE_LINES, "WARN"))
    #       print(filter_lines(SAMPLE_LINES, "ERROR", contains="disk"))
    # Expected: ['WARN disk 91%', 'ERROR db timeout', 'ERROR disk full']
    #           ['ERROR disk full']
    pass


def logtool_main(argv=None) -> int:
    # TODO: usage: logtool FILE [--level L] [--contains TEXT] [--json] [--count]
    #   - FILE missing -> print(f"error: file not found: {name}", file=sys.stderr); return 1
    #   - lines = Path(file).read_text(encoding="utf-8").splitlines(); result = filter_lines(...)
    #   - --count -> print(len(result)); --json -> print(json.dumps([{"level": l, "msg": m}, ...]))
    #     (split each line once on the first space); otherwise print each line. Return 0.
    return 0


def task8_full_tool():
    # TODO: write SAMPLE_LINES (joined by "\n") into a file inside a TemporaryDirectory, then call
    #   codes = [logtool_main([path, "--level", "WARN"]),
    #            logtool_main([path, "--level", "ERROR", "--json"]),
    #            logtool_main([path, "--count"]),
    #            logtool_main(["missing.log"])]
    #   print("codes:", *codes)
    # Expected stdout:
    #   WARN disk 91%
    #   ERROR db timeout
    #   ERROR disk full
    #   [{"level": "ERROR", "msg": "db timeout"}, {"level": "ERROR", "msg": "disk full"}]
    #   5
    #   codes: 0 0 0 1
    pass


if __name__ == "__main__":
    for task in (task1_positional_and_option, task2_flags, task3_bad_input_exits, task4_exit_codes,
                 task5_subcommands, task6_choices_nargs_append, task7_filter_core, task8_full_tool):
        print(f"--- {task.__name__} ---")
        task()
    # In a real tool the entry point is:  sys.exit(logtool_main())
