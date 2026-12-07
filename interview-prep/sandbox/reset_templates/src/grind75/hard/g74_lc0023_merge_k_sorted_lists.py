"""LeetCode 23. Return a single ascending linked list formed from k sorted lists.

The array may contain empty lists or may itself be empty.

Example 1:
Input: lists = [[1, 4, 5], [1, 3, 4], [2, 6]]
Output: [1, 1, 2, 3, 4, 4, 5, 6]

Example 2:
Input: lists = []
Output: []

Example 3:
Input: lists = [[]]
Output: []

https://leetcode.com/problems/merge-k-sorted-lists/
"""

from grind75.judge_types import ListNode


class Solution:
    def merge_k_lists(self, lists: list[ListNode | None]) -> ListNode | None:
        raise NotImplementedError
