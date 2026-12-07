import pytest

from grind75.medium.g61_lc0079_word_search import Solution


@pytest.mark.parametrize(
    ("args", "expected"),
    [
        (([list("ABCE"), list("SFCS"), list("ADEE")], "ABCCED"), True),
        (([list("ABCE"), list("SFCS"), list("ADEE")], "ABCB"), False),
        (([list("ABCE"), list("SFES"), list("ADEE")], "ABCESEEEFS"), True),
        (([["a"]], "a"), True),
        (([["a"]], "aa"), False),
        (([list("AX"), list("XB")], "AB"), False),
    ],
)
def test_cases(args, expected):
    assert Solution().exist(*args) == expected
