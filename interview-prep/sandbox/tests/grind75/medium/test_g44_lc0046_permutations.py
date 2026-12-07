from itertools import permutations
import pytest

from grind75.medium.g44_lc0046_permutations import Solution


@pytest.mark.parametrize(
    ("args", "expected"),
    [
        (([1, 2, 3],), [[1, 2, 3], [1, 3, 2], [2, 1, 3], [2, 3, 1], [3, 1, 2], [3, 2, 1]]),
        (([0, -1],), [[-1, 0], [0, -1]]),
        (([1],), [[1]]),
    ],
)
def test_cases(args, expected):
    assert sorted(Solution().permute(*args)) == expected


@pytest.mark.performance
def test_large_input(check_speed):
    nums = list(range(6))
    assert sorted(map(tuple, check_speed(Solution().permute, nums))) == list(permutations(nums))
