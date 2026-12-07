import pytest

from data_structures.binary_search_tree import BinarySearchTree


def check_tree(tree, expected):
    def values(node, lower, upper):
        if node is None:
            return []
        assert lower < node.value < upper
        return [
            *values(node.left, lower, node.value),
            node.value,
            *values(node.right, node.value, upper),
        ]

    ordered = sorted(expected)
    assert tree.inorder() == ordered
    assert values(tree.root, float("-inf"), float("inf")) == ordered
    assert tree.min() == (ordered[0] if ordered else None)
    assert tree.max() == (ordered[-1] if ordered else None)


@pytest.mark.parametrize("remove", [1, 12, 10, 8])
def test_remove_leaf_one_child_two_children_or_root(remove):
    tree = BinarySearchTree()
    values = [8, 3, 10, 1, 6, 9, 12, 14, 4, 7]
    for item in values + [8, 12]:
        tree.insert(item)
    check_tree(tree, values)
    assert tree.contains(remove)
    assert tree.remove(remove)
    assert not tree.contains(remove)
    assert not tree.remove(remove)
    check_tree(tree, set(values) - {remove})


def test_remove_last_node_then_reuse():
    tree = BinarySearchTree()
    check_tree(tree, [])
    assert not tree.remove(0)
    tree.insert(0)
    assert tree.remove(0)
    check_tree(tree, [])
    tree.insert(-5)
    check_tree(tree, [-5])
