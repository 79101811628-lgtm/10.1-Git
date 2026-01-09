def get_mask_card_number(card_number: str) -> str:
    """Функиця принимает на вход номер карты и возращает её маску"""
    if len(card_number) < 16:
        return f"некорректный номер карты"
    return f"{card_number[:4]} {card_number[4:6]}** **** {card_number[-4:]}"


#print(get_mask_card_number("7000792289606361"))


def get_mask_account(mask_number: str) -> str:
    """Функиця принимает на вход номер счёта и возращает маску"""
    if len(mask_number) < 20:
        return f"некоректный номер счёта"
    return f"**{mask_number[-4:]}"


#print(get_mask_account(73654108430135874305))
