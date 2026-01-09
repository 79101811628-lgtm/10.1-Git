from main import divide, calculate_logarithm


def test_divide():
    assert divide(2, 1) == 2

    assert divide(2, 0) == 0


def test_calc_log():
    assert calculate_logarithm(8, 2) == 3.0
