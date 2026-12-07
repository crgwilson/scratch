"""LeetCode 1235. Maximize total profit over nonoverlapping jobs. Adjacent endpoints may touch.

Example 1:
Input: start_time = [1, 2, 3, 3], end_time = [3, 4, 5, 6], profit = [50, 10, 40, 70]
Output: 120

    Time      1   2   3   4   5   6
    Job 0     [-------]             +50
    Job 1         [-------]         +10
    Job 2             [-------]     +40
    Job 3             [-----------] +70

Example 2:
Input: start_time = [1, 2, 3, 4, 6], end_time = [3, 5, 10, 6, 9], profit = [20, 20, 100, 70, 60]
Output: 150

Example 3:
Input: start_time = [1, 1, 1], end_time = [2, 3, 4], profit = [5, 6, 4]
Output: 6

https://leetcode.com/problems/maximum-profit-in-job-scheduling/
"""


class Solution:
    def job_scheduling(self, start_time: list[int], end_time: list[int], profit: list[int]) -> int:
        raise NotImplementedError
