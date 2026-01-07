"""User model with an in-memory store for examples and tests."""

from typing import ClassVar, Dict, Optional


class User:
    _users: ClassVar[Dict[int, Dict[str, int]]] = {
        1: {"name": "Alice", "birth_year": 1990}
    }

    @classmethod
    def get(cls, user_id: int) -> Optional[Dict[str, int]]:
        """Retrieve a user by id from the in-memory store.

        Returns None if the user does not exist.
        """
        return cls._users.get(user_id)
