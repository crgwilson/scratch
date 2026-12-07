"""LeetCode 542. Return the distance to the nearest zero for every cell using orthogonal steps.

Example 1:
Input: mat = [[0, 0, 0], [0, 1, 0], [0, 0, 0]]
Output: [[0, 0, 0], [0, 1, 0], [0, 0, 0]]

Example 2:
Input: mat = [[0, 0, 0], [0, 1, 0], [1, 1, 1]]
Output: [[0, 0, 0], [0, 1, 0], [1, 2, 1]]

    Input grid   Distances
    0 0 0        0 0 0
    0 1 0        0 1 0
    1 1 1        1 2 1

https://leetcode.com/problems/01-matrix/
"""


class Solution:
    def update_matrix(self, mat: list[list[int]]) -> list[list[int]]:
        raise NotImplementedError
