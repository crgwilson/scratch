import pytest

from grind75.medium.g66_lc0230_kth_smallest_element_in_a_bst import Solution
from grind75.judge_types import TreeNode
from ..judge_helpers import tree


@pytest.mark.parametrize(("values", "k", "expected"), [
    ([3, 1, 4, None, 2], 1, 1),
    ([5, 3, 6, 2, 4, None, None, 1], 3, 3),
    ([2, 1, 3], 3, 3),
    ([0], 1, 0),
])
def test_rank(values, k, expected):
    assert Solution().kth_smallest(tree(values), k) == expected
