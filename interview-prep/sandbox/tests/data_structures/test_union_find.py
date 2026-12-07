from random import Random

from data_structures.union_find import UnionFind


def test_merge_components_and_count():
    sets = UnionFind(6)
    assert sets.component_count() == 6
    assert not sets.union(0, 0)
    for left, right in [(0, 1), (2, 3), (4, 5), (3, 5)]:
        assert sets.union(left, right)
    assert sets.component_count() == 2
    assert not sets.connected(0, 4)
    assert sets.connected(2, 4)
    assert sets.union(1, 5)
    assert not sets.union(0, 4)
    assert len({sets.find(i) for i in range(6)}) == sets.component_count() == 1


def test_mixed_operations_against_component_labels():
    random = Random(91)
    size = 31
    sets = UnionFind(size)
    groups = list(range(size))
    for _ in range(150):
        left, right = random.randrange(size), random.randrange(size)
        left_group, right_group = groups[left], groups[right]
        assert sets.connected(left, right) == (left_group == right_group)
        assert sets.union(left, right) == (left_group != right_group)
        groups = [left_group if group == right_group else group for group in groups]
        assert sets.component_count() == len(set(groups))
        assert sets.find(left) == sets.find(right)


def test_empty_and_singleton():
    assert UnionFind(0).component_count() == 0
    sets = UnionFind(1)
    assert sets.find(0) == 0
    assert sets.connected(0, 0)
    assert not sets.union(0, 0)
    assert sets.component_count() == 1
