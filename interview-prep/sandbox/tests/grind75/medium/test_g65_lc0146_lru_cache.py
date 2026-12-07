import pytest

from grind75.medium.g65_lc0146_lru_cache import LRUCache


def test_reads_and_updates_refresh_recency():
    cache = LRUCache(2)
    cache.put(1, 10)
    cache.put(2, 20)
    assert cache.get(1) == 10
    cache.put(3, 30)
    assert cache.get(2) == -1
    cache.put(1, 11)
    cache.put(4, 40)
    assert cache.get(3) == -1
    assert cache.get(1) == 11
    assert cache.get(4) == 40


def test_capacity_one():
    cache = LRUCache(1)
    assert cache.get(1) == -1
    cache.put(1, 0)
    cache.put(1, 2)
    assert cache.get(1) == 2
    cache.put(2, 3)
    assert cache.get(1) == -1
    assert cache.get(2) == 3


@pytest.mark.performance
def test_large_input(check_speed):
    cache = LRUCache(3000)

    def exercise():
        for key in range(3000):
            cache.put(key, key)
        return sum(cache.get((offset * 1999) % 3000) for offset in range(197000))

    assert check_speed(exercise) == sum((offset * 1999) % 3000 for offset in range(197000))
