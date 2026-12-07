import pytest

from grind75.easy.g15_lc0383_ransom_note import Solution


@pytest.mark.parametrize(
    ("args", "expected"),
    [
        (("a", "b"), False),
        (("aa", "ab"), False),
        (("aa", "aab"), True),
        (("abc", "cba"), True),
    ],
)
def test_cases(args, expected):
    assert Solution().can_construct(*args) == expected
