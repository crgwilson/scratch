"""LeetCode 226. Swap the left and right subtrees throughout a binary tree.

Example 1:
Input: root = [4, 2, 7, 1, 3, 6, 9]
Output: [4, 7, 2, 9, 6, 3, 1]

    4
    +- L: 2
    |  +- L: 1
    |  +- R: 3
    +- R: 7
       +- L: 6
       +- R: 9

Example 2:
Input: root = [2, 1, 3]
Output: [2, 3, 1]

Example 3:
Input: root = []
Output: []

https://leetcode.com/problems/invert-binary-tree/
"""

from grind75.judge_types import TreeNode


class Solution:
    def invert_tree(self, root: TreeNode | None) -> TreeNode | None:
        raise NotImplementedError
