def filter_by_state(transactions: list, state: str = 'EXECUTED') -> list:
    return [data for data in transactions if data.get('state') == state]


def sort_by_date(list_dict: list, date: bool = True) -> list:
    sorted_list_dict = sorted(list_dict, key=lambda x: x["date"], reverse=date)


    return sorted_list_dict
