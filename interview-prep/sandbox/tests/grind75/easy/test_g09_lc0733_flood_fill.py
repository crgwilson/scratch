import pytest

from grind75.easy.g09_lc0733_flood_fill import Solution


@pytest.mark.parametrize(
    ("args", "expected"),
    [
        (([[1, 1, 0], [1, 0, 1]], 0, 0, 2), [[2, 2, 0], [2, 0, 1]]),
        (([[0]], 0, 0, 0), [[0]]),
        (([[0, 1], [1, 0]], 1, 1, 2), [[0, 1], [1, 2]]),
    ],
)
def test_cases(args, expected):
    assert Solution().flood_fill(*args) == expected
