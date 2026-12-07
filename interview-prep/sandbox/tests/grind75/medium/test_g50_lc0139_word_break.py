import pytest

from grind75.medium.g50_lc0139_word_break import Solution


@pytest.mark.parametrize(
    ("args", "expected"),
    [
        (("leetcode", ["leet", "code"]), True),
        (("applepenapple", ["apple", "pen"]), True),
        (("catsandog", ["cats", "dog", "sand", "and", "cat"]), False),
        (("cars", ["car", "ca", "rs"]), True),
    ],
)
def test_cases(args, expected):
    assert Solution().word_break(*args) == expected


@pytest.mark.performance
def test_large_input(check_speed):
    assert not check_speed(Solution().word_break, "a" * 299 + "b", ["a" * i for i in range(1, 21)])
