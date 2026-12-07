"""LeetCode 230. Return the value with ascending rank k, where the smallest has rank one.

The judge supplies a nonempty BST and a rank that exists in that tree.

Example 1:
Input: root = [3, 1, 4, null, 2], k = 1
Output: 1

    3
    +- L: 1
    |  +- R: 2
    +- R: 4

Example 2:
Input: root = [5, 3, 6, 2, 4, null, null, 1], k = 3
Output: 3

https://leetcode.com/problems/kth-smallest-element-in-a-bst/
"""

from grind75.judge_types import TreeNode


class Solution:
    def kth_smallest(self, root: TreeNode, k: int) -> int:
        raise NotImplementedError
