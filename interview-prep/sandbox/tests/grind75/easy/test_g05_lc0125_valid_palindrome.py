import pytest

from grind75.easy.g05_lc0125_valid_palindrome import Solution


@pytest.mark.parametrize(
    ("args", "expected"),
    [
        (("A man, a plan, a canal: Panama",), True),
        (("race a car",), False),
        ((" ",), True),
        (("0P",), False),
        (("a.1.1.A",), True),
    ],
)
def test_cases(args, expected):
    assert Solution().is_palindrome(*args) == expected


@pytest.mark.performance
def test_large_input(check_speed):
    assert check_speed(Solution().is_palindrome, "A!" * 100000)
