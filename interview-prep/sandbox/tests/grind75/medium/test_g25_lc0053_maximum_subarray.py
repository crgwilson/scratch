import pytest

from grind75.medium.g25_lc0053_maximum_subarray import Solution


@pytest.mark.parametrize(
    ("args", "expected"),
    [
        (([-2, 1, -3, 4, -1, 2, 1, -5, 4],), 6),
        (([-5, -3, -7],), -3),
        (([0],), 0),
        (([5, 4, -1, 7, 8],), 23),
    ],
)
def test_cases(args, expected):
    assert Solution().max_subarray(*args) == expected


@pytest.mark.performance
def test_large_input(check_speed):
    assert check_speed(Solution().max_subarray, [2, -1] * 50000) == 50001


def test_small_signed_arrays():
    from itertools import product

    for nums in product(range(-2, 3), repeat=4):
        expected = max(
            sum(nums[start:end])
            for start in range(len(nums))
            for end in range(start + 1, len(nums) + 1)
        )
        assert Solution().max_subarray(list(nums)) == expected, nums
