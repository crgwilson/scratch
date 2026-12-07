import pytest

from data_structures.singly_linked_list import SinglyLinkedList


def check_chain(linked, expected):
    assert len(linked) == len(expected)
    node = linked.head
    last = None
    for value in expected:
        assert node is not None and node.value == value
        last, node = node, node.next
    assert node is None
    assert linked.tail is last
    assert linked.to_list() == expected


@pytest.mark.parametrize("end", ["head", "tail"])
def test_empty_singleton_and_reuse(end):
    linked = SinglyLinkedList()
    pop = getattr(linked, f"pop_{end}")
    check_chain(linked, [])
    assert pop() is None
    linked.append_tail(4)
    check_chain(linked, [4])
    assert pop() == 4
    check_chain(linked, [])
    linked.append_head(7)
    check_chain(linked, [7])


def test_mutations_and_reverse_preserve_nodes():
    linked = SinglyLinkedList()
    linked.reverse()
    check_chain(linked, [])
    linked.append_tail(2)
    linked.append_head(1)
    linked.append_tail(2)
    first, middle, last = linked.head, linked.head.next, linked.tail
    check_chain(linked, [1, 2, 2])
    linked.reverse()
    check_chain(linked, [2, 2, 1])
    assert linked.head is last
    assert last.next is middle
    assert middle.next is first
    assert linked.tail is first
    assert linked.pop_tail() == 1
    assert linked.pop_head() == 2
    check_chain(linked, [2])
    assert linked.head is middle
