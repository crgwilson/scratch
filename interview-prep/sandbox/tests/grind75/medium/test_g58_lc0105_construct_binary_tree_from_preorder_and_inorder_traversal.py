import pytest

from grind75.medium.g58_lc0105_construct_binary_tree_from_preorder_and_inorder_traversal import Solution
from grind75.judge_types import TreeNode
from ..judge_helpers import tree_values


@pytest.mark.parametrize(("preorder", "inorder", "expected"), [
    ([3, 9, 20, 15, 7], [9, 3, 15, 20, 7], [3, 9, 20, None, None, 15, 7]),
    ([-1], [-1], [-1]),
    ([1, 2, 3], [1, 2, 3], [1, None, 2, None, 3]),
    ([1, 2, 3], [3, 2, 1], [1, 2, None, 3]),
])
def test_construct(preorder, inorder, expected):
    assert tree_values(Solution().build_tree(preorder, inorder)) == expected
