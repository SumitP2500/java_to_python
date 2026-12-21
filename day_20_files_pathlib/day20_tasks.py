"""Day 20 tasks - Files, pathlib, json, csv. Fill in each TODO, then run:
    python day_20_files_pathlib/day20_tasks.py
Every task that touches disk receives `tmp` (a Path to a temporary folder that is
deleted automatically at the end) - so nothing outside it is ever modified.
"""
import csv
import json
import tempfile
from pathlib import Path

CSV_TEXT = "name,qty,price\npen,4,2.5\nbook,1,10\n"


# ---------- Warm-ups ----------

def task1_path_basics():
    # TODO: p = Path("data") / "reports" / "q1.csv"
    #       print p.name, p.stem, p.suffix, p.parent.as_posix()
    # Expected: q1.csv q1 .csv data/reports
    pass


def task2_read_write_text(tmp: Path):
    # TODO: f = tmp / "hello.txt"; f.write_text("hello\nworld\n", encoding="utf-8")
    #       print f.read_text(encoding="utf-8").splitlines()
    # Expected: ['hello', 'world']
    pass


def task3_mkdir_exists(tmp: Path):
    # TODO: (tmp / "a" / "b").mkdir(parents=True, exist_ok=True)
    #       print (tmp/"a"/"b").is_dir(), (tmp/"nope").exists()
    # Expected: True False
    pass


def task4_json_roundtrip(tmp: Path):
    # TODO: write {"name": "app", "debug": True, "port": 8080} to tmp/"cfg.json" (json.dumps, indent=2)
    #       read it back with json.loads(f.read_text()); print cfg["port"], cfg["debug"]
    # Expected: 8080 True
    pass


# ---------- Deeper problems ----------

def task5_csv_read(tmp: Path):
    # TODO: write CSV_TEXT to tmp/"orders.csv"; read with csv.DictReader (open(..., newline=""))
    #       print number of rows and sum of int(qty) * float(price)
    # Expected: 2 20.0
    pass


def task6_csv_transform(tmp: Path):
    # TODO: read tmp/"orders.csv" (write CSV_TEXT first), add column "total" = float(qty) * float(price),
    #       write to tmp/"out.csv" with csv.DictWriter (fieldnames = old + ["total"], newline="")
    #       print out.read_text().splitlines()
    # Expected: ['name,qty,price,total', 'pen,4,2.5,10.0', 'book,1,10,10.0']
    pass


def task7_glob(tmp: Path):
    # TODO: create a.txt ("x"), b.txt ("xx"), c.log ("y"), sub/d.txt ("xxx")  (mkdir sub first)
    #       print sorted names of tmp.glob("*.txt"), sorted names of tmp.rglob("*.txt"),
    #       and total of f.stat().st_size over rglob("*.txt")
    # Expected: ['a.txt', 'b.txt'] ['a.txt', 'b.txt', 'd.txt'] 6
    pass


def load_config(path: Path) -> dict:
    # TODO: dispatch on path.suffix:
    #   ".json" -> json.loads(path.read_text(encoding="utf-8"))
    #   ".toml" -> import tomllib INSIDE this branch (3.11+ only), tomllib.loads(text)
    #              if ImportError: raise RuntimeError("tomllib needs Python 3.11+")
    #   else    -> raise ValueError(f"unsupported config type: {path.suffix}")
    pass


def task8_config_loader(tmp: Path):
    # TODO: write tmp/"config.json" = {"app": {"name": "demo", "retries": 3}}
    #       cfg = load_config(...); print cfg["app"]["name"], cfg["app"].get("timeout", 30)
    #       try load_config(tmp / "config.yaml") -> catch ValueError, print the message
    #       optional: write tmp/"config.toml" with '[app]\nname = "demo"\n' and load it:
    #           print "toml: demo" on 3.11+, or "toml: skipped (needs 3.11+)" on RuntimeError
    # Expected: demo 30 | unsupported config type: .yaml | toml: demo (or toml: skipped ...)
    pass


if __name__ == "__main__":
    print("--- task1_path_basics ---")
    task1_path_basics()
    tasks_with_tmp = (task2_read_write_text, task3_mkdir_exists, task4_json_roundtrip,
                      task5_csv_read, task6_csv_transform, task7_glob, task8_config_loader)
    for task in tasks_with_tmp:
        print(f"--- {task.__name__} ---")
        with tempfile.TemporaryDirectory() as d:   # fresh folder per task
            task(Path(d))
