import json 
try:
    with open("testdata.json", "r") as file:
        data=json.load(file)
        marks=data["marks"]
        for mark in marks:
            if mark >= 40:
                print(f"{mark} -> PASS")
            else:
                print(f"{mark} -> FAIL")
except FileNotFoundError:
    print("Error: File not found. Please check the file name.") 