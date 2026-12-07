from itertools import product
import pytest

from grind75.hard.g71_lc0127_word_ladder import Solution


@pytest.mark.parametrize(
    ("args", "expected"),
    [
        (("hit", "cog", ["hot", "dot", "dog", "lot", "log", "cog"]), 5),
        (("hit", "cog", ["hot", "dot", "dog", "lot", "log"]), 0),
        (("aaa", "bbb", ["bbb", "ccc", "aaa"]), 0),
        (("a", "c", ["a", "b", "c"]), 2),
    ],
)
def test_cases(args, expected):
    assert Solution().ladder_length(*args) == expected


@pytest.mark.performance
def test_large_input(check_speed):
    words = ["".join(letters) for letters in product("abcdefgh", repeat=4)]
    assert check_speed(Solution().ladder_length, "aaaa", "hhhh", words) == 5
