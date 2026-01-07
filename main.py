"""Small example application entry point."""

from service import get_user_info
from utils import calculate_age


def main() -> None:
    """Entry point for the application."""
    user_id = 1
    info = get_user_info(user_id)
    age = calculate_age(info["birth_year"])
    print(f"User {info['name']} is {age} years old.")


if __name__ == "__main__":
    main()
