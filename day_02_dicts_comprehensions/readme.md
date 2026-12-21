# Day 02 — Dicts & Comprehensions

## Goal
Translate Java `HashMap` patterns into Python `dict` code.

## Files

| File | Purpose |
| :--- | :--- |
| `day02_tasks.py` | Starter stubs for all tasks below. Fill each `TODO`. |

## Java-to-Python Mapping

| Java | Python |
| :--- | :--- |
| `map.put(k, v)` | `d[k] = v` |
| `map.get(k)` (null if missing) | `d.get(k)` (`d[k]` raises `KeyError`) |
| `map.getOrDefault(k, 0)` | `d.get(k, 0)` |
| `map.containsKey(k)` | `k in d` |
| `map.remove(k)` | `del d[k]` or `d.pop(k)` |
| `map.computeIfAbsent(k, ...)` | `d.setdefault(k, [])` / `defaultdict(list)` |
| `map.merge(k, 1, Integer::sum)` | `d[k] = d.get(k, 0) + 1` / `Counter` |
| `Collectors.toMap(...)` | `{k: v for ...}` |
| `for (Map.Entry e : map.entrySet())` | `for k, v in d.items()` |

## Java vs Python Snippets

**Basics**
```java
Map<String, Integer> d = new HashMap<>();
d.put("apple", 3);
int n = d.getOrDefault("mango", 0);
boolean has = d.containsKey("apple");
d.remove("apple");
```
```python
d = {"apple": 3}
n = d.get("mango", 0)
has = "apple" in d
del d["apple"]
```

**Word frequency (tasks 2, 5)**
```java
Map<String, Integer> counts = new HashMap<>();
for (String w : words) {
    counts.merge(w, 1, Integer::sum);
}
```
```python
counts = {}
for w in words:
    counts[w] = counts.get(w, 0) + 1
# or: counts = Counter(words)
```

**Group by (task 3)**
```java
Map<Integer, List<String>> groups = new HashMap<>();
for (String w : words) {
    groups.computeIfAbsent(w.length(), k -> new ArrayList<>()).add(w);
}
```
```python
groups = {}
for w in words:
    groups.setdefault(len(w), []).append(w)
```

**Stream toMap -> comprehension (task 4)**
```java
Map<String, Integer> result = words.stream()
    .map(String::trim)
    .filter(w -> !w.isEmpty())
    .collect(Collectors.toMap(w -> w, String::length, (a, b) -> b));
```
```python
result = {w.strip(): len(w.strip()) for w in words if w.strip()}
```

**Iterate entries (task 5)**
```java
for (Map.Entry<String, Integer> e : counts.entrySet()) {
    System.out.println(e.getKey() + ": " + e.getValue());
}
```
```python
for k, v in counts.items():
    print(f"{k}: {v}")
```

## Tasks

1. **Basics** — Build `{"apple": 3, "banana": 5}`. Print `d["apple"]`, `d.get("mango")`, `d.get("mango", 0)`. Check `"banana" in d`. Add a key, then delete one.
   Expected: `3`, `None`, `0`, `True`.
2. **Word frequency** — For `["java", "python", "java", "api", "python", "java"]` count with `d.get(w, 0) + 1`, then with `Counter`.
   Expected: `{"java": 3, "python": 2, "api": 1}`.
3. **Group by length** — Group `["api", "java", "go", "python", "rust"]` by `len(word)` using `setdefault`.
   Expected: `{3: ["api"], 4: ["java", "rust"], 2: ["go"], 6: ["python"]}`.
4. **Comprehension** — From `[" api ", "", "java", "  ", "python"]` build `{word: len(word)}` after stripping, skipping blanks.
   Expected: `{"api": 3, "java": 4, "python": 6}`.
5. **Sorted loop** — Print each `key: value` of the task 2 result, sorted by count descending (hint: `sorted(d.items(), key=lambda kv: kv[1], reverse=True)`).
   Expected order: `java: 3`, `python: 2`, `api: 1`.
6. **Invert** — `{"a": 1, "b": 2}` → `{1: "a", 2: "b"}` using a comprehension.

## Run

```powershell
python day_02_dicts_comprehensions/day02_tasks.py
```

## Done When
- All tasks run and print the expected values
- Commit message starts with `day02`
