import pytest

from data_structures.max_heap import MaxHeap


def check_heap(heap, expected):
    assert len(heap) == len(expected)
    assert sorted(heap.items) == sorted(expected)
    assert heap.peek() == max(expected, default=None)
    for child in range(1, len(heap.items)):
        assert heap.items[(child - 1) // 2] >= heap.items[child]


@pytest.mark.parametrize("values", [[], [-5], [1, 7, 2, 0, 7, -4, 5], list(range(31))])
def test_heapify_does_not_mutate_input_and_pops_in_order(values):
    original = values.copy()
    expected = original.copy()
    heap = MaxHeap(values)
    check_heap(heap, expected)
    assert values == expected

    while expected:
        top = max(expected)
        assert heap.pop() == top
        expected.remove(top)
        check_heap(heap, expected)
    assert heap.pop() is None
    assert heap.peek() is None
    assert values == original


def test_interleaved_operations_and_reuse():
    heap = MaxHeap()
    for value in [4, -1, 4, 2, 12]:
        heap.push(value)
    check_heap(heap, [4, -1, 4, 2, 12])
    assert heap.pop() == 12
    assert heap.pop() == 4
    heap.push(20)
    check_heap(heap, [-1, 2, 4, 20])
    assert [heap.pop() for _ in range(4)] == [20, 4, 2, -1]
    heap.push(0)
    check_heap(heap, [0])
