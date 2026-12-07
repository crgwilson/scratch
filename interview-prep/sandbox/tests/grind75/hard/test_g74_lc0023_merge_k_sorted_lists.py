import pytest

from grind75.hard.g74_lc0023_merge_k_sorted_lists import Solution
from grind75.judge_types import ListNode
from ..judge_helpers import linked, list_values


@pytest.mark.parametrize(("values", "expected"), [
    ([[1, 4, 5], [1, 3, 4], [2, 6]], [1, 1, 2, 3, 4, 4, 5, 6]),
    ([], []),
    ([[]], []),
    ([[], [-2, -2], [], [-3, 1]], [-3, -2, -2, 1]),
])
def test_merge(values, expected):
    assert list_values(Solution().merge_k_lists([linked(row) for row in values])) == expected


@pytest.mark.performance
def test_many_lists(check_speed):
    heads = [ListNode(i) for i in range(4999, -5001, -1)]
    assert list_values(check_speed(Solution().merge_k_lists, heads)) == list(range(-5000, 5000))
