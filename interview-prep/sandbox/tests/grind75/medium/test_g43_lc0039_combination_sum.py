import pytest

from grind75.medium.g43_lc0039_combination_sum import Solution


@pytest.mark.parametrize(
    ("args", "expected"),
    [
        (([2, 3, 6, 7], 7), [[2, 2, 3], [7]]),
        (([2, 3, 5], 8), [[2, 2, 2, 2], [2, 3, 3], [3, 5]]),
        (([4], 2), []),
        (([2], 4), [[2, 2]]),
    ],
)
def test_cases(args, expected):
    assert sorted(sorted(group) for group in Solution().combination_sum(*args)) == expected
