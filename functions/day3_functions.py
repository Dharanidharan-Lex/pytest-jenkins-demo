# Script: day3_functions.py
# Purpose: Practice reusable automation-style functions
# Run: python day3_functions.py
def check_login_status(user):
    if user["status"] == "active":
        return "Login Allowed"
    else:
        return "Login Blocked"
users = [
    {"username": "admin", "status": "active"},
    {"username": "guest", "status": "inactive"},
    {"username": "manager", "status": "active"}
]

for user in users:
    result = check_login_status(user)
    username=user['username']
    #print(f"{user['username']} -> {result}")
    print(username,"->",result)