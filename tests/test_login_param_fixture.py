import pytest
from src.login import login

@pytest.mark.parametrize("username,password,expected", [
    ("admin", "1234", True),
    ("admin", "wrong", False),
    ("guest", "1234", False),
])
def test_login_param_all(username, password, expected):
    assert login(username, password) == expected