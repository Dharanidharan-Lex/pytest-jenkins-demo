marks = [78, 35, 50, 20]

with open("results.txt", "w") as file:

    for mark in marks:
        if mark >= 40:
            file.write(f"{mark} -> PASS\n")
        else:
            file.write(f"{mark} -> FAIL\n")

print("Results written to results.txt successfully.")
