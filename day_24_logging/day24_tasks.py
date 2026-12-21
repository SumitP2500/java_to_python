"""Day 24 tasks - logging. Fill in each TODO, then run:
    python day_24_logging/day24_tasks.py
Every task logs into an in-memory StringIO so the output is exact (no timestamps).
"""
import io
import logging


def make_logger(name, stream, fmt="%(levelname)s:%(message)s", level=logging.DEBUG):
    """Helper (done): fresh logger writing to `stream`, no propagation to the root logger."""
    logger = logging.getLogger(name)
    logger.handlers.clear()
    logger.setLevel(level)
    logger.propagate = False
    handler = logging.StreamHandler(stream)
    handler.setFormatter(logging.Formatter(fmt))
    logger.addHandler(handler)
    return logger


def show(stream):
    """Helper (done): print everything captured so far."""
    print(stream.getvalue().rstrip())


# ---------- Warm-ups ----------

def task1_basic():
    # TODO: stream = io.StringIO(); log = make_logger("day24.t1", stream)
    #       log.debug("starting"); log.info("ready"); show(stream)
    # Expected: DEBUG:starting | INFO:ready
    pass


def task2_levels():
    # TODO: make_logger("day24.t2", stream, level=logging.WARNING)
    #       log debug "d", info "i", warning "w", error "e"; show(stream)
    # Expected: WARNING:w | ERROR:e
    pass


def task3_lazy_args():
    # TODO: log.info("user=%s id=%d", "asha", 7)   (pass args, do NOT use an f-string)
    # Expected: INFO:user=asha id=7
    pass


def task4_name_format():
    # TODO: make_logger("app.db", stream, "%(name)s - %(levelname)s - %(message)s"); log.info("connected")
    # Expected: app.db - INFO - connected
    pass


# ---------- Deeper problems ----------

def task5_hierarchy():
    # TODO: make_logger("shop", stream, "%(name)s:%(levelname)s:%(message)s")  (parent with the handler)
    #       child = logging.getLogger("shop.cart")  -> child.info("child reached parent")
    #       child.setLevel(logging.ERROR); child.info("hidden"); child.error("boom")
    #       logging.getLogger("shop.cart.item").error("grandchild")
    #       show(stream)
    # Expected: shop.cart:INFO:child reached parent | shop.cart:ERROR:boom | shop.cart.item:ERROR:grandchild
    pass


def task6_exception():
    # TODO: logger "app.calc", format "%(levelname)s:%(name)s:%(message)s"
    #       try: 1 / 0  except ZeroDivisionError: log.exception("failed")
    #       lines = stream.getvalue().strip().splitlines(); print lines[0] and lines[-1]
    # Expected: ERROR:app.calc:failed | ZeroDivisionError: division by zero
    pass


class NoSecrets(logging.Filter):
    def filter(self, record):
        # TODO: return False when "password" is in record.getMessage(), else True
        return True


def task7_two_handlers_and_filter():
    # TODO: logger "day24.t7" (level DEBUG, propagate False, no handlers yet)
    #       handler A -> stream a, level INFO,  format "A %(levelname)s %(message)s", addFilter(NoSecrets())
    #       handler B -> stream b, level ERROR, format "B %(levelname)s %(message)s"
    #       log: debug "d", info "started", info "password=123", error "crashed"
    #       show(a); show(b)
    # Expected: A INFO started | A ERROR crashed | B ERROR crashed
    pass


def task8_context_adapter():
    # TODO: log = make_logger("day24.t8", stream, "%(req)s %(levelname)s %(message)s")
    #       adapter = logging.LoggerAdapter(log, {"req": "r-42"}); adapter.info("start"); adapter.warning("slow")
    #       second adapter for "r-43": info("start"); show(stream)
    # Expected: r-42 INFO start | r-42 WARNING slow | r-43 INFO start
    pass


if __name__ == "__main__":
    for task in (task1_basic, task2_levels, task3_lazy_args, task4_name_format,
                 task5_hierarchy, task6_exception, task7_two_handlers_and_filter,
                 task8_context_adapter):
        print(f"--- {task.__name__} ---")
        task()
