import pytest

from grind75.medium.g27_lc0542_01_matrix import Solution


@pytest.mark.parametrize(
    ("args", "expected"),
    [
        (([[0, 0, 0], [0, 1, 0], [1, 1, 1]],), [[0, 0, 0], [0, 1, 0], [1, 2, 1]]),
        (([[1, 1, 0, 1]],), [[2, 1, 0, 1]]),
        (([[0], [1], [1]],), [[0], [1], [2]]),
        (([[0]],), [[0]]),
    ],
)
def test_cases(args, expected):
    assert Solution().update_matrix(*args) == expected


@pytest.mark.performance
def test_large_input(check_speed):
    matrix = [[1] * 100 for _ in range(100)]
    matrix[0][0] = 0
    assert check_speed(Solution().update_matrix, matrix) == [
        [row + col for col in range(100)] for row in range(100)
    ]
