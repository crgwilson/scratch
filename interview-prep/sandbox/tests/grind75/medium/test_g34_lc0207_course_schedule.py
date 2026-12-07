import pytest

from grind75.medium.g34_lc0207_course_schedule import Solution


@pytest.mark.parametrize(
    ("args", "expected"),
    [
        ((2, [[1, 0]]), True),
        ((2, [[1, 0], [0, 1]]), False),
        ((4, [[1, 2], [2, 3], [3, 1]]), False),
        ((4, [[1, 0], [2, 0], [3, 1], [3, 2]]), True),
        ((1, []), True),
    ],
)
def test_cases(args, expected):
    assert Solution().can_finish(*args) == expected


@pytest.mark.performance
def test_large_input(check_speed):
    assert check_speed(Solution().can_finish, 2000, [[i + 1, i] for i in range(1999)])
