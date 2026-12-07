import pytest

from grind75.hard.g69_lc0042_trapping_rain_water import Solution


@pytest.mark.parametrize(
    ("args", "expected"),
    [
        (([0, 1, 0, 2, 1, 0, 1, 3, 2, 1, 2, 1],), 6),
        (([4, 2, 0, 3, 2, 5],), 9),
        (([1, 2, 3, 4],), 0),
        (([2],), 0),
        (([3, 0, 3],), 3),
    ],
)
def test_cases(args, expected):
    assert Solution().trap(*args) == expected


@pytest.mark.performance
def test_large_input(check_speed):
    assert check_speed(Solution().trap, [100000] + [0] * 19998 + [100000]) == 1999800000


def test_small_elevation_profiles():
    from itertools import product

    for heights in product(range(4), repeat=4):
        expected = sum(
            min(max(heights[: i + 1]), max(heights[i:])) - height
            for i, height in enumerate(heights)
        )
        assert Solution().trap(list(heights)) == expected, heights
