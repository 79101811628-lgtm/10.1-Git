def filter_by_state(transactions: list, state: str = 'EXECUTED') -> list:
    """принимает список словарей и опционально значение для ключа
state (по умолчанию 'EXECUTED')"""
    return [data for data in transactions if data.get('state') == state]


def sort_by_date(list_dict: list, date: bool = True) -> list:
    """принимает список словарей и необязательный параметр,
     задающий порядок сортировки (по умолчанию — убывание)"""
    sorted_list_dict = sorted(list_dict, key=lambda x: x["date"], reverse=date)

    return sorted_list_dict
