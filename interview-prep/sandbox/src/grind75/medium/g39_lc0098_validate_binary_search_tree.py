"""LeetCode 98. Check strict BST bounds for every node and its descendants.

Example 1:
Input: root = [2, 1, 3]
Output: true

Example 2:
Input: root = [5, 1, 4, null, null, 3, 6]
Output: false

    5
    +- L: 1
    +- R: 4
       +- L: 3
       +- R: 6

https://leetcode.com/problems/validate-binary-search-tree/
"""

from grind75.judge_types import TreeNode


class Solution:
    def is_valid_bst(self, root: TreeNode | None) -> bool:
        raise NotImplementedError
