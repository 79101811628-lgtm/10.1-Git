import pytest


@pytest.fixture
def data():
    return "1234567890123456"


@pytest.fixture
def data_2():
    return "73654108430135874305"


@pytest.fixture
def data_3():
    return "123"


@pytest.fixture
def data_4():
    return [{'id': 41428829, 'state': 'EXECUTED',
             'date': '2019-07-03T18:35:29.512364'},
            {'id': 939719570, 'state': 'EXECUTED',
             'date': '2018-06-30T02:08:58.425572'},
            {'id': 594226727, 'state': 'CANCELED',
             'date': '2018-09-12T21:27:25.241689'},
            {'id': 615064591, 'state': 'CANCELED',
             'date': '2018-10-14T08:21:33.419441'}]


@pytest.fixture
def data_5():
    return [{'id': 41428829, 'state': 'EXECUTED',
             'date': '2019-07-03T18:35:29.512364'},
            {'id': 615064591, 'state': 'CANCELED',
             'date': '2018-10-14T08:21:33.419441'},
            {'id': 594226727, 'state': 'CANCELED',
             'date': '2018-09-12T21:27:25.241689'},
            {'id': 939719570, 'state': 'EXECUTED',
             'date': '2018-06-30T02:08:58.425572'}]


@pytest.fixture
def data_6():
    return "2024-03-11T02:26:18.671407"
