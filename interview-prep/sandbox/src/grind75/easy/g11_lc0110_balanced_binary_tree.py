"""LeetCode 110. Check that the subtree heights differ by at most one at every node.

Example 1:
Input: root = [3, 9, 20, null, null, 15, 7]
Output: true

    3
    +- L: 9
    +- R: 20
       +- L: 15
       +- R: 7

Example 2:
Input: root = [1, 2, 2, 3, 3, null, null, 4, 4]
Output: false

Example 3:
Input: root = []
Output: true

https://leetcode.com/problems/balanced-binary-tree/
"""

from grind75.judge_types import TreeNode


class Solution:
    def is_balanced(self, root: TreeNode | None) -> bool:
        raise NotImplementedError
