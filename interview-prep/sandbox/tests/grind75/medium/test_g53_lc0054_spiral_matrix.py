import pytest

from grind75.medium.g53_lc0054_spiral_matrix import Solution


@pytest.mark.parametrize(
    ("args", "expected"),
    [
        (([[1, 2, 3], [4, 5, 6], [7, 8, 9]],), [1, 2, 3, 6, 9, 8, 7, 4, 5]),
        (([[1, 2, 3]],), [1, 2, 3]),
        (([[1], [2], [3]],), [1, 2, 3]),
        (([[1, 2], [3, 4], [5, 6]],), [1, 2, 4, 6, 5, 3]),
    ],
)
def test_cases(args, expected):
    assert Solution().spiral_order(*args) == expected
