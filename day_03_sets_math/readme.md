# Day 03 — Sets & Set Math

## Goal
Replace `HashSet`, `addAll`, `retainAll`, `removeAll` with Python sets and operators.

## Files

| File | Purpose |
| :--- | :--- |
| `day03_tasks.py` | Starter stubs for all tasks below. Fill each `TODO`. |

## Java-to-Python Mapping

| Java | Python |
| :--- | :--- |
| `new HashSet<>()` | `set()` (**not** `{}` — that is a dict) |
| `set.add(x)` | `s.add(x)` |
| `set.remove(x)` | `s.discard(x)` (`s.remove(x)` raises `KeyError`) |
| `set.contains(x)` | `x in s` |
| `a.addAll(b)` | `a \| b` (or `a \|= b` to mutate) |
| `a.retainAll(b)` | `a & b` |
| `a.removeAll(b)` | `a - b` |
| `a.containsAll(b)` | `b <= a` |
| items in either but not both | `a ^ b` |

Operators return a **new** set; Java methods mutate `a`.

## Java vs Python Snippets

**Basics**
```java
Set<Integer> s = new HashSet<>(Arrays.asList(1, 2, 3));
s.add(4);
s.remove(10);               // no error, returns false
boolean has = s.contains(3);
Set<Integer> empty = new HashSet<>();
```
```python
s = {1, 2, 3}
s.add(4)
s.discard(10)               # no error
has = 3 in s
empty = set()               # NOT {}
```

**Set math (task 2)**
```java
Set<Integer> union = new HashSet<>(a);        union.addAll(b);
Set<Integer> inter = new HashSet<>(a);        inter.retainAll(b);
Set<Integer> diff  = new HashSet<>(a);        diff.removeAll(b);
```
```python
union = a | b
inter = a & b
diff  = a - b
sym   = a ^ b
```

**Dedupe keeping order (tasks 3, 5)**
```java
List<Integer> unique = new ArrayList<>(new LinkedHashSet<>(items));
```
```python
unique = list(dict.fromkeys(items))
```

**Seen-set pattern (task 5)**
```java
Set<String> seen = new HashSet<>();
List<User> out = new ArrayList<>();
for (User u : users) {
    if (seen.add(u.email().toLowerCase())) {   // add returns false if present
        out.add(u);
    }
}
```
```python
seen = set()
out = []
for u in users:
    key = u["email"].lower()
    if key not in seen:
        seen.add(key)
        out.append(u)
```

**Subset check (task 7)**
```java
boolean hasAll = user.containsAll(required);
Set<String> missing = new HashSet<>(required);  missing.removeAll(user);
```
```python
has_all = required <= user
missing = required - user
```

## Tasks

1. **Basics** — Create `{1, 2, 3}`, add 4, add 2 again (no change), `discard` 10 (no error), print `3 in s` and `len(s)`. Create an empty set correctly and print its type.
   Expected: `{1, 2, 3, 4}`, `True`, `4`, `<class 'set'>`.
2. **Set math** — `a={1,2,3,4}`, `b={3,4,5,6}`: print union, intersection, `a - b`, `b - a`, symmetric difference.
   Expected: `{1,2,3,4,5,6}`, `{3,4}`, `{1,2}`, `{5,6}`, `{1,2,5,6}`.
3. **Dedupe** — Remove duplicates from `[3, 1, 3, 2, 1]` with `set` (order not guaranteed) and order-preserving (`dict.fromkeys`).
   Expected (ordered): `[3, 1, 2]`.
4. **Set comprehension** — From `["Java", "java", " API", "api ", ""]` build a set of lower-case, stripped, non-empty words.
   Expected: `{"java", "api"}`.
5. **Record dedupe** — Users `[(1,"a@x.com"), (2,"B@x.com"), (3,"A@X.com"), (4,"c@x.com"), (5,"b@x.com")]` (as dicts with `id`, `email`). Keep the first record per email, ignoring case, order preserved. Hint: keep a `seen` set of lower-cased emails.
   Expected ids: `[1, 2, 4]`.
6. **Diff report** — Yesterday `[101,102,103,104]`, today `[102,104,105,106]`. Print sorted lists.
   Expected: `added=[105, 106]`, `removed=[101, 103]`, `unchanged=[102, 104]`.
7. **Permissions** — `required={"read","write"}`, `user={"read","delete"}`: print `has_all` (`required <= user`), `missing`, `extra`.
   Expected: `False`, `{"write"}`, `{"delete"}`. With `user={"read","write","admin"}`: `True`, `set()`, `{"admin"}`.
8. **Tag matcher** — Articles: Intro to Python `{python, beginner, tutorial}`, Java vs Python `{java, python, comparison}`, Advanced Java `{java, jvm, performance}`, Python Tips `{python, tutorial, tips}`. Query `{python, tutorial, beginner}`. Return titles sharing ≥ 2 tags, ranked by overlap (`len(tags & query)`), highest first.
   Expected: `[("Intro to Python", 3), ("Python Tips", 2)]`.

## Run

```powershell
python day_03_sets_math/day03_tasks.py
```

## Done When
- All tasks run and print the expected values
- Commit message starts with `day03`
