import pytest

from grind75.medium.g51_lc0416_partition_equal_subset_sum import Solution


@pytest.mark.parametrize(
    ("args", "expected"),
    [
        (([1, 5, 11, 5],), True),
        (([1, 2, 3, 5],), False),
        (([2, 2, 3, 5],), False),
        (([2],), False),
        (([1, 1],), True),
    ],
)
def test_cases(args, expected):
    assert Solution().can_partition(*args) == expected


@pytest.mark.performance
def test_large_input(check_speed):
    assert not check_speed(Solution().can_partition, [2] * 199 + [4])
