from utils import calculate_age


def test_calculate_age_positive():
    age = calculate_age(2000)
    assert isinstance(age, int)
    assert age >= 0


def test_calculate_age_future_year():
    # future birth year should return 0 (guard)
    assert calculate_age(3000) == 0
