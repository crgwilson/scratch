"""LeetCode 104. Count the nodes on a longest path from the root to a leaf.

Example 1:
Input: root = [3, 9, 20, null, null, 15, 7]
Output: 3

    3
    +- L: 9
    +- R: 20
       +- L: 15
       +- R: 7

Example 2:
Input: root = [1, null, 2]
Output: 2

https://leetcode.com/problems/maximum-depth-of-binary-tree/
"""

from grind75.judge_types import TreeNode


class Solution:
    def max_depth(self, root: TreeNode | None) -> int:
        raise NotImplementedError
