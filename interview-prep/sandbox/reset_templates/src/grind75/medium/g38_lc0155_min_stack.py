"""LeetCode 155. Implement a stack with constant-time top, pop, push and minimum operations.

Pop removes the top value. top and get_min read values without removing
them. The judge only calls these methods on a nonempty stack.

Example 1:
Input:
    Operations: ["MinStack", "push", "push", "push", "get_min", "pop", "top", "get_min"]
    Arguments:  [[], [-2], [0], [-3], [], [], [], []]
Output:
    [null, null, null, null, -3, null, 0, -2]

https://leetcode.com/problems/min-stack/
"""


class MinStack:
    def __init__(self) -> None:
        raise NotImplementedError

    def push(self, val: int) -> None:
        raise NotImplementedError

    def pop(self) -> None:
        raise NotImplementedError

    def top(self) -> int:
        raise NotImplementedError

    def get_min(self) -> int:
        raise NotImplementedError
