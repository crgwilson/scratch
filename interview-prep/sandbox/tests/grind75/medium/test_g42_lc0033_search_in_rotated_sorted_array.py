import pytest

from grind75.medium.g42_lc0033_search_in_rotated_sorted_array import Solution
from ..judge_helpers import LimitedReads


@pytest.mark.parametrize(
    ("args", "expected"),
    [
        (([4, 5, 6, 7, 0, 1, 2], 0), 4),
        (([4, 5, 6, 7, 0, 1, 2], 3), -1),
        (([1], 1), 0),
        (([1], 0), -1),
        (([3, 1], 1), 1),
        (([1, 3], 3), 1),
    ],
)
def test_cases(args, expected):
    assert Solution().search(*args) == expected


@pytest.mark.parametrize(("target", "expected"), [(2499, 4999), (5000, -1)])
def test_logarithmic_search(target, expected):
    nums = LimitedReads([*range(2500, 5000), *range(2500)], budget=70)
    assert Solution().search(nums, target) == expected
