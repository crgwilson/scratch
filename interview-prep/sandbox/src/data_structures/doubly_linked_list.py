"""Implement a doubly linked list of integers.

Maintain head, tail, and length. Appending at either end returns the new node.
remove and move_to_front receive a node currently in this list and must take
O(1) time. A removed node has both links cleared. Moving a node preserves
its identity and the length. Traversal reports values from either end.

Example: append_tail(1), node = append_tail(2), move_to_front(node) -> [2, 1].
"""


class Node:
    value: int
    prev: 'Node | None'
    next: 'Node | None'

    def __init__(self, value: int) -> None:
        raise NotImplementedError


class DoublyLinkedList:
    head: Node | None
    tail: Node | None

    def __init__(self) -> None:
        raise NotImplementedError

    def __len__(self) -> int:
        raise NotImplementedError

    def append_head(self, value: int) -> Node:
        raise NotImplementedError

    def append_tail(self, value: int) -> Node:
        raise NotImplementedError

    def remove(self, node: Node) -> None:
        raise NotImplementedError

    def move_to_front(self, node: Node) -> None:
        raise NotImplementedError

    def to_list(self) -> list[int]:
        raise NotImplementedError

    def to_list_reverse(self) -> list[int]:
        raise NotImplementedError
