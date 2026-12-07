import pytest

from grind75.medium.g47_lc0981_time_based_key_value_store import TimeMap


def test_timestamp_queries():
    store = TimeMap()
    assert store.get("foo", 1) == ""
    store.set("foo", "first", 2)
    store.set("bar", "other", 3)
    store.set("foo", "last", 5)
    assert store.get("foo", 1) == ""
    assert store.get("foo", 2) == "first"
    assert store.get("foo", 4) == "first"
    assert store.get("foo", 5) == "last"
    assert store.get("foo", 999) == "last"
    assert store.get("bar", 5) == "other"
    assert TimeMap().get("foo", 5) == ""


@pytest.mark.performance
def test_large_input(check_speed):
    store = TimeMap()

    def exercise():
        for timestamp in range(1, 100001):
            store.set("key", str(timestamp), timestamp * 2)
        return [store.get("key", i * 2 + 1) for i in range(1, 100001)]

    assert check_speed(exercise) == [str(i) for i in range(1, 100001)]
