username=input("Enter your username: ").strip()
email=input("Enter your emailaddress: ").strip()
username_valid = False
email_valid = False

if len(username) >= 4 :
    print("Username:", "VALID")
    username_valid = True
else:    
    print("Username:", "INVALID") 


if "@" in email and "." in email:
    print("Email:","VALID")
    email_valid = True
else:
    print("Email:","INVALID")

if username_valid and email_valid:
    print("Overall: VALID")
else:
    print("Overall: INVALID")   

    