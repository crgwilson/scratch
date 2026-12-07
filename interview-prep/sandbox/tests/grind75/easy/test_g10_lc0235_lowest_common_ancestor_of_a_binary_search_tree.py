import pytest

from grind75.easy.g10_lc0235_lowest_common_ancestor_of_a_binary_search_tree import Solution
from grind75.judge_types import TreeNode
from ..judge_helpers import tree


@pytest.mark.parametrize(("values", "p", "q", "ancestor"), [
    ([6, 2, 8, 0, 4, 7, 9, None, None, 3, 5], 2, 8, 6),
    ([6, 2, 8, 0, 4, 7, 9, None, None, 3, 5], 2, 4, 2),
    ([6, 2, 8, 0, 4, 7, 9, None, None, 3, 5], 5, 3, 4),
    ([2, 1], 2, 1, 2),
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
