"""Command-line entrypoint for the sample application."""
from typing import Optional, Dict
from service import get_user_info
from utils import calculate_age


def main() -> None:
    """Fetch and print user info for a sample user id."""
    user_id = 1
    info: Optional[Dict[str, int]] = get_user_info(user_id)
    if info is None:
        print(f"User with id {user_id} not found.")
        return
    age = calculate_age(info["birth_year"])
    print(f"User {info['name']} is {age} years old.")


if __name__ == "__main__":
    main()
