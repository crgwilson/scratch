"""LeetCode 235. Return the lowest node that has both given nodes as descendants, including itself.

Example 1:
Input: root = [6, 2, 8, 0, 4, 7, 9, null, null, 3, 5], p = 2, q = 8
Output: 6

    6
    +- L: 2
    |  +- L: 0
    |  +- R: 4
    |     +- L: 3
    |     +- R: 5
    +- R: 8
       +- L: 7
       +- R: 9

Example 2:
Input: root = [6, 2, 8, 0, 4, 7, 9, null, null, 3, 5], p = 2, q = 4
Output: 2

Example 3:
Input: root = [2, 1], p = 2, q = 1
Output: 2

https://leetcode.com/problems/lowest-common-ancestor-of-a-binary-search-tree/
"""

from grind75.judge_types import TreeNode


class Solution:
    def lowest_common_ancestor(self, root: TreeNode, p: TreeNode, q: TreeNode) -> TreeNode:
        raise NotImplementedError
