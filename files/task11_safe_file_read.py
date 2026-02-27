try:
    with open("results.txt", "r") as file:
        for line in file:
            print(line.strip())

except FileNotFoundError:
    print("Error: File not found. Please check the file name.")

finally:
    print("Program finished.")
