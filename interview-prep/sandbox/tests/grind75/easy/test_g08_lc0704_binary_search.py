import pytest

from grind75.easy.g08_lc0704_binary_search import Solution
from ..judge_helpers import LimitedReads


@pytest.mark.parametrize(
    ("args", "expected"),
    [
        (([-1, 0, 3, 5, 9, 12], 9), 4),
        (([-1, 0, 3, 5, 9, 12], 2), -1),
        (([5], 5), 0),
        (([5], -5), -1),
        (([2, 5], 2), 0),
    ],
)
def test_cases(args, expected):
    assert Solution().search(*args) == expected


@pytest.mark.parametrize(("target", "expected"), [(9999, 9999), (-1, -1)])
def test_logarithmic_search(target, expected):
    nums = LimitedReads(range(10000), budget=60)
    assert Solution().search(nums, target) == expected
