import pytest

from grind75.easy.g12_lc0141_linked_list_cycle import Solution
from grind75.judge_types import ListNode
from ..judge_helpers import linked


@pytest.mark.parametrize(("values", "position"), [
    ([3, 2, 0, -4], 1),
    ([1, 2], 0),
    ([1], 0),
    ([1, 1, 1], -1),
    ([], -1),
])
def test_cycle(values, position):
    head = linked(values)
    nodes = []
    node = head
    while node is not None:
        nodes.append(node)
        node = node.next
    if position >= 0:
        nodes[-1].next = nodes[position]
    assert Solution().has_cycle(head) is (position >= 0)
