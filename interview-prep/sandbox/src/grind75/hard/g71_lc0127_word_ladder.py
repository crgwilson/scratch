"""LeetCode 127. Return the shortest one-letter transformation length including both endpoints, or zero.

Each transformed word must be in word_list. The starting word need not
be present. All words have equal length.

Example 1:
Input: begin_word = "hit", end_word = "cog", word_list = ["hot", "dot", "dog", "lot", "log", "cog"]
Output: 5

Example 2:
Input: begin_word = "hit", end_word = "cog", word_list = ["hot", "dot", "dog", "lot", "log"]
Output: 0

https://leetcode.com/problems/word-ladder/
"""


class Solution:
    def ladder_length(self, begin_word: str, end_word: str, word_list: list[str]) -> int:
        raise NotImplementedError
