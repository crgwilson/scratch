import pytest

from grind75.medium.g54_lc0078_subsets import Solution


@pytest.mark.parametrize(
    ("args", "expected"),
    [
        (([0],), [[], [0]]),
        (([1, 2, 3],), [[], [1], [1, 2], [1, 2, 3], [1, 3], [2], [2, 3], [3]]),
        (([-2, 1],), [[], [-2], [-2, 1], [1]]),
    ],
)
def test_cases(args, expected):
    assert sorted(sorted(group) for group in Solution().subsets(*args)) == expected
