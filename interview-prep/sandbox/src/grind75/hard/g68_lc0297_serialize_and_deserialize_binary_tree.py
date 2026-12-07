"""LeetCode 297. Encode any binary tree as a string and reconstruct its values and shape.

Choose your own string format. A fresh Codec instance must be able to
decode the string, including the encoding of an empty tree.

Example 1:
Input: root = [1, 2, 3, null, null, 4, 5]
Output after round trip: [1, 2, 3, null, null, 4, 5]

    1
    +- L: 2
    +- R: 3
       +- L: 4
       +- R: 5

Example 2:
Input: root = []
Output after round trip: []

https://leetcode.com/problems/serialize-and-deserialize-binary-tree/
"""

from grind75.judge_types import TreeNode


class Codec:
    def serialize(self, root: TreeNode | None) -> str:
        raise NotImplementedError

    def deserialize(self, data: str) -> TreeNode | None:
        raise NotImplementedError
