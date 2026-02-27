import os
import pytest

@pytest.fixture
def creds():
    u = os.getenv("APP_USERNAME")
    p = os.getenv("APP_PASSWORD")
    if not u or not p:
        pytest.skip("Missing APP_USERNAME/APP_PASSWORD")
    return {"username": u, "password": p}