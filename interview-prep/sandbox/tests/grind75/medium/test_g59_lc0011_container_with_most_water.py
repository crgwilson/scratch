import pytest

from grind75.medium.g59_lc0011_container_with_most_water import Solution


@pytest.mark.parametrize(
    ("args", "expected"),
    [
        (([1, 8, 6, 2, 5, 4, 8, 3, 7],), 49),
        (([1, 1],), 1),
        (([0, 2],), 0),
        (([4, 3, 2, 1, 4],), 16),
    ],
)
def test_cases(args, expected):
    assert Solution().max_area(*args) == expected


@pytest.mark.performance
def test_large_input(check_speed):
    assert check_speed(Solution().max_area, [7] * 100000) == 699993
