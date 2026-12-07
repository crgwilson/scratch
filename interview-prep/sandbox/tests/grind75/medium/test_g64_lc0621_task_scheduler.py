import pytest

from grind75.medium.g64_lc0621_task_scheduler import Solution


@pytest.mark.parametrize(
    ("args", "expected"),
    [
        ((list("AAABBB"), 2), 8),
        ((list("AAABBB"), 0), 6),
        ((list("AAABBB"), 3), 10),
        ((list("AAABCDEF"), 2), 8),
        ((list("AAAA"), 100), 304),
    ],
)
def test_cases(args, expected):
    assert Solution().least_interval(*args) == expected
