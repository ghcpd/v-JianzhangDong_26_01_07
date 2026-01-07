"""Small demo application entrypoint."""
from typing import Optional

from service import get_user_info
from utils import calculate_age


def main(user_id: int = 1) -> None:
    """Print basic information about a user.

    Args:
        user_id: numeric id of the user to look up (default: 1).
    """
    info: Optional[dict] = get_user_info(user_id)
    if not info:
        print(f"User with id={user_id} not found.")
        return

    age = calculate_age(info["birth_year"])
    print(f"User {info['name']} is {age} years old.")


if __name__ == "__main__":
    main()
