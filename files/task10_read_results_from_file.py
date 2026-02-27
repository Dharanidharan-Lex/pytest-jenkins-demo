fail_count=0
pass_count=0
with open("results.txt", "r") as file:
    for line in file:
        line = line.strip()

        if line.endswith("PASS"):
            print(line)
            pass_count += 1
        else:
            print(line)
            fail_count += 1

print("\nSummary:")
print("Passed:", pass_count)    
print("Failed:", fail_count)