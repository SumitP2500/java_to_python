# Day 07 — Strings & Formatting

## Goal
Replace `String.format`, `StringBuilder`, and `substring` with f-strings, slicing, `split`, and `join`.

## Files

| File | Purpose |
| :--- | :--- |
| `day07_tasks.py` | Starter stubs for all tasks below. Fill each `TODO`. |

## Java-to-Python Mapping

| Java | Python |
| :--- | :--- |
| `String.format("%.2f", x)` | `f"{x:.2f}"` |
| `s.substring(a, b)` | `s[a:b]` (stop excluded, never throws) |
| `s.charAt(i)` | `s[i]` (a 1-length string) |
| `new StringBuilder()` + `append` | list of parts + `"".join(parts)` |
| `s.split(",")` | `s.split(",")` (also `s.split()` for any whitespace) |
| `s.contains(x)` | `x in s` |
| `s.trim()` | `s.strip()` |
| `String.join(",", list)` | `",".join(list)` (items must be `str`) |

Format cheatsheet: `:.2f` 2 decimals, `:,` thousands, `:.1%` percent, `:>10` right-align, `:<10` left, `:^10` center, `:03d` zero-pad.
Slicing: `s[-3:]` last 3, `s[::-1]` reversed. `str.partition("=")` → `(before, sep, after)`.

## Java vs Python Snippets

**Formatting (tasks 1, 7)**
```java
String a = String.format("%,.2f", 1234.5);        // 1,234.50
String b = String.format("%.1f%%", 0.256 * 100);  // 25.6%
String c = String.format("%10s", "Asha");         // right-aligned
String d = String.format("%-10s|%5d|%10.2f", name, qty, price);
```
```python
a = f"{1234.5:,.2f}"
b = f"{0.256:.1%}"
c = f"{'Asha':>10}"
d = f"{name:<10}|{qty:>5}|{price:>10.2f}"
```

**Substring / slicing (task 2)**
```java
String date = ts.substring(0, 10);
String time = ts.substring(11);
String last2 = ts.substring(ts.length() - 2);
String rev = new StringBuilder(ts).reverse().toString();
```
```python
date = ts[:10]
time = ts[11:]
last2 = ts[-2:]
rev = ts[::-1]
```

**Trim / contains / replace (task 3)**
```java
String s = "  Hello, World  ".trim().toLowerCase();
boolean ok = s.startsWith("hello");
String out = s.replace("world", "python");
```
```python
s = "  Hello, World  ".strip().lower()
ok = s.startswith("hello")
out = s.replace("world", "python")
```

**Split / join (task 4)**
```java
String result = Arrays.stream("java,python,,go".split(","))
    .filter(x -> !x.isEmpty())
    .collect(Collectors.joining(" | "));
```
```python
result = " | ".join(x for x in "java,python,,go".split(",") if x)
```

**StringBuilder -> join**
```java
StringBuilder sb = new StringBuilder();
for (String w : words) sb.append(w).append(' ');
String out = sb.toString().trim();
```
```python
out = " ".join(words)          # build a list, join once; avoid s += ... in loops
```

**Split once (task 5)**
```java
String[] parts = "db: connection: lost".split(":", 2);   // limit = 2
String module = parts[0];
String message = parts[1].trim();
```
```python
module, _, message = "db: connection: lost".partition(":")
message = message.strip()      # or: "db: ...".split(":", 1)
```

**Parse numbers (task 6)**
```java
int id = Integer.parseInt(cols[0].trim());
double amount = Double.parseDouble(cols[3].trim());
```
```python
id_ = int(cols[0].strip())
amount = float(cols[3].strip())
```

**Palindrome / camelCase (task 8)**
```java
String cleaned = s.toLowerCase().replaceAll("[^a-z0-9]", "");
boolean pal = new StringBuilder(cleaned).reverse().toString().equals(cleaned);
```
```python
cleaned = "".join(ch.lower() for ch in s if ch.isalnum())
pal = cleaned == cleaned[::-1]
```

## Tasks

1. **f-string basics** — `name="Asha", price=1234.5, ratio=0.256`. Print on separate lines: name, price with thousands and 2 decimals, ratio as percent, name right-aligned in width 10.
   Expected: `Asha`, `1,234.50`, `25.6%`, `      Asha`.
2. **Slicing** — For `"2025-01-15T10:30:00"` print date, time, year, last 2 chars, reversed string.
   Expected: `2025-01-15`, `10:30:00`, `2025`, `00`, `00:03:01T51-10-5202`.
3. **Clean & check** — For `"  Hello, World  "`: strip, lower-case, check `startswith("hello")`, replace `"world"` with `"python"`.
   Expected: `True`, `hello, python`.
4. **Split & join** — Split `"java,python,,go"`, drop empty items, join with `" | "`.
   Expected: `java | python | go`.
5. **Log line parser** — Parse `"2025-01-15 10:30:05 [ERROR] db: connection lost"` using `split`/`partition` only (no regex). Split only once where the message could contain `:`.
   Expected: `{"date": "2025-01-15", "time": "10:30:05", "level": "ERROR", "module": "db", "message": "connection lost"}`.
6. **CSV line parser** — Parse `'1, Asha ,  "Pune" ,4500.50'`: strip spaces, remove quotes, `int` for the first value, `float` for the last.
   Expected: `[1, "Asha", "Pune", 4500.5]`.
7. **Table formatter** — Rows: Pen (10, 1.5), Notebook (3, 45.0), Bag (1, 799.99). Print an aligned table using f-string specs only: name left width 10, qty right width 5, price right width 10 with 2 decimals; then a `TOTAL` row (sum of qty × price).
   Expected total: `949.99` (15.00 + 135.00 + 799.99).
8. **Text utilities**
   - `is_palindrome(s)` ignoring case, spaces, punctuation → `"A man, a plan, a canal: Panama"` is `True`, `"hello"` is `False`.
   - `truncate(s, n)`: longer than `n` → first `n-3` chars + `"..."` → `truncate("python rocks", 8)` = `pytho...`; `truncate("hi", 8)` = `hi`.
   - `snake_to_camel("user_first_name")` = `userFirstName`.

## Run

```powershell
python day_07_strings_formatting/day07_tasks.py
```

## Done When
- All tasks run and print the expected values
- Commit message starts with `day07`
