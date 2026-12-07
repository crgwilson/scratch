import pytest

from grind75.medium.g29_lc0003_longest_substring_without_repeating_characters import Solution


@pytest.mark.parametrize(
    ("args", "expected"),
    [
        (("abcabcbb",), 3),
        (("bbbbb",), 1),
        (("",), 0),
        (("abba",), 2),
        (("pwwkew",), 3),
        (("a b!",), 4),
    ],
)
def test_cases(args, expected):
    assert Solution().length_of_longest_substring(*args) == expected


@pytest.mark.performance
def test_large_input(check_speed):
    word = "".join(map(chr, range(32, 127)))
    assert check_speed(Solution().length_of_longest_substring, word * 500) == len(word)
