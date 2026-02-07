import pytest

from src.widget import mask_account_card, get_date


@pytest.mark.parametrize("data, result", [
    ("Maestro 1596837868705199", "Maestro 1596 83** **** 5199"),
    ("Счет 64686473678894779589", "Счет **9589"),
    ("Visa Classic 6831982476737658", "Visa Classic 6831 98** **** 7658")
])
def test_mask_account_card(data, result):
    assert mask_account_card(data) == result


def test_get_date(data_6):
    assert get_date(data_6) == "11.03.2024"
