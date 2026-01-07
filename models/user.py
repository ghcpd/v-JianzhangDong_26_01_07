"""User model (in-memory)."""

from typing import Optional, Dict, ClassVar


class User:
    _users: ClassVar[Dict[int, Dict]] = {
        1: {"name": "Alice", "birth_year": 1990},
    }

    @classmethod
    def get(cls, user_id: int) -> Optional[Dict]:
        """Return user information or None if not found."""
        return cls._users.get(user_id)
