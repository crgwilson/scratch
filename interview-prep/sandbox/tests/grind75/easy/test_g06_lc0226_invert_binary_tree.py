import pytest

from grind75.easy.g06_lc0226_invert_binary_tree import Solution
from grind75.judge_types import TreeNode
from ..judge_helpers import tree, tree_values


@pytest.mark.parametrize(("values", "expected"), [
    ([4, 2, 7, 1, 3, 6, 9], [4, 7, 2, 9, 6, 3, 1]),
    ([1, None, 2, 3], [1, 2, None, None, 3]),
    ([], []),
    ([5], [5]),
])
def test_tree(values, expected):
    assert tree_values(Solution().invert_tree(tree(values))) == expected
