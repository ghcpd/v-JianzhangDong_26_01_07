import datetime
from typing import Any


def calculate_age(birth_year: int) -> int:
    """Return the age in years for a given birth year.

    Args:
        birth_year: Four-digit birth year (e.g. 1990).

    Returns:
        Age in years as an integer. If birth_year is in the future, returns 0.
    """
    current_year = datetime.datetime.now().year
    age = current_year - int(birth_year)
    return age if age >= 0 else 0
