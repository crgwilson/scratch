"""LeetCode 199. Return the rightmost visible node value at each depth.

Example 1:
Input: root = [1, 2, 3, null, 5, null, 4]
Output: [1, 3, 4]

    1
    +- L: 2
    |  +- R: 5
    +- R: 3
       +- R: 4

Example 2:
Input: root = [1, 2, 3, 4, null, null, null, 5]
Output: [1, 3, 4, 5]

Example 3:
Input: root = [1, null, 3]
Output: [1, 3]

Example 4:
Input: root = []
Output: []

https://leetcode.com/problems/binary-tree-right-side-view/
"""

from grind75.judge_types import TreeNode


class Solution:
    def right_side_view(self, root: TreeNode | None) -> list[int]:
        raise NotImplementedError
