import pytest

from grind75.easy.g21_lc0543_diameter_of_binary_tree import Solution
from grind75.judge_types import TreeNode
from ..judge_helpers import tree


@pytest.mark.parametrize(("values", "expected"), [
    ([1, 2, 3, 4, 5], 3),
    ([1, 2], 1),
    ([1], 0),
    ([1, 2, None, 3, 4, 5, None, None, 6], 4),
])
def test_tree(values, expected):
    assert Solution().diameter_of_binary_tree(tree(values)) == expected
