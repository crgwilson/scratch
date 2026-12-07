import pytest

from grind75.hard.g72_lc0224_basic_calculator import Solution


@pytest.mark.parametrize(
    ("args", "expected"),
    [
        (("1 + 1",), 2),
        ((" 2-1 + 2 ",), 3),
        (("(1+(4+5+2)-3)+(6+8)",), 23),
        (("-(2-(3+4))",), 5),
        (("-2147483648",), -2147483648),
        (("1-(-2)",), 3),
    ],
)
def test_cases(args, expected):
    assert Solution().calculate(*args) == expected


@pytest.mark.performance
def test_large_input(check_speed):
    assert check_speed(Solution().calculate, "(" * 10000 + "18" + ")" * 10000) == 18
