import pytest

from grind75.easy.g02_lc0020_valid_parentheses import Solution


@pytest.mark.parametrize(
    ("args", "expected"),
    [
        (("()[]{}",), True),
        (("{[]}",), True),
        (("([)]",), False),
        (("]",), False),
        (("((",), False),
    ],
)
def test_cases(args, expected):
    assert Solution().is_valid(*args) == expected


@pytest.mark.performance
def test_large_input(check_speed):
    assert check_speed(Solution().is_valid, "(" * 5000 + ")" * 5000)
