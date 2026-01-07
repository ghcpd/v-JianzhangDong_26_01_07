from __future__ import annotations

from typing import ClassVar, Dict, Optional


class User:
    """In-memory user store used for examples and tests."""

    _users: ClassVar[Dict[int, Dict[str, object]]] = {
        1: {"name": "Alice", "birth_year": 1990}
    }

    @classmethod
    def get(cls, user_id: int) -> Optional[Dict[str, object]]:
        """Return a shallow copy of the stored user dict or None if missing."""
        user = cls._users.get(user_id)
        return dict(user) if user is not None else None
