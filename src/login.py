def login(username, password):
    if username is None or password is None:
        raise ValueError("Username or password cannot be None")

    return username == "admin" and password == "1234"