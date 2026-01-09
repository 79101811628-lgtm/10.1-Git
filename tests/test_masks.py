import pytest

from src.masks import get_mask_card_number, get_mask_account


def test_get_mask_card_number(data):
    assert get_mask_card_number(data) == "1234 56** **** 3456"


def test_get_mask_account(data_2):
    assert get_mask_account(data_2) == "**4305"


def test_get_mask_card_number_error(data_3):
    assert get_mask_card_number(data_3) == "некорректный номер карты"


def test_get_mask_account_error(data_3):
    assert get_mask_account(data_3) == "некоректный номер счёта"


def test_get_mask_number_card_raises():
    with pytest.raises(TypeError):
        get_mask_card_number(123)


def test_get_mask_account_raises():
    with pytest.raises(TypeError):
        get_mask_account(123)
