import pytest

from grind75.medium.g46_lc0236_lowest_common_ancestor_of_a_binary_tree import Solution
from grind75.judge_types import TreeNode
from ..judge_helpers import tree


@pytest.mark.parametrize(("values", "p", "q", "ancestor"), [
    ([3, 5, 1, 6, 2, 0, 8, None, None, 7, 4], 5, 1, 3),
    ([3, 5, 1, 6, 2, 0, 8, None, None, 7, 4], 5, 4, 5),
    ([3, 5, 1, 6, 2, 0, 8, None, None, 7, 4], 7, 4, 2),
    ([1, 2], 2, 1, 1),
])
def test_lca(values, p, q, ancestor):
    root = tree(values)
    nodes = {}
    pending = [root]
    while pending:
        node = pending.pop()
        nodes[node.val] = node
        pending.extend(child for child in (node.left, node.right) if child is not None)
    assert Solution().lowest_common_ancestor(root, nodes[p], nodes[q]) is nodes[ancestor]
