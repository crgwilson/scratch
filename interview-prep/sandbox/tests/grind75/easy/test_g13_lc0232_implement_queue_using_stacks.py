import pytest

from grind75.easy.g13_lc0232_implement_queue_using_stacks import MyQueue


def test_mixed_operations():
    queue = MyQueue()
    assert queue.empty()
    queue.push(1)
    queue.push(2)
    assert queue.peek() == 1
    assert queue.peek() == 1
    queue.push(3)
    assert queue.pop() == 1
    queue.push(4)
    assert [queue.pop(), queue.pop(), queue.pop()] == [2, 3, 4]
    assert queue.empty()
    queue.push(9)
    assert not queue.empty()
    assert queue.pop() == 9
