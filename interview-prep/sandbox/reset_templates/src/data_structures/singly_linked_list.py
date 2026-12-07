"""Implement a singly linked list of integers.

Maintain head, tail, and length. Both append methods and pop_head take O(1)
time. pop_tail may walk the list. Empty pops return None. Reverse by
relinking existing nodes in place. to_list reports values from head to tail.

Example: append_tail(2), append_head(1), reverse() -> [2, 1].
"""


class Node:
    value: int
    next: 'Node | None'

    def __init__(self, value: int) -> None:
        raise NotImplementedError


class SinglyLinkedList:
    head: Node | None
    tail: Node | None

    def __init__(self) -> None:
        raise NotImplementedError

    def __len__(self) -> int:
        raise NotImplementedError

    def append_head(self, value: int) -> None:
        raise NotImplementedError

    def append_tail(self, value: int) -> None:
        raise NotImplementedError

    def pop_head(self) -> int | None:
        raise NotImplementedError

    def pop_tail(self) -> int | None:
        raise NotImplementedError

    def reverse(self) -> None:
        raise NotImplementedError

    def to_list(self) -> list[int]:
        raise NotImplementedError
