import pytest

from grind75.easy.g11_lc0110_balanced_binary_tree import Solution
from grind75.judge_types import TreeNode
from ..judge_helpers import tree


@pytest.mark.parametrize(("values", "expected"), [
    ([3, 9, 20, None, None, 15, 7], True),
    ([1, 2, 2, 3, 3, None, None, 4, 4], False),
    ([1, 2, 2, 3, None, None, 3, 4, None, None, 4], False),
    ([], True),
    ([1], True),
])
def test_tree(values, expected):
    assert Solution().is_balanced(tree(values)) == expected
