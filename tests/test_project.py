import subprocess

from utils import calculate_age
from models.user import User


def test_calculate_age():
    assert isinstance(calculate_age(1990), int)


def test_user_get():
    assert User.get(1)["name"] == "Alice"
    assert User.get(999) is None


def test_flake8_compliance():
    """Run flake8 over the project; the test fails if style issues remain."""
    result = subprocess.run(["flake8", "."], capture_output=True, text=True)
    if result.returncode != 0:
        message = "flake8 reported issues:\n" + result.stdout + result.stderr
        raise AssertionError(message)
