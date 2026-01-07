import datetime


def calculate_age(birth_year: int) -> int:
    """Return age given birth year."""
    current_year = datetime.datetime.now().year
    return current_year - birth_year
