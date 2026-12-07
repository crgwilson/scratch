"""LeetCode 876. Return the original middle node, choosing the second middle for even lengths.

Example 1:
Input: head = [1, 2, 3, 4, 5]
Output: [3, 4, 5]

    1 -> 2 -> [3] -> 4 -> 5
              middle

Example 2:
Input: head = [1, 2, 3, 4, 5, 6]
Output: [4, 5, 6]

https://leetcode.com/problems/middle-of-the-linked-list/
"""

from grind75.judge_types import ListNode


class Solution:
    def middle_node(self, head: ListNode) -> ListNode:
        raise NotImplementedError
