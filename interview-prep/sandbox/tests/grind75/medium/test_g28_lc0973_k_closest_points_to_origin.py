import pytest

from grind75.medium.g28_lc0973_k_closest_points_to_origin import Solution


@pytest.mark.parametrize(
    ("args", "expected"),
    [
        (([[1, 3], [-2, 2]], 1), [[-2, 2]]),
        (([[3, 3], [5, -1], [-2, 4]], 2), [[-2, 4], [3, 3]]),
        (([[0, 0], [0, 0], [5, 0]], 2), [[0, 0], [0, 0]]),
        (([[3, -3], [-1, -1]], 2), [[-1, -1], [3, -3]]),
    ],
)
def test_cases(args, expected):
    assert sorted(Solution().k_closest(*args)) == expected
