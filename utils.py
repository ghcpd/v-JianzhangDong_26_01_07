"""Utility functions."""

from datetime import datetime


def calculate_age(birth_year: int) -> int:
    """Return the age for a given birth year."""
    current_year = datetime.now().year
    return current_year - birth_year
