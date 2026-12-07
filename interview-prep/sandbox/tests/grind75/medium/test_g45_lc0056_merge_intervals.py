import pytest

from grind75.medium.g45_lc0056_merge_intervals import Solution


@pytest.mark.parametrize(
    ("args", "expected"),
    [
        (([[1, 3], [2, 6], [8, 10], [15, 18]],), [[1, 6], [8, 10], [15, 18]]),
        (([[4, 5], [1, 4]],), [[1, 5]]),
        (([[1, 4], [2, 3]],), [[1, 4]]),
        (([[0, 0], [0, 0]],), [[0, 0]]),
    ],
)
def test_cases(args, expected):
    assert sorted(Solution().merge(*args)) == expected


@pytest.mark.performance
def test_large_input(check_speed):
    intervals = [[i, i + 1] for i in range(9999, -1, -1)]
    assert check_speed(Solution().merge, intervals) == [[0, 10000]]
