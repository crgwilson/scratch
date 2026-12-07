import pytest

from grind75.hard.g75_lc0084_largest_rectangle_in_histogram import Solution


@pytest.mark.parametrize(
    ("args", "expected"),
    [
        (([2, 1, 5, 6, 2, 3],), 10),
        (([2, 4],), 4),
        (([0],), 0),
        (([2, 2, 2],), 6),
        (([2, 0, 2],), 2),
    ],
)
def test_cases(args, expected):
    assert Solution().largest_rectangle_area(*args) == expected


@pytest.mark.performance
def test_large_input(check_speed):
    assert check_speed(Solution().largest_rectangle_area, [10000] * 100000) == 1000000000


def test_small_histograms():
    from itertools import product

    for bars in product(range(3), repeat=5):
        expected = max(
            (end - start) * min(bars[start:end])
            for start in range(len(bars))
            for end in range(start + 1, len(bars) + 1)
        )
        assert Solution().largest_rectangle_area(list(bars)) == expected, bars
