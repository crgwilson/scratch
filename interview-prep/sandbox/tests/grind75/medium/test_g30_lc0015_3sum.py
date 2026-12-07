import pytest

from grind75.medium.g30_lc0015_3sum import Solution


@pytest.mark.parametrize(
    ("args", "expected"),
    [
        (([-1, 0, 1, 2, -1, -4],), [[-1, -1, 2], [-1, 0, 1]]),
        (([0, 0, 0, 0],), [[0, 0, 0]]),
        (([0, 1, 1],), []),
        (([-2, 0, 0, 2, 2],), [[-2, 0, 2]]),
    ],
)
def test_cases(args, expected):
    assert sorted(sorted(triplet) for triplet in Solution().three_sum(*args)) == expected


@pytest.mark.performance
def test_large_input(check_speed):
    assert [sorted(triplet) for triplet in check_speed(Solution().three_sum, [-5000, 0, 5000] + list(range(10000, 12997)))] == [[-5000, 0, 5000]]


def test_duplicate_heavy_inputs():
    from itertools import combinations
    from random import Random

    random = Random(15)
    for _ in range(60):
        nums = [random.randint(-5, 5) for _ in range(random.randint(3, 12))]
        expected = sorted({tuple(sorted(triple)) for triple in combinations(nums, 3) if sum(triple) == 0})
        actual = sorted(tuple(sorted(triple)) for triple in Solution().three_sum(nums.copy()))
        assert actual == expected, nums
