"""LeetCode 79. Find a word by moving between orthogonal neighbors without reusing a cell.

Example 1:
Input: board = [
    ["A", "B", "C", "E"],
    ["S", "F", "C", "S"],
    ["A", "D", "E", "E"],
], word = "ABCCED"
Output: true

    A > B > C   E
            v
    S   F   C   S
            v
    A   D < E   E

Example 2:
Input: board = [
    ["A", "B", "C", "E"],
    ["S", "F", "C", "S"],
    ["A", "D", "E", "E"],
], word = "SEE"
Output: true

Example 3:
Input: board = [
    ["A", "B", "C", "E"],
    ["S", "F", "C", "S"],
    ["A", "D", "E", "E"],
], word = "ABCB"
Output: false

https://leetcode.com/problems/word-search/
"""


class Solution:
    def exist(self, board: list[list[str]], word: str) -> bool:
        raise NotImplementedError
