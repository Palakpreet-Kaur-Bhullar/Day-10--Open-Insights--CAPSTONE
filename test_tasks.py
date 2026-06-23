"""A starter test suite. It is intentionally incomplete."""
import tasks


def setup_function():
    tasks.reset()


def test_add_task():
    t = tasks.add_task("write report")
    assert t["title"] == "write report"
    assert t["done"] is False
