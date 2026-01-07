from typing import ClassVar, Dict, Optional


class User:
    """Simple in-memory user store."""

    _users: ClassVar[Dict[int, Dict[str, int]]] = {
        1: {
            "name": "Alice",
            "birth_year": 1990,
        }
    }

    @classmethod
    def get(cls, user_id: int) -> Optional[Dict[str, int]]:
        """Return user dict by id or None if not found."""
        return cls._users.get(user_id)
