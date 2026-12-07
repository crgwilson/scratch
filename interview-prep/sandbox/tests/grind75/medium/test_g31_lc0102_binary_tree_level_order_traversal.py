import pytest

from grind75.medium.g31_lc0102_binary_tree_level_order_traversal import Solution
from grind75.judge_types import TreeNode
from ..judge_helpers import tree


@pytest.mark.parametrize(("values", "expected"), [
    ([3, 9, 20, None, None, 15, 7], [[3], [9, 20], [15, 7]]),
    ([1, None, 2, 3], [[1], [2], [3]]),
    ([], []),
    ([0], [[0]]),
])
def test_tree(values, expected):
    assert Solution().level_order(tree(values)) == expected
