"""Implement an unbalanced binary search tree of distinct integers.

Ignore duplicate inserts. contains and remove take O(h) time for a tree of
height h. remove reports whether a value existed. min and max return None
on an empty tree. inorder returns values in ascending order.

Example: insert(4), insert(2), insert(7), remove(4) -> inorder() == [2, 7].
"""


class Node:
    value: int
    left: 'Node | None'
    right: 'Node | None'

    def __init__(self, value: int) -> None:
        raise NotImplementedError


class BinarySearchTree:
    root: Node | None

    def __init__(self) -> None:
        raise NotImplementedError

    def insert(self, value: int) -> None:
        raise NotImplementedError

    def contains(self, value: int) -> bool:
        raise NotImplementedError

    def inorder(self) -> list[int]:
        raise NotImplementedError

    def min(self) -> int | None:
        raise NotImplementedError

    def max(self) -> int | None:
        raise NotImplementedError

    def remove(self, value: int) -> bool:
        raise NotImplementedError
