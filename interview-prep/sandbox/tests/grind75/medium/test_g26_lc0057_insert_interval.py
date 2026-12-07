import pytest

from grind75.medium.g26_lc0057_insert_interval import Solution


@pytest.mark.parametrize(
    ("args", "expected"),
    [
        (([[1, 3], [6, 9]], [2, 5]), [[1, 5], [6, 9]]),
        (([], [5, 7]), [[5, 7]]),
        (([[1, 2], [4, 6], [8, 9]], [2, 8]), [[1, 9]]),
        (([[1, 2]], [3, 4]), [[1, 2], [3, 4]]),
        (([[3, 4]], [1, 2]), [[1, 2], [3, 4]]),
    ],
)
def test_cases(args, expected):
    assert Solution().insert(*args) == expected
