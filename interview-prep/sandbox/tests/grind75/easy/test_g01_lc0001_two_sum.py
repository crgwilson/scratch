import pytest

from grind75.easy.g01_lc0001_two_sum import Solution


@pytest.mark.parametrize(
    ("args", "expected"),
    [
        (([2, 7, 11, 15], 9), [0, 1]),
        (([3, 3], 6), [0, 1]),
        (([-1, -2, -3, -4, -5], -8), [2, 4]),
        (([3, 2, 4], 6), [1, 2]),
    ],
)
def test_cases(args, expected):
    assert sorted(Solution().two_sum(*args)) == expected


@pytest.mark.performance
def test_large_input(check_speed):
    nums = [0] * 9998 + [1, 2]
    assert sorted(check_speed(Solution().two_sum, nums, 3)) == [9998, 9999]
