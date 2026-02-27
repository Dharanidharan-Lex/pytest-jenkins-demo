import pytest
from src.login import login

def test_login_raises_error():
    with pytest.raises(ValueError):
        login(None, "1234")