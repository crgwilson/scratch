import pytest

from grind75.hard.g67_lc0076_minimum_window_substring import Solution


@pytest.mark.parametrize(
    ("args", "expected"),
    [
        (("ADOBECODEBANC", "ABC"), "BANC"),
        (("a", "a"), "a"),
        (("a", "aa"), ""),
        (("xAaBA", "AA"), "AaBA"),
        (("bbaa", "aba"), "baa"),
    ],
)
def test_cases(args, expected):
    assert Solution().min_window(*args) == expected


@pytest.mark.performance
def test_large_input(check_speed):
    assert check_speed(Solution().min_window, "a" * 99999 + "B", "a" * 50000 + "B") == "a" * 50000 + "B"


def test_small_windows():
    from collections import Counter
    from random import Random

    random = Random(76)
    for _ in range(100):
        text = "".join(random.choices("abA", k=8))
        pattern = "".join(random.choices("abA", k=3))
        required = Counter(pattern)
        windows = {
            text[start:end]
            for start in range(len(text))
            for end in range(start + len(pattern), len(text) + 1)
            if required <= Counter(text[start:end])
        }
        shortest_length = min(map(len, windows), default=0)
        shortest = [window for window in windows if len(window) == shortest_length]
        if len(shortest) <= 1:
            assert Solution().min_window(text, pattern) == (shortest[0] if shortest else ""), (text, pattern)
