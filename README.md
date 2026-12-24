# 30-Day Java -> Python Roadmap (15 Mins/Day)

A practical 30-day translation plan designed for experienced Java developers transitioning into idiomatic Python.

## Daily 15-Minute Routine
1. **Read (3 mins):** Compare the Java pattern against its Pythonic equivalent and record detailed takeaways in `readings.md`.
2. **Learn (2 mins):** Note one syntax rule or Java-to-Python pitfall (e.g., truthiness, mutable defaults, `len()`).
3. **Practice (10 mins):** Create `day_XX_<topic_name>/`, write and run the daily translation drill, add or update the folder's `readme.md`, and push to GitHub.

## Repository Structure
```text
java_to_python/
├── readme.md                  # Master 30-day roadmap (this file)
├── readings.md                # Detailed day-wise concepts & Java equivalents
├── day_01_conditions_loops/
│   ├── readme.md              # File inventory and Day 01 overview
│   └── *.py                   # Day 01 executable examples
├── day_02_dicts_comprehensions/
├── ...
└── day_30_final_refactor/
```

---

## Progress Tracker

**Current day:** 05 (next up) &nbsp;|&nbsp; **Completed:** 4 / 30

_Update this table when a day's tasks run correctly and are pushed. Status: ✅ Done, 🔄 In progress/Next, ⬜ Todo._

| Day | Topic | Status |
| :--- | :--- | :--- |
| 01 | `conditions_loops` | ✅ Done |
| 02 | `dicts_comprehensions` | ✅ Done |
| 03 | `sets_math` | ✅ Done |
| 04 | `tuples_unpacking` | ✅ Done |
| 05 | `functions_args` | 🔄 Next |
| 06 | `null_safety_guards` | ⬜ Todo |
| 07 | `strings_formatting` | ⬜ Todo |
| 08 | `dataclasses` | ⬜ Todo |
| 09 | `enums_match` | ⬜ Todo |
| 10 | `protocols_abc` | ⬜ Todo |
| 11 | `inheritance_mro` | ⬜ Todo |
| 12 | `exceptions` | ⬜ Todo |
| 13 | `context_managers` | ⬜ Todo |
| 14 | `dunder_methods` | ⬜ Todo |
| 15 | `generators_itertools` | ⬜ Todo |
| 16 | `yield_iterators` | ⬜ Todo |
| 17 | `decorators` | ⬜ Todo |
| 18 | `generics_typing` | ⬜ Todo |
| 19 | `modules_packages` | ⬜ Todo |
| 20 | `files_pathlib` | ⬜ Todo |
| 21 | `cli_mini_project` | ⬜ Todo |
| 22 | `env_pyproject` | ⬜ Todo |
| 23 | `pytest_basics` | ⬜ Todo |
| 24 | `logging` | ⬜ Todo |
| 25 | `sorting_heaps` | ⬜ Todo |
| 26 | `copy_mutability` | ⬜ Todo |
| 27 | `thread_process_pools` | ⬜ Todo |
| 28 | `asyncio_basics` | ⬜ Todo |
| 29 | `lint_typecheck` | ⬜ Todo |
| 30 | `final_refactor` | ⬜ Todo |

---

## Phase 1: Syntax, Collections & Functions (Days 1–7)

| Day | Folder Name | Java Concept | Python Target | 15-Min Practice Deliverable |
| :--- | :--- | :--- | :--- | :--- |
| **01** | [`day_01_conditions_loops`](day_01_conditions_loops/readme.md) | `if/else`, `for`, `while`, Streams | `if/elif/else`, `for`, `while`, `range()`, comprehensions | Condition & loop demos (`if`, `if-else`, `if-elif-else`, `for-each`, counter, `while`) |
| **02** | [`day_02_dicts_comprehensions`](day_02_dicts_comprehensions/readme.md) | `HashMap`, `Collectors.toMap()`, `getOrDefault()` | `dict`, dict comprehensions, `.get()`, `setdefault()` | Translate `countWordLengths` and frequency map builders |
| **03** | [`day_03_sets_math`](day_03_sets_math/readme.md) | `HashSet`, `retainAll()`, `addAll()`, `removeAll()` | `set` literals, `|`, `&`, `-`, `^`, set comprehensions | Deduplicate records and compute set diffs/intersections |
| **04** | [`day_04_tuples_unpacking`](day_04_tuples_unpacking/readme.md) | `Pair`, `Map.Entry`, indexed loops | `tuple`, multiple assignment, `enumerate()`, `zip()` | Pair parallel lists and unpack nested tuple records |
| **05** | `day_05_functions_args` | Method overloading, varargs (`T...`) | Default args, keyword args, `*args`, `**kwargs` | Refactor 3 overloaded Java helper methods into 1 Python function |
| **06** | `day_06_null_safety_guards` | `Optional<T>`, `Objects.requireNonNull()` | `None`, `T | None`, truthiness, walrus operator (`:=`) | Rewrite nested null-check chains using guard clauses |
| **07** | `day_07_strings_formatting` | `String.format()`, `StringBuilder`, `.substring()` | f-strings, slicing `[start:stop:step]`, `"".join()`, `.split()` | Build a clean log/CSV line parser and formatter |

---

## Phase 2: OOP, Data Models & Error Handling (Days 8–14)

