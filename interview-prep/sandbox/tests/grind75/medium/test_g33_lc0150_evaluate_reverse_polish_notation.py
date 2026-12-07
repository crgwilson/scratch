import pytest

from grind75.medium.g33_lc0150_evaluate_reverse_polish_notation import Solution


@pytest.mark.parametrize(
    ("args", "expected"),
    [
        ((["2", "1", "+", "3", "*"],), 9),
        ((["4", "13", "5", "/", "+"],), 6),
        ((["-7", "3", "/"],), -2),
        ((["5", "9", "-"],), -4),
        ((["-17"],), -17),
    ],
)
def test_cases(args, expected):
    assert Solution().eval_rpn(*args) == expected
