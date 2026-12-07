"""LeetCode 21. Merge two ascending linked lists into one ascending list.

Example 1:
Input: list1 = [1, 2, 4], list2 = [1, 3, 4]
Output: [1, 1, 2, 3, 4, 4]

    list1   1 -> 2 -> 4
    list2   1 -> 3 -> 4
    result  1 -> 1 -> 2 -> 3 -> 4 -> 4

Example 2:
Input: list1 = [], list2 = []
Output: []

Example 3:
Input: list1 = [], list2 = [0]
Output: [0]

https://leetcode.com/problems/merge-two-sorted-lists/
"""

from grind75.judge_types import ListNode


class Solution:
    def merge_two_lists(self, list1: ListNode | None, list2: ListNode | None) -> ListNode | None:
        raise NotImplementedError
