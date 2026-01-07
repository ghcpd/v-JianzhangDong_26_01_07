"""Service helpers."""

from typing import Optional, Dict

from models.user import User


def get_user_info(user_id: int) -> Optional[Dict]:
    """Fetch user info by id."""
    return User.get(user_id)
