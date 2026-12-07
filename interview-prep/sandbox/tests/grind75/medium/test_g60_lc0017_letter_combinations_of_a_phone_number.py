import pytest

from grind75.medium.g60_lc0017_letter_combinations_of_a_phone_number import Solution


@pytest.mark.parametrize(
    ("args", "expected"),
    [
        (("23",), ["ad", "ae", "af", "bd", "be", "bf", "cd", "ce", "cf"]),
        (("7",), ["p", "q", "r", "s"]),
        (("9",), ["w", "x", "y", "z"]),
    ],
)
def test_cases(args, expected):
    assert sorted(Solution().letter_combinations(*args)) == expected
