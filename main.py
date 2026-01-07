"""Entry point for the application."""

from __future__ import annotations

import logging
from typing import Dict

from service import get_user_info
from utils import calculate_age


def main() -> None:
    """Fetch a user and log their age."""
    logging.basicConfig(level=logging.INFO)
    user_id = 1
    info: Dict = get_user_info(user_id)
    if not info:
        logging.error("User not found: %s", user_id)
        return
    age = calculate_age(info["birth_year"])
    logging.info("User %s is %d years old.", info["name"], age)


if __name__ == "__main__":
    main()
