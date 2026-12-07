import pytest

from grind75.easy.g22_lc0876_middle_of_the_linked_list import Solution
from grind75.judge_types import ListNode
from ..judge_helpers import linked


@pytest.mark.parametrize("values", [[1], [1, 2], [1, 2, 3, 4, 5], [1, 1, 1, 1, 1, 1]])
def test_middle(values):
    head = linked(values)
    middle = head
    for _ in range(len(values) // 2):
        middle = middle.next
    assert Solution().middle_node(head) is middle
