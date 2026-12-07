import pytest

from grind75.medium.g32_lc0133_clone_graph import Solution
from grind75.judge_types import Node


@pytest.mark.parametrize("adjacency", [[], [[]], [[2], [1]], [[2, 4], [1, 3], [2, 4], [1, 3]]])
def test_clone(adjacency):
    originals = {i: Node(i) for i in range(1, len(adjacency) + 1)}
    for i, neighbors in enumerate(adjacency, 1):
        originals[i].neighbors = [originals[value] for value in neighbors]

    clone = Solution().clone_graph(originals.get(1))
    if not adjacency:
        assert clone is None
        return

    assert clone.val == 1
    seen = {}
    pending = [clone]
    while pending:
        node = pending.pop()
        if node.val in seen:
            assert node is seen[node.val]
            continue
        seen[node.val] = node
        assert node not in originals.values()
        assert sorted(neighbor.val for neighbor in node.neighbors) == sorted(adjacency[node.val - 1])
        pending.extend(node.neighbors)
    assert seen.keys() == originals.keys()
