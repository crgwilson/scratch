import pytest

from grind75.medium.g40_lc0200_number_of_islands import Solution


@pytest.mark.parametrize(
    ("args", "expected"),
    [
        (([list("110"), list("010"), list("101")],), 3),
        (([list("000")],), 0),
        (([list("1")],), 1),
        (([list("10"), list("01")],), 2),
    ],
)
def test_cases(args, expected):
    assert Solution().num_islands(*args) == expected


@pytest.mark.performance
def test_large_input(check_speed):
    assert check_speed(Solution().num_islands, [["1"] * 300 for _ in range(300)]) == 1
