import pytest

from grind75.medium.g37_lc0238_product_of_array_except_self import Solution


@pytest.mark.parametrize(
    ("args", "expected"),
    [
        (([1, 2, 3, 4],), [24, 12, 8, 6]),
        (([-1, 1, 0, -3, 3],), [0, 0, 9, 0, 0]),
        (([0, 0, 7],), [0, 0, 0]),
        (([-3, 5],), [5, -3]),
    ],
)
def test_cases(args, expected):
    assert Solution().product_except_self(*args) == expected


@pytest.mark.performance
def test_large_input(check_speed):
    assert check_speed(Solution().product_except_self, [1] * 99999 + [2]) == [2] * 99999 + [1]


def test_small_arrays():
    from itertools import product
    from math import prod

    for nums in product(range(-2, 3), repeat=4):
        expected = [prod(nums[:i] + nums[i + 1 :]) for i in range(len(nums))]
        assert Solution().product_except_self(list(nums)) == expected, nums
