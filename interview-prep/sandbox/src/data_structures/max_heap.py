"""Implement an array-backed max heap of integers.

Store entries in heap order in items. The constructor accepts an optional
list, builds a heap in O(n), and leaves the supplied list alone. push and
pop take O(log n); peek takes O(1). Empty peek and pop return None.

Example: MaxHeap([3, 1, 7]).pop() returns 7.
"""


class MaxHeap:
    items: list[int]

    def __init__(self, values: list[int] | None = None) -> None:
        raise NotImplementedError

    def __len__(self) -> int:
        raise NotImplementedError

    def push(self, value: int) -> None:
        raise NotImplementedError

    def peek(self) -> int | None:
        raise NotImplementedError

    def pop(self) -> int | None:
        raise NotImplementedError
