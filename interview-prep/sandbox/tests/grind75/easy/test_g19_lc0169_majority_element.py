import pytest

from grind75.easy.g19_lc0169_majority_element import Solution


@pytest.mark.parametrize(
    ("args", "expected"),
    [
        (([3, 2, 3],), 3),
        (([2, 2, 1, 1, 1, 2, 2],), 2),
        (([-9],), -9),
        (([-1, 1, 1],), 1),
    ],
)
def test_cases(args, expected):
    assert Solution().majority_element(*args) == expected


@pytest.mark.performance
def test_large_input(check_speed):
    assert check_speed(Solution().majority_element, [7, -7] * 24999 + [-7]) == -7
