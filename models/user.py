class User:
    _users = {1: {"name": "Alice", "birth_year": 1990}}

    @classmethod
    def get(cls, user_id):
        return cls._users.get(user_id)
