users = [
    {"username": "admin", "role": "admin", "status": "active"},
    {"username": "meena", "role": "manager", "status": "active"},
    {"username": "john", "role": "intern", "status": "active"},
    {"username": "guest", "role": "intern", "status": "inactive"}
]
for user in users:
    if user["status"] == "inactive":
        print(f"User {user['username']} ACCESS BLOCKED")
    elif user["role"] == "admin":
        print(f"User {user['username']} FULL ACCESS")
    else:
        print(f"User {user['username']} MEDIUM ACCESS")