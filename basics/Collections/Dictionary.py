users = [
    {"username": "admin", "status": "active"},
    {"username": "guest", "status": "inactive"},
    {"username": "manager", "status": "active"}
]

for user in users:
    if user["status"] == "active":
        print(f"User {user['username']} Login Allowed")
    else:
        print(f"User {user['username']} Login Blocked")