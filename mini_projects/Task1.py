marks = [78, 35, 50, 20, 90, 40]

pass_count = 0
fail_count = 0

for mark in marks:
    if mark >= 40:
        print(mark, "-> PASS")
        pass_count += 1
    else:
        print(mark, "-> FAIL")
        fail_count += 1

print("\nSummary:")
print("Passed:", pass_count)
print("Failed:", fail_count)
print("Total Tests:", len(marks))
