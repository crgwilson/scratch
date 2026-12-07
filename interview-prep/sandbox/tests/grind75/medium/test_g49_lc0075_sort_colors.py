import pytest

from grind75.medium.g49_lc0075_sort_colors import Solution


@pytest.mark.parametrize(("values", "expected"), [
    ([2, 0, 2, 1, 1, 0], [0, 0, 1, 1, 2, 2]),
    ([2, 0, 1], [0, 1, 2]),
    ([1], [1]),
    ([1, 1, 1], [1, 1, 1]),
    ([2, 2, 0, 0], [0, 0, 2, 2]),
])
def test_sort_in_place(values, expected):
    Solution().sort_colors(values)
    assert values == expected
