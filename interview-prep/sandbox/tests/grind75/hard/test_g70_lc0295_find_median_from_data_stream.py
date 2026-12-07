import pytest

from grind75.hard.g70_lc0295_find_median_from_data_stream import MedianFinder


@pytest.mark.parametrize(("numbers", "medians"), [
    ([1, 2, 3], [1, 1.5, 2]),
    ([-3, -2, -7, 0, 0], [-3, -2.5, -3, -2.5, -2]),
    ([1, 1, 1, 0], [1, 1, 1, 1]),
    ([100000, -100000], [100000, 0]),
])
def test_medians(numbers, medians):
    stream = MedianFinder()
    for number, expected in zip(numbers, medians):
        stream.add_num(number)
        assert stream.find_median() == pytest.approx(expected)


@pytest.mark.performance
def test_large_input(check_speed):
    stream = MedianFinder()

    def exercise():
        medians = []
        for index in range(25000):
            stream.add_num(-index)
            medians.append(stream.find_median())
        return medians

    assert check_speed(exercise) == [-i / 2 for i in range(25000)]
