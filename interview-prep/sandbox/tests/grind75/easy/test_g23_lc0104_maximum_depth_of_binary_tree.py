import pytest

from grind75.easy.g23_lc0104_maximum_depth_of_binary_tree import Solution
from grind75.judge_types import TreeNode
from ..judge_helpers import tree


@pytest.mark.parametrize(("values", "expected"), [
    ([3, 9, 20, None, None, 15, 7], 3),
    ([1, None, 2], 2),
    ([0], 1),
    ([], 0),
])
def test_tree(values, expected):
    assert Solution().max_depth(tree(values)) == expected
