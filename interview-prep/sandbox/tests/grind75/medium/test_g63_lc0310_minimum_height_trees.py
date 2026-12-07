import pytest

from grind75.medium.g63_lc0310_minimum_height_trees import Solution


@pytest.mark.parametrize(
    ("args", "expected"),
    [
        ((4, [[1, 0], [1, 2], [1, 3]]), [1]),
        ((6, [[3, 0], [3, 1], [3, 2], [3, 4], [5, 4]]), [3, 4]),
        ((1, []), [0]),
        ((2, [[0, 1]]), [0, 1]),
    ],
)
def test_cases(args, expected):
    assert sorted(Solution().find_min_height_trees(*args)) == expected


@pytest.mark.performance
def test_large_input(check_speed):
    edges = [[i, i + 1] for i in range(19999)]
    assert sorted(check_speed(Solution().find_min_height_trees, 20000, edges)) == [9999, 10000]
