"""LeetCode 133. Return a deep copy of a connected undirected graph.

Create distinct nodes, including when the graph contains cycles. Return
None for an empty graph. Nodes have unique labels in the input.

Example 1:
Input: adj_list = [[2, 4], [1, 3], [2, 4], [1, 3]]
Output: [[2, 4], [1, 3], [2, 4], [1, 3]]

    1 --- 2
    |     |
    4 --- 3

Example 2:
Input: adj_list = [[]]
Output: [[]]

Example 3:
Input: adj_list = []
Output: []

https://leetcode.com/problems/clone-graph/
"""

from grind75.judge_types import Node


class Solution:
    def clone_graph(self, node: Node | None) -> Node | None:
        raise NotImplementedError
