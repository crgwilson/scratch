import pytest

from grind75.easy.g07_lc0242_valid_anagram import Solution


@pytest.mark.parametrize(
    ("args", "expected"),
    [
        (("anagram", "nagaram"), True),
        (("rat", "car"), False),
        (("aacc", "ccac"), False),
        (("a", "aa"), False),
    ],
)
def test_cases(args, expected):
    assert Solution().is_anagram(*args) == expected


@pytest.mark.performance
def test_large_input(check_speed):
    assert check_speed(Solution().is_anagram, "ab" * 25000, "ba" * 25000)
