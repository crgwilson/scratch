"""LeetCode 733. Recolor the seed pixel and all orthogonally connected pixels of its original color.

Example 1:
Input: image = [[1, 1, 1], [1, 1, 0], [1, 0, 1]], sr = 1, sc = 1, color = 2
Output: [[2, 2, 2], [2, 2, 0], [2, 0, 1]]

    Before    After
    1 1 1     2 2 2
    1 1 0     2 2 0
    1 0 1     2 0 1

Example 2:
Input: image = [[0, 0, 0], [0, 0, 0]], sr = 0, sc = 0, color = 0
Output: [[0, 0, 0], [0, 0, 0]]

https://leetcode.com/problems/flood-fill/
"""


class Solution:
    def flood_fill(self, image: list[list[int]], sr: int, sc: int, color: int) -> list[list[int]]:
        raise NotImplementedError
