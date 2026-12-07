import pytest

from grind75.medium.g41_lc0994_rotting_oranges import Solution


@pytest.mark.parametrize(
    ("args", "expected"),
    [
        (([[2, 1, 1], [1, 1, 0], [0, 1, 1]],), 4),
        (([[2, 1, 1], [0, 1, 1], [1, 0, 1]],), -1),
        (([[0, 2]],), 0),
        (([[1]],), -1),
        (([[2, 1, 1, 1, 2]],), 2),
    ],
)
def test_cases(args, expected):
    assert Solution().oranges_rotting(*args) == expected
