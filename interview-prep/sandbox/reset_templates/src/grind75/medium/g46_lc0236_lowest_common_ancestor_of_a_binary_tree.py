"""LeetCode 236. Return the lowest shared ancestor of two nodes in a general binary tree.

Example 1:
Input: root = [3, 5, 1, 6, 2, 0, 8, null, null, 7, 4], p = 5, q = 1
Output: 3

    3
    +- L: 5
    |  +- L: 6
    |  +- R: 2
    |     +- L: 7
    |     +- R: 4
    +- R: 1
       +- L: 0
       +- R: 8

Example 2:
Input: root = [3, 5, 1, 6, 2, 0, 8, null, null, 7, 4], p = 5, q = 4
Output: 5

Example 3:
Input: root = [1, 2], p = 1, q = 2
Output: 1

https://leetcode.com/problems/lowest-common-ancestor-of-a-binary-tree/
"""

from grind75.judge_types import TreeNode


class Solution:
    def lowest_common_ancestor(self, root: TreeNode, p: TreeNode, q: TreeNode) -> TreeNode:
        raise NotImplementedError
