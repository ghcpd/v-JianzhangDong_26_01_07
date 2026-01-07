from service import get_user_info


def test_get_user_info_exists():
    info = get_user_info(1)
    assert info is not None
    assert info["name"] == "Alice"


def test_get_user_info_missing():
    assert get_user_info(9999) is None
