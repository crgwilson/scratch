import pytest

from grind75.easy.g20_lc0067_add_binary import Solution


@pytest.mark.parametrize(
    ("args", "expected"),
    [
        (("11", "1"), "100"),
        (("1010", "1011"), "10101"),
        (("0", "0"), "0"),
        (("1", "10000"), "10001"),
    ],
)
def test_cases(args, expected):
    assert Solution().add_binary(*args) == expected


@pytest.mark.performance
def test_large_input(check_speed):
    assert check_speed(Solution().add_binary, "1" * 10000, "1") == "1" + "0" * 10000
