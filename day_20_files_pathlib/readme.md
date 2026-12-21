# Day 20 — Files, pathlib, JSON & CSV

## Goal
Replace `java.nio.file.Path`/`Files`/`Properties` with `pathlib.Path`, `json`, `csv` (and `tomllib` for TOML config on 3.11+).

## Files

| File | Purpose |
| :--- | :--- |
| `day20_tasks.py` | Starter stubs for all tasks below. Fill each `TODO`. Disk tasks run inside a temporary folder that is auto-deleted. |

## Java-to-Python Mapping

| Java | Python |
| :--- | :--- |
| `Path.of("a", "b.txt")` | `Path("a") / "b.txt"` |
| `Files.readString(p)` / `Files.writeString(p, s)` | `p.read_text()` / `p.write_text(s)` |
| `Files.readAllLines(p)` | `p.read_text().splitlines()` |
| `Files.createDirectories(p)` | `p.mkdir(parents=True, exist_ok=True)` |
| `Files.exists(p)`, `Files.isDirectory(p)` | `p.exists()`, `p.is_dir()` |
| `Files.walk` / `DirectoryStream` | `p.iterdir()`, `p.glob("*.txt")`, `p.rglob("*.txt")` |
| try-with-resources | `with open(p) as f:` |
| Jackson `ObjectMapper` | `json.loads` / `json.dumps` |
| `Properties` / TOML lib | `tomllib.loads` (3.11+, read-only) |

Rules: always pass `encoding="utf-8"` to text I/O (Windows default is not UTF-8); open CSV files with `newline=""`; `json.load(f)`/`json.dump(obj, f)` work on file objects, `loads`/`dumps` on strings.
**TOML note:** `tomllib` is in the standard library from Python 3.11 only. On 3.10 use JSON/CSV (these tasks do) or install `tomli` (same API). It is read-only — writing TOML needs `tomli_w`.
**Pitfalls:** `Path` objects are not strings — use `str(p)` or `p.as_posix()` when needed; `glob` order is arbitrary, so `sorted(...)`; `json` turns tuples into lists and `True` into `true`.

## Java vs Python Snippets

**Path building & parts (task 1)**
```java
Path p = Path.of("data", "reports", "q1.csv");
p.getFileName();   // q1.csv
p.getParent();     // data/reports
```
```python
from pathlib import Path
p = Path("data") / "reports" / "q1.csv"
p.name      # 'q1.csv'
p.stem      # 'q1'
p.suffix    # '.csv'
p.parent    # data/reports
```

**Read / write text (tasks 2, 3)**
```java
Path f = dir.resolve("hello.txt");
Files.writeString(f, "hello\nworld\n");
List<String> lines = Files.readAllLines(f);
Files.createDirectories(dir.resolve("a/b"));
```
```python
f = tmp / "hello.txt"
f.write_text("hello\nworld\n", encoding="utf-8")
lines = f.read_text(encoding="utf-8").splitlines()
(tmp / "a" / "b").mkdir(parents=True, exist_ok=True)
```

**JSON (tasks 4, 8)**
```java
ObjectMapper om = new ObjectMapper();
om.writeValue(file, Map.of("port", 8080));
Map<?, ?> cfg = om.readValue(file, Map.class);
```
```python
import json
f.write_text(json.dumps({"port": 8080}, indent=2), encoding="utf-8")
cfg = json.loads(f.read_text(encoding="utf-8"))
cfg["port"]            # 8080
```

**CSV with resources (tasks 5, 6)**
```java
try (BufferedReader br = Files.newBufferedReader(f)) {
    String header = br.readLine();
    String line;
    while ((line = br.readLine()) != null) {
        String[] cols = line.split(",");
        System.out.println(cols[0] + " " + cols[1]);
    }
}
```
```python
import csv
with open(f, newline="", encoding="utf-8") as fh:
    for row in csv.DictReader(fh):          # header row becomes the keys
        print(row["name"], row["qty"])      # all values are str!

with open(out, "w", newline="", encoding="utf-8") as fh:
    w = csv.DictWriter(fh, fieldnames=["name", "total"])
    w.writeheader()
    w.writerow({"name": "pen", "total": 10.0})
```

**Directory walking (task 7)**
```java
try (Stream<Path> s = Files.walk(dir)) {
    long size = s.filter(p -> p.toString().endsWith(".txt"))
                 .mapToLong(p -> p.toFile().length()).sum();
}
```
```python
size = sum(p.stat().st_size for p in dir.rglob("*.txt"))
names = sorted(p.name for p in dir.glob("*.txt"))   # non-recursive
```

**TOML (task 8, Python 3.11+ only)**
```java
// no TOML in the JDK; a library such as toml4j / tomlj is needed
```
```python
import tomllib                    # 3.11+; on 3.10: pip install tomli, then `import tomli as tomllib`
cfg = tomllib.loads('[app]\nname = "demo"\n')
cfg["app"]["name"]                # 'demo'
with open("config.toml", "rb") as fh:     # note: binary mode for load()
    cfg = tomllib.load(fh)
```

## Tasks

1. **Path parts** — `Path("data") / "reports" / "q1.csv"`; print `name`, `stem`, `suffix`, `parent.as_posix()`.
   Expected: `q1.csv q1 .csv data/reports`.
2. **Text round-trip** — write `"hello\nworld\n"` to a temp file, read back, `splitlines()`.
   Expected: `['hello', 'world']`.
3. **mkdir / exists** — create `a/b` with `parents=True, exist_ok=True`; print `is_dir()` for it and `exists()` for a missing `nope`.
   Expected: `True False`.
4. **JSON round-trip** — dump `{"name": "app", "debug": True, "port": 8080}` (indent 2), load it back, print `cfg["port"]`, `cfg["debug"]`.
   Expected: `8080 True`.
5. **CSV read** — write `CSV_TEXT`, read with `DictReader`; print row count and the sum of `int(qty) * float(price)`.
   Expected: `2 20.0`.
6. **CSV transform** — read `orders.csv`, add a `total` column (`float(qty) * float(price)`), write `out.csv` with `DictWriter`; print its lines.
   Expected: `['name,qty,price,total', 'pen,4,2.5,10.0', 'book,1,10,10.0']`.
7. **Glob** — create `a.txt` (`"x"`), `b.txt` (`"xx"`), `c.log`, `sub/d.txt` (`"xxx"`). Print sorted names from `glob("*.txt")`, from `rglob("*.txt")`, and the total size of the rglob matches.
   Expected: `['a.txt', 'b.txt'] ['a.txt', 'b.txt', 'd.txt'] 6`.
8. **Config loader** — `load_config(path)` dispatches on suffix (`.json` -> json, `.toml` -> `tomllib` imported inside the branch, else `ValueError`). Load `{"app": {"name": "demo", "retries": 3}}` from JSON; print `name` and `app.get("timeout", 30)`; then try a `.yaml` file; optionally try TOML.
   Expected: `demo 30`, `unsupported config type: .yaml`, then `toml: demo` (3.11+) or `toml: skipped (needs 3.11+)`.

## Notes

- `tomllib` is **3.11+**. On 3.10 task 8 prints `toml: skipped (needs 3.11+)`; on 3.11+ it prints `toml: demo`.
- Tasks use temporary directories, so nothing outside this folder is touched.
- Java snippets in this readme assume Java 17+. Written and checked on Python 3.10.

## Run

```powershell
python day_20_files_pathlib/day20_tasks.py
```

## Done When
- All tasks run and print the expected values
- Nothing is left on disk outside the auto-deleted temp folders
- Commit message starts with `day20`
