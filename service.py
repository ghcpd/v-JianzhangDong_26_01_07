from models.user import User


def get_user_info(user_id):
    return User.get(user_id)
