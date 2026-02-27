try:
    marks = int(input("Enter the marks: "))
    if marks >= 40:
        print(f'{marks} -> PASS')
    else:
        print(f'{marks} -> FAIL')
except ValueError:
    print("Invalid input. Please enter a number.")
finally:
    print("Program finished")