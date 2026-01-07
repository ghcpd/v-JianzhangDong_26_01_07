"""Service layer for user retrieval."""

from typing import Any, Dict, Optional

from models.user import User


def get_user_info(user_id: int) -> Optional[Dict[str, Any]]:
    """Return user information for a given user id.

    Args:
        user_id: The user identifier.

    Returns:
        A dictionary with user information or None if not found.
    """
    return User.get(user_id)
