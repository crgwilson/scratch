from dataclasses import dataclass
from random import Random

from data_structures.hash_map import HashMap


@dataclass(frozen=True)
class CollidingKey:
    number: int

    def __hash__(self):
        return 0


def test_equal_keys_updates_and_deletes_under_collisions():
    table = HashMap(initial_capacity=2)
    missing = object()
    for i in range(80):
        table.put(CollidingKey(i), i)
    assert len(table) == 80
    table.put(CollidingKey(12), None)
    assert table.get(CollidingKey(12), missing) is None
    assert len(table) == 80
    for i in range(0, 80, 2):
        assert table.remove(CollidingKey(i))
        assert table.get(CollidingKey(i), missing) is missing
        assert not table.remove(CollidingKey(i))
    assert len(table) == 40
    for i in range(1, 80, 2):
        assert table.get(CollidingKey(i)) == i


def test_mixed_operations_against_builtin_dict():
    random = Random(81)
    table = HashMap(initial_capacity=1)
    expected = {}
    missing = object()
    for i in range(600):
        key = random.choice([None, "key", *range(-30, 30)])
        operation = random.randrange(3)
        if operation == 0:
            table.put(key, i)
            expected[key] = i
        elif operation == 1:
            assert table.remove(key) == (key in expected)
            expected.pop(key, None)
        else:
            assert table.get(key, missing) == expected.get(key, missing)
        assert len(table) == len(expected)
    assert all(table.get(key, missing) == value for key, value in expected.items())
