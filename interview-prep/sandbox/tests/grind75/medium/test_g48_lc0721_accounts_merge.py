import pytest

from grind75.medium.g48_lc0721_accounts_merge import Solution


@pytest.mark.parametrize(
    ("args", "expected"),
    [
        (([["A", "a@mail.com", "b@mail.com"], ["A", "c@mail.com"], ["A", "c@mail.com", "b@mail.com"], ["A", "d@mail.com"]],),
         [["A", "a@mail.com", "b@mail.com", "c@mail.com"], ["A", "d@mail.com"]]),
        (([["A", "z@mail.com", "z@mail.com"], ["B", "a@mail.com"]],), [["A", "z@mail.com"], ["B", "a@mail.com"]]),
        (([["A", "z@mail.com", "a@mail.com"]],), [["A", "a@mail.com", "z@mail.com"]]),
    ],
)
def test_cases(args, expected):
    assert sorted(Solution().accounts_merge(*args)) == expected
