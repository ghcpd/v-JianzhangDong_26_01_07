import datetime

from utils import calculate_age
from service import get_user_info


def test_calculate_age():
    current_year = datetime.datetime.now().year
    assert calculate_age(1990) == current_year - 1990


def test_get_user_info():
    info = get_user_info(1)
    assert isinstance(info, dict)
    assert info.get("name") == "Alice"
