"""Utility helpers."""

from datetime import datetime


def calculate_age(birth_year: int) -> int:
    """Calculate age given a birth year.

    Args:
        birth_year: Year of birth as integer.

    Returns:
        Age as integer (current year - birth_year).
    """
    current_year = datetime.now().year
    return current_year - birth_year
