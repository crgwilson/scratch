"""Implement a hash map from hashable keys to arbitrary values.

Use hashing, handle collisions, and resize as entries accumulate. Do not
delegate storage to Python's dict. initial_capacity is a positive integer.
put adds or updates a key; len counts distinct keys. get returns its default
if absent. remove returns whether a key was present. Use equality for keys.

Example: put("a", 2), put("a", 3), get("a") -> 3 and len(map) -> 1.
"""

from collections.abc import Hashable


class HashMap:
    def __init__(self, initial_capacity: int = 8) -> None:
        raise NotImplementedError

    def __len__(self) -> int:
        raise NotImplementedError

    def put(self, key: Hashable, value: object) -> None:
        raise NotImplementedError

    def get(self, key: Hashable, default: object = None) -> object:
        raise NotImplementedError

    def remove(self, key: Hashable) -> bool:
        raise NotImplementedError
