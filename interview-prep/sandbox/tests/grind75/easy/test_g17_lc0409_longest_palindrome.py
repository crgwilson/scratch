import pytest

from grind75.easy.g17_lc0409_longest_palindrome import Solution


@pytest.mark.parametrize(
    ("args", "expected"),
    [
        (("abccccdd",), 7),
        (("Aa",), 1),
        (("a",), 1),
        (("bbAA",), 4),
        (("bbcccddd",), 7),
    ],
)
def test_cases(args, expected):
    assert Solution().longest_palindrome(*args) == expected
