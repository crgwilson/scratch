"""LeetCode 232. Implement a FIFO queue using stack operations.

Push adds to the back. Pop removes and returns the front, and peek reads
it without removing it. Calls to pop and peek have at least one element.

Example 1:
Input:
    Operations: ["MyQueue", "push", "push", "peek", "pop", "empty"]
    Arguments:  [[], [1], [2], [], [], []]
Output:
    [null, null, null, 1, 1, false]

https://leetcode.com/problems/implement-queue-using-stacks/
"""


class MyQueue:
    def __init__(self) -> None:
        raise NotImplementedError

    def push(self, x: int) -> None:
        raise NotImplementedError

    def pop(self) -> int:
        raise NotImplementedError

    def peek(self) -> int:
        raise NotImplementedError

    def empty(self) -> bool:
        raise NotImplementedError
