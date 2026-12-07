import pytest

from grind75.hard.g73_lc1235_maximum_profit_in_job_scheduling import Solution


@pytest.mark.parametrize(
    ("args", "expected"),
    [
        (([1, 2, 3, 3], [3, 4, 5, 6], [50, 10, 40, 70]), 120),
        (([1, 2, 3, 4, 6], [3, 5, 10, 6, 9], [20, 20, 100, 70, 60]), 150),
        (([1, 1, 1], [2, 3, 4], [5, 6, 4]), 6),
        (([3, 1], [4, 3], [3, 4]), 7),
    ],
)
def test_cases(args, expected):
    assert Solution().job_scheduling(*args) == expected


@pytest.mark.performance
def test_large_input(check_speed):
    starts = list(range(50000, 0, -1))
    assert check_speed(Solution().job_scheduling, starts, [i + 2 for i in starts], [7] * 50000) == 175000
