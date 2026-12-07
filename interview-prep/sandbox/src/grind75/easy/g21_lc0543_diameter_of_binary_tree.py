"""LeetCode 543. Return the greatest number of edges on any path between two nodes.

Example 1:
Input: root = [1, 2, 3, 4, 5]
Output: 3

    1
    +- L: 2
    |  +- L: 4
    |  +- R: 5
    +- R: 3

Example 2:
Input: root = [1, 2]
Output: 1

https://leetcode.com/problems/diameter-of-binary-tree/
"""

from grind75.judge_types import TreeNode


class Solution:
    def diameter_of_binary_tree(self, root: TreeNode | None) -> int:
        raise NotImplementedError
