import pytest

from grind75.medium.g62_lc0438_find_all_anagrams_in_a_string import Solution


@pytest.mark.parametrize(
    ("args", "expected"),
    [
        (("cbaebabacd", "abc"), [0, 6]),
        (("abab", "ab"), [0, 1, 2]),
        (("a", "aa"), []),
        (("abaa", "aa"), [2]),
    ],
)
def test_cases(args, expected):
    assert sorted(Solution().find_anagrams(*args)) == expected


@pytest.mark.performance
def test_large_input(check_speed):
    assert sorted(check_speed(Solution().find_anagrams, "a" * 30000, "a" * 15000)) == list(range(15001))
