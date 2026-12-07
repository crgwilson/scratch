"""Implement disjoint sets over integers 0 through size - 1.

find returns a representative. It is shared by all members of a component
and may change after a union. union returns True only when two components
merge. connected checks membership and component_count reports the current
number of components. Assume all element indices are valid. Combine path
compression with union by size or rank.

Example: union(0, 1), union(1, 2), connected(0, 2) -> True.
"""


class UnionFind:
    def __init__(self, size: int) -> None:
        raise NotImplementedError

    def find(self, element: int) -> int:
        raise NotImplementedError

    def union(self, left: int, right: int) -> bool:
        raise NotImplementedError

    def connected(self, left: int, right: int) -> bool:
        raise NotImplementedError

    def component_count(self) -> int:
        raise NotImplementedError
