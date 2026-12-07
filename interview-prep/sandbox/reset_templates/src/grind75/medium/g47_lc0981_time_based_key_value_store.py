"""LeetCode 981. Track timestamped values per key and return the latest value at or before a given time.

Timestamps passed to set strictly increase. Return the empty string if
a key has no value at or before the requested timestamp.

Example 1:
Input:
    Operations: ["TimeMap", "set", "get", "get", "set", "get", "get"]
    Arguments:  [[], ["foo", "bar", 1], ["foo", 1], ["foo", 3], ["foo", "bar2", 4], ["foo", 4], ["foo", 5]]
Output:
    [null, null, "bar", "bar", null, "bar2", "bar2"]

https://leetcode.com/problems/time-based-key-value-store/
"""


class TimeMap:
    def __init__(self) -> None:
        raise NotImplementedError

    def set(self, key: str, value: str, timestamp: int) -> None:
        raise NotImplementedError

    def get(self, key: str, timestamp: int) -> str:
        raise NotImplementedError
