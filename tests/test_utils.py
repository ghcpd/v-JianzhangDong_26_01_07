import datetime

from utils import calculate_age


def test_calculate_age_current_year():
    year = datetime.datetime.now().year
    assert calculate_age(year) == 0


def test_calculate_age_past_year():
    year = 1990
    expected = datetime.datetime.now().year - 1990
    assert calculate_age(year) == expected
