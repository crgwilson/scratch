"""LeetCode 54. Read a rectangular matrix clockwise from the top-left, layer by layer.

Example 1:
Input: matrix = [[1, 2, 3], [4, 5, 6], [7, 8, 9]]
Output: [1, 2, 3, 6, 9, 8, 7, 4, 5]

    1 -> 2 -> 3
              |
    4 -> 5    v
    ^         6
    |         |
    7 <- 8 <- 9

Example 2:
Input: matrix = [[1, 2, 3, 4], [5, 6, 7, 8], [9, 10, 11, 12]]
Output: [1, 2, 3, 4, 8, 12, 11, 10, 9, 5, 6, 7]

https://leetcode.com/problems/spiral-matrix/
"""


class Solution:
    def spiral_order(self, matrix: list[list[int]]) -> list[int]:
        raise NotImplementedError
