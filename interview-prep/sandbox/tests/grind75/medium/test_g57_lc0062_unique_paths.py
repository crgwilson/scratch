import pytest

from grind75.medium.g57_lc0062_unique_paths import Solution


@pytest.mark.parametrize(
    ("args", "expected"),
    [
        ((3, 7), 28),
        ((3, 2), 3),
        ((1, 100), 1),
        ((1, 1), 1),
    ],
)
def test_cases(args, expected):
    assert Solution().unique_paths(*args) == expected


@pytest.mark.performance
def test_large_input(check_speed):
    assert check_speed(Solution().unique_paths, 17, 17) == 601080390
