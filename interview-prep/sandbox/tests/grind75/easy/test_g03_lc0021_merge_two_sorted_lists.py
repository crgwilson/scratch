import pytest

from grind75.easy.g03_lc0021_merge_two_sorted_lists import Solution
from grind75.judge_types import ListNode
from ..judge_helpers import linked, list_values


@pytest.mark.parametrize(("left", "right", "expected"), [
    ([1, 2, 4], [1, 3, 4], [1, 1, 2, 3, 4, 4]),
    ([], [], []),
    ([], [0], [0]),
    ([-5, -2, -2], [-4, 1], [-5, -4, -2, -2, 1]),
])
def test_merge(left, right, expected):
    result = Solution().merge_two_lists(linked(left), linked(right))
    assert list_values(result) == expected
