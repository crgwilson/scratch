import pytest

from grind75.medium.g39_lc0098_validate_binary_search_tree import Solution
from grind75.judge_types import TreeNode
from ..judge_helpers import tree


@pytest.mark.parametrize(("values", "expected"), [
    ([2, 1, 3], True),
    ([5, 1, 4, None, None, 3, 6], False),
    ([2, 2, 2], False),
    ([5, 4, 6, None, None, 3, 7], False),
    ([-2147483648, None, 2147483647], True),
])
def test_tree(values, expected):
    assert Solution().is_valid_bst(tree(values)) == expected
