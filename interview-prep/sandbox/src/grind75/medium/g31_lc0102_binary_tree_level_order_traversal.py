"""LeetCode 102. Return each tree level from left to right, starting at the root.

Example 1:
Input: root = [3, 9, 20, null, null, 15, 7]
Output: [[3], [9, 20], [15, 7]]

    3
    +- L: 9
    +- R: 20
       +- L: 15
       +- R: 7

Example 2:
Input: root = [1]
Output: [[1]]

Example 3:
Input: root = []
Output: []

https://leetcode.com/problems/binary-tree-level-order-traversal/
"""

from grind75.judge_types import TreeNode


class Solution:
    def level_order(self, root: TreeNode | None) -> list[list[int]]:
        raise NotImplementedError
