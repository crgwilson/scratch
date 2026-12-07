"""LeetCode 141. Check whether following next links ever visits the same node twice.

The test constructs any cycle before calling has_cycle. Only the head is
passed to your method. Compare node identity because values can repeat.

Example 1:
Input: head = [3, 2, 0, -4], pos = 1
Output: true

      3 -> 2 -> 0 -> -4
           ^          |
           +----------+

Example 2:
Input: head = [1, 2], pos = 0
Output: true

Example 3:
Input: head = [1], pos = -1
Output: false

https://leetcode.com/problems/linked-list-cycle/
"""

from grind75.judge_types import ListNode


class Solution:
    def has_cycle(self, head: ListNode | None) -> bool:
        raise NotImplementedError
