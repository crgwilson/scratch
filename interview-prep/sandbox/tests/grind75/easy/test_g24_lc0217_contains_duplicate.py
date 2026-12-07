import pytest

from grind75.easy.g24_lc0217_contains_duplicate import Solution


@pytest.mark.parametrize(
    ("args", "expected"),
    [
        (([1, 2, 3, 1],), True),
        (([1, 2, 3, 4],), False),
        (([-1],), False),
        (([-1, -2, -1],), True),
    ],
)
def test_cases(args, expected):
    assert Solution().contains_duplicate(*args) == expected


@pytest.mark.performance
def test_large_input(check_speed):
    assert check_speed(Solution().contains_duplicate, list(range(99999)) + [0])
