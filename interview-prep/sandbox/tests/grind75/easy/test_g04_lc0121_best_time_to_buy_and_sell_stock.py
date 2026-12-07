import pytest

from grind75.easy.g04_lc0121_best_time_to_buy_and_sell_stock import Solution


@pytest.mark.parametrize(
    ("args", "expected"),
    [
        (([7, 1, 5, 3, 6, 4],), 5),
        (([7, 6, 4, 3, 1],), 0),
        (([5],), 0),
        (([2, 4, 1],), 2),
    ],
)
def test_cases(args, expected):
    assert Solution().max_profit(*args) == expected


@pytest.mark.performance
def test_large_input(check_speed):
    assert check_speed(Solution().max_profit, [5] * 99998 + [0, 10000]) == 10000
