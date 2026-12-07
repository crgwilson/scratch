import pytest

from grind75.easy.g16_lc0070_climbing_stairs import Solution


@pytest.mark.parametrize(
    ("args", "expected"),
    [
        ((1,), 1),
        ((2,), 2),
        ((5,), 8),
    ],
)
def test_cases(args, expected):
    assert Solution().climb_stairs(*args) == expected


@pytest.mark.performance
def test_large_input(check_speed):
    assert check_speed(Solution().climb_stairs, 45) == 1836311903
