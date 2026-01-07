from typing import Optional, Dict, Any

from models.user import User


def get_user_info(user_id: int) -> Optional[Dict[str, Any]]:
    """Retrieve user information for the given user id.

    Returns None when the user is not found.
    """
    return User.get(user_id)
