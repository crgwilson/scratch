import pytest

from grind75.medium.g55_lc0199_binary_tree_right_side_view import Solution
from grind75.judge_types import TreeNode
from ..judge_helpers import tree


@pytest.mark.parametrize(("values", "expected"), [
    ([1, 2, 3, None, 5, None, 4], [1, 3, 4]),
    ([1, 2, 3, 4], [1, 3, 4]),
    ([1, None, 3], [1, 3]),
    ([], []),
])
def test_tree(values, expected):
    assert Solution().right_side_view(tree(values)) == expected
