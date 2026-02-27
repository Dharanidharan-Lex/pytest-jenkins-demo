import json

# 1) Define "system under test" logic (simulation)
def login(username, password):
    # pretend this is the real application rule
    return username == "admin" and password == "1234"


# 2) Read JSON test data
with open("testdata.json", "r") as file:
    data = json.load(file)

test_cases = data["test_cases"]

passed = 0
failed = 0

# 3) Execute test cases
for tc in test_cases:
    tc_id = tc["id"]
    username = tc["username"]
    password = tc["password"]
    expected = tc["expected"]  # "PASS" or "FAIL"

    actual_result = "PASS" if login(username, password) else "FAIL"

    if actual_result == expected:
        print(tc_id, "-> PASS")
        passed += 1
    else:
        print(tc_id, "-> FAIL (Expected:", expected + ", Got:", actual_result + ")")
        failed += 1

# 4) Summary
print("\nSummary:")
print("Total:", passed + failed)
print("Passed:", passed)
print("Failed:", failed)
