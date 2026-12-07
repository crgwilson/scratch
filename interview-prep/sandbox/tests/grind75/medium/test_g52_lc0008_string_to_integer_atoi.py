import pytest

from grind75.medium.g52_lc0008_string_to_integer_atoi import Solution


@pytest.mark.parametrize(
    ("args", "expected"),
    [
        (("42",), 42),
        (("   -042",), -42),
        (("1337c0d3",), 1337),
        (("0-1",), 0),
        (("words and 987",), 0),
        (("-91283472332",), -2147483648),
        (("+2147483648",), 2147483647),
        (("+-12",), 0),
        (("",), 0),
        (("   +0 123",), 0),
    ],
)
def test_cases(args, expected):
    assert Solution().my_atoi(*args) == expected
