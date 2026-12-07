from data_structures.doubly_linked_list import DoublyLinkedList


def check_links(linked, *nodes):
    assert len(linked) == len(nodes)
    values = [node.value for node in nodes]
    assert linked.head is (nodes[0] if nodes else None)
    assert linked.tail is (nodes[-1] if nodes else None)
    for i, node in enumerate(nodes):
        assert node.prev is (nodes[i - 1] if i else None)
        assert node.next is (nodes[i + 1] if i + 1 < len(nodes) else None)
    assert linked.to_list() == values
    assert linked.to_list_reverse() == values[::-1]


def test_remove_interior_and_ends():
    linked = DoublyLinkedList()
    check_links(linked)
    middle = linked.append_tail(2)
    first = linked.append_head(1)
    last = linked.append_tail(2)
    check_links(linked, first, middle, last)
    linked.remove(middle)
    assert middle.prev is middle.next is None
    check_links(linked, first, last)
    linked.remove(first)
    assert first.prev is first.next is None
    check_links(linked, last)
    linked.remove(last)
    check_links(linked)
    check_links(linked, linked.append_tail(4))


def test_move_existing_nodes():
    linked = DoublyLinkedList()
    first, middle, last = [linked.append_tail(value) for value in (1, 1, 3)]
    linked.move_to_front(first)
    check_links(linked, first, middle, last)
    linked.move_to_front(last)
    check_links(linked, last, first, middle)
    linked.move_to_front(first)
    check_links(linked, first, last, middle)
