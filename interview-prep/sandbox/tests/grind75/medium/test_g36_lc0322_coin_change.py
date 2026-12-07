import pytest

from grind75.medium.g36_lc0322_coin_change import Solution


@pytest.mark.parametrize(
    ("args", "expected"),
    [
        (([1, 2, 5], 11), 3),
        (([2], 3), -1),
        (([1], 0), 0),
        (([1, 3, 4], 6), 2),
        (([2147483647], 2), -1),
    ],
)
def test_cases(args, expected):
    assert Solution().coin_change(*args) == expected


@pytest.mark.performance
def test_large_input(check_speed):
    assert check_speed(Solution().coin_change, [2, 6, 14, 50], 9999) == -1
