# Day 24 — Logging

## Goal
Replace SLF4J/Logback with the stdlib `logging` module: loggers, levels, handlers, formatters, filters, and context.

## Files

| File | Purpose |
| :--- | :--- |
| `day24_tasks.py` | Starter stubs for all tasks below. Fill each `TODO`. Logs go to a `StringIO` so output is exact. |

## Java-to-Python Mapping

| Java (SLF4J / Logback) | Python `logging` |
| :--- | :--- |
| `LoggerFactory.getLogger(Foo.class)` | `logging.getLogger(__name__)` |
| `log.info("a={}", a)` | `log.info("a=%s", a)` |
| `log.error("msg", ex)` | `log.exception("msg")` inside `except` |
| `TRACE/DEBUG/INFO/WARN/ERROR` | `DEBUG/INFO/WARNING/ERROR/CRITICAL` |
| Appender | `Handler` (`StreamHandler`, `FileHandler`) |
| Layout / pattern | `Formatter("%(levelname)s %(name)s %(message)s")` |
| `MDC.put("req", id)` | `LoggerAdapter(log, {"req": id})` or `Filter` |
| `logback.xml` | `basicConfig(...)` or `dictConfig({...})` |

Rules: one logger per module via `getLogger(__name__)`; names are dotted (`app.db` is a child of `app`) and records propagate UP to parent handlers; a logger's level filters first, then each handler's own level; pass args (`"%s", x`) instead of f-strings so formatting is skipped when the level is off.
**Pitfalls:** default level is `WARNING`, so `info` prints nothing until configured; `basicConfig` only works the first time (no-op if root already has handlers); adding a handler on every call creates duplicate lines; libraries should not configure handlers, only applications.

## Java vs Python Snippets

**Logger per class/module (tasks 1, 3)**
```java
private static final Logger log = LoggerFactory.getLogger(OrderService.class);

log.debug("starting");
log.info("user={} id={}", name, id);
```
```python
log = logging.getLogger(__name__)

log.debug("starting")
log.info("user=%s id=%d", name, id)
```

**Levels + appenders (tasks 2, 7)**
```xml
<appender name="ERR" class="ch.qos.logback.core.ConsoleAppender">
  <filter class="ch.qos.logback.classic.filter.ThresholdFilter"><level>ERROR</level></filter>
</appender>
<logger name="com.shop" level="INFO"/>
```
```python
logger = logging.getLogger("com.shop")
logger.setLevel(logging.INFO)
err = logging.StreamHandler()
err.setLevel(logging.ERROR)
logger.addHandler(err)
```

**Pattern layout (task 4)**
```xml
<pattern>%logger{20} - %level - %msg%n</pattern>
```
```python
handler.setFormatter(logging.Formatter("%(name)s - %(levelname)s - %(message)s"))
```

**Logging exceptions (task 6)**
```java
try {
    int x = 1 / 0;
} catch (ArithmeticException ex) {
    log.error("failed", ex);   // prints the stack trace
}
```
```python
try:
    1 / 0
except ZeroDivisionError:
    log.exception("failed")    # ERROR + traceback; only valid inside except
```

**MDC -> LoggerAdapter (task 8)**
```java
MDC.put("req", "r-42");
log.info("start");          // pattern: %X{req} %level %msg
MDC.clear();
```
```python
adapter = logging.LoggerAdapter(log, {"req": "r-42"})
adapter.info("start")       # format: "%(req)s %(levelname)s %(message)s"
```

## Tasks

Use the provided `make_logger(name, stream, fmt, level)` and `show(stream)` helpers.

1. **Basic** — logger `day24.t1`, format `%(levelname)s:%(message)s`, level DEBUG; log `debug("starting")` and `info("ready")`.
   Expected: `DEBUG:starting`, `INFO:ready`.
2. **Levels** — same format but logger level `WARNING`; log debug `d`, info `i`, warning `w`, error `e`.
   Expected: `WARNING:w`, `ERROR:e`.
3. **Lazy args** — `log.info("user=%s id=%d", "asha", 7)`.
   Expected: `INFO:user=asha id=7`.
4. **Name in format** — logger `app.db`, format `%(name)s - %(levelname)s - %(message)s`, `info("connected")`.
   Expected: `app.db - INFO - connected`.
5. **Hierarchy** — handler on parent `shop` (format `%(name)s:%(levelname)s:%(message)s`). Log `info("child reached parent")` via child `shop.cart`; then `child.setLevel(ERROR)`, log `info("hidden")` and `error("boom")`; log `error("grandchild")` via `shop.cart.item`.
   Expected: `shop.cart:INFO:child reached parent`, `shop.cart:ERROR:boom`, `shop.cart.item:ERROR:grandchild`.
6. **Exception** — logger `app.calc`, format `%(levelname)s:%(name)s:%(message)s`; `log.exception("failed")` after `1 / 0`. Print first and last line of the output.
   Expected: `ERROR:app.calc:failed`, `ZeroDivisionError: division by zero`.
7. **Two handlers + Filter** — handler A (INFO+, `A %(levelname)s %(message)s`, with `NoSecrets` filter dropping messages containing `password`) and handler B (ERROR+, `B ...`). Log debug `d`, info `started`, info `password=123`, error `crashed`.
   Expected A: `A INFO started`, `A ERROR crashed`. Expected B: `B ERROR crashed`.
8. **Context adapter** — format `%(req)s %(levelname)s %(message)s`; adapter with `req=r-42` logs `info("start")`, `warning("slow")`; adapter with `req=r-43` logs `info("start")`.
   Expected: `r-42 INFO start`, `r-42 WARNING slow`, `r-43 INFO start`.

## Notes

- Expected outputs use `StringIO` handlers and formats without timestamps, so they are stable.
- Java snippets in this readme assume Java 17+. Written and checked on Python 3.10.

## Run

```powershell
python day_24_logging/day24_tasks.py
```

## Done When
- All tasks run and print the expected values
- Commit message starts with `day24`
