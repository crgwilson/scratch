import pytest

from grind75.easy.g18_lc0206_reverse_linked_list import Solution
from grind75.judge_types import ListNode
from ..judge_helpers import linked, list_values


@pytest.mark.parametrize("values", [[], [1], [1, 2], [1, -2, 3, 3]])
def test_reverse(values):
    assert list_values(Solution().reverse_list(linked(values))) == values[::-1]


@pytest.mark.performance
def test_large_input(check_speed):
    values = list(range(-2500, 2500))
    assert list_values(check_speed(Solution().reverse_list, linked(values))) == values[::-1]
