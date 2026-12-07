"""LeetCode 295. Maintain the median of a growing stream of integers.

For an even number of values, return the average of the two middle values.
find_median is called only after at least one insertion.

Example 1:
Input:
    Operations: ["MedianFinder", "add_num", "add_num", "find_median", "add_num", "find_median"]
    Arguments:  [[], [1], [2], [], [3], []]
Output:
    [null, null, null, 1.5, null, 2.0]

https://leetcode.com/problems/find-median-from-data-stream/
"""


class MedianFinder:
    def __init__(self) -> None:
        raise NotImplementedError

    def add_num(self, num: int) -> None:
        raise NotImplementedError

    def find_median(self) -> float:
        raise NotImplementedError
