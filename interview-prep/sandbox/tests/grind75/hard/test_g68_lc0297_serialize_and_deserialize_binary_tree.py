import pytest

from grind75.hard.g68_lc0297_serialize_and_deserialize_binary_tree import Codec
from grind75.judge_types import TreeNode
from ..judge_helpers import tree, tree_values


@pytest.mark.parametrize("values", [[], [1], [1, 2, 3, None, None, 4, 5], [0, None, 0, -12], [-1000, 1000]])
def test_round_trip(values):
    writer = Codec()
    reader = Codec()
    serialized = writer.serialize(tree(values))
    assert isinstance(serialized, str)
    writer.serialize(tree([42, 41, 43]))
    assert tree_values(reader.deserialize(serialized)) == values
