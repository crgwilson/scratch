"""LeetCode 105. Rebuild the unique tree from its preorder and inorder traversals.

Example 1:
Input: preorder = [3, 9, 20, 15, 7], inorder = [9, 3, 15, 20, 7]
Output: [3, 9, 20, null, null, 15, 7]

    3
    +- L: 9
    +- R: 20
       +- L: 15
       +- R: 7

Example 2:
Input: preorder = [-1], inorder = [-1]
Output: [-1]

https://leetcode.com/problems/construct-binary-tree-from-preorder-and-inorder-traversal/
"""

from grind75.judge_types import TreeNode


class Solution:
    def build_tree(self, preorder: list[int], inorder: list[int]) -> TreeNode | None:
        raise NotImplementedError
