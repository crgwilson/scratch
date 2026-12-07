import pytest

from grind75.medium.g56_lc0005_longest_palindromic_substring import Solution


@pytest.mark.parametrize(("text", "length"), [
    ("babad", 3),
    ("cbbd", 2),
    ("a", 1),
    ("ac", 1),
    ("aaaa", 4),
    ("xabccbay", 6),
])
def test_palindrome(text, length):
    palindrome = Solution().longest_palindrome(text)
    assert len(palindrome) == length
    assert palindrome in text
    assert palindrome == palindrome[::-1]


@pytest.mark.performance
def test_large_input(check_speed):
    text = "a" * 500 + "b" * 500
    result = check_speed(Solution().longest_palindrome, text)
    assert result in ("a" * 500, "b" * 500)
