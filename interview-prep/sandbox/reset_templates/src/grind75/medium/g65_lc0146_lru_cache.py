"""LeetCode 146. Implement a fixed-capacity least-recently-used cache with O(1) average get and put.

get returns -1 for a missing key. A successful get or put makes the key
most recent. Evict the least recent key when a new key exceeds capacity.

Example 1:
Input:
    Operations: ["LRUCache", "put", "put", "get", "put", "get", "put", "get", "get", "get"]
    Arguments:  [[2], [1, 1], [2, 2], [1], [3, 3], [2], [4, 4], [1], [3], [4]]
Output:
    [null, null, null, 1, null, -1, null, -1, 3, 4]

https://leetcode.com/problems/lru-cache/
"""


class LRUCache:
    def __init__(self, capacity: int) -> None:
        raise NotImplementedError

    def get(self, key: int) -> int:
        raise NotImplementedError

    def put(self, key: int, value: int) -> None:
        raise NotImplementedError