| Day | Folder Name | Java Concept | Python Target | 15-Min Practice Deliverable |
| :--- | :--- | :--- | :--- | :--- |
| **08** | `day_08_dataclasses` | POJOs, `record`, Lombok `@Data`/`@Builder` | `@dataclass`, `frozen=True`, `field(default_factory=...)` | Convert an immutable Java `record` + mutable DTO to dataclasses |
| **09** | `day_09_enums_match` | `enum` with fields/methods, `switch` | `Enum`, `IntEnum`, `StrEnum`, structural `match`/`case` | Build an order/HTTP status enum with pattern matching |
| **10** | `day_10_protocols_abc` | `interface`, `abstract class` | `typing.Protocol` (duck typing) vs. `abc.ABC` | Define a storage/notifier contract using `Protocol` |
| **11** | `day_11_inheritance_mro` | `extends`, `super()`, composition | Single/multiple inheritance, `super()`, `.mro()` | Model a base service with mixin behavior and inspect MRO |
| **12** | `day_12_exceptions` | Checked/unchecked `try/catch/finally` | `try/except/else/finally`, custom `Exception` subclasses | Build domain exceptions and clean `try/except/else` blocks |
| **13** | `day_13_context_managers` | `AutoCloseable`, `try-with-resources` | `with` statement, `__enter__`/`__exit__`, `@contextmanager` | Write a custom timer/resource cleanup context manager |
| **14** | `day_14_dunder_methods` | `equals()`, `hashCode()`, `Comparable`, `toString()` | `__eq__`, `__hash__`, `__lt__`, `__repr__`, `__str__` | Implement sortable, hashable value objects without dataclass |

---

## Phase 3: Functional Idioms, Typing & Modules (Days 15–21)

| Day | Folder Name | Java Concept | Python Target | 15-Min Practice Deliverable |
| :--- | :--- | :--- | :--- | :--- |
| **15** | `day_15_generators_itertools` | Lazy `Stream` pipelines | Generator expressions `(...)`, `itertools` (`islice`, `chain`, `groupby`) | Stream-process a large sequence lazily without list allocation |
| **16** | `day_16_yield_iterators` | Custom `Iterator<T>` / `Spliterator` | Generator functions (`yield`, `yield from`) | Write a lazy batch/chunk generator (`chunked(iterable, size)`) |
| **17** | `day_17_decorators` | Annotations, Spring AOP aspects, proxy wrappers | First-class functions, closures, `@decorator`, `functools.wraps` | Build `@retry` and `@log_execution_time` decorators |
| **18** | `day_18_generics_typing` | Generics (`<T>`, `List<T>`, `Map<K, V>`) | Modern PEP 695 generics `def fn[T](...)`, `TypeVar`, `Callable` | Write a generic typed repository/cache helper |
| **19** | `day_19_modules_packages` | `package`, `import`, `public`/package-private | Modules, `__init__.py`, `__all__`, absolute vs. relative imports | Split a single script into a clean multi-module package |
| **20** | `day_20_files_pathlib` | `java.nio.file.Path`, `Files`, `Properties` | `pathlib.Path`, `json`, `csv`, `tomllib` | Read a TOML/JSON config and transform a CSV file |
| **21** | `day_21_cli_mini_project` | Main CLI tool with `args[]` | `argparse`, `if __name__ == "__main__":`, exit codes | Build a runnable CLI log/JSON filter tool |

---

## Phase 4: Tooling, Testing & Concurrency Basics (Days 22–30)

| Day | Folder Name | Java Concept | Python Target | 15-Min Practice Deliverable |
| :--- | :--- | :--- | :--- | :--- |
| **22** | `day_22_env_pyproject` | `pom.xml` / `build.gradle`, local JDK/classpath | `venv` / `uv`, `pyproject.toml`, dependency pinning | Initialize a clean `pyproject.toml` and virtual environment |
| **23** | `day_23_pytest_basics` | JUnit 5 `@Test`, `@ParameterizedTest`, `@BeforeEach` | `pytest`, `assert`, `@pytest.mark.parametrize`, `@pytest.fixture` | Write unit tests for Days 2, 8, and 17 utilities |
| **24** | `day_24_logging` | SLF4J / Logback (`LoggerFactory`, log levels) | `logging` module, `getLogger(__name__)`, handlers/formatters | Replace `print()` calls with structured module logging |
| **25** | `day_25_sorting_heaps` | `Collections.sort()`, `Comparator.comparing()`, `PriorityQueue` | `sorted(..., key=...)`, `operator.attrgetter`, `heapq` | Implement top-K task scheduling using `heapq` |
| **26** | `day_26_copy_mutability` | Object references, defensive copies | Reference binding, `copy.copy()`, `copy.deepcopy()`, mutable gotchas | Fix intentional bugs caused by shared mutable state |
| **27** | `day_27_thread_process_pools` | `ExecutorService`, `CompletableFuture.supplyAsync()` | `concurrent.futures` (`ThreadPoolExecutor`, `ProcessPoolExecutor`) | Run concurrent I/O and CPU tasks using `as_completed()` |
| **28** | `day_28_asyncio_basics` | Non-blocking I/O, reactive flows, virtual threads | `asyncio`, `async def`, `await`, `asyncio.gather()`, `TaskGroup` | Simulate concurrent async API calls with timeouts |
| **29** | `day_29_lint_typecheck` | Checkstyle / SpotBugs / `javac` static checks | `ruff` (lint + format) and `mypy` / `pyright` | Run linter & static type checker across earlier folders and fix issues |
| **30** | `day_30_final_refactor` | End-to-end Java service utility | Idiomatic, typed, tested Python package | Port a 100-line Java utility from memory with `pytest` tests |