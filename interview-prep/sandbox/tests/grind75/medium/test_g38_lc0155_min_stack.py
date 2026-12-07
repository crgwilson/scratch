import pytest

from grind75.medium.g38_lc0155_min_stack import MinStack


def test_repeated_minima():
    stack = MinStack()
    for num in [2147483647, -2147483648, -2147483648, 0]:
        stack.push(num)
    assert stack.top() == 0
    assert stack.get_min() == -2147483648
    stack.pop()
    stack.pop()
    assert stack.top() == stack.get_min() == -2147483648
    stack.pop()
    assert stack.top() == stack.get_min() == 2147483647


@pytest.mark.performance
def test_large_input(check_speed):
    stack = MinStack()

    def exercise():
        for value in range(15000, 0, -1):
            stack.push(value)
        return sum(stack.get_min() for _ in range(15000))

    assert check_speed(exercise) == 15000
