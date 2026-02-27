raw_usernames = ["  Admin  ", "meena", "  JOHN", " guest ", "a"]
for name in raw_usernames:
    cleaned_name = name.strip().lower()
    if len(cleaned_name) >= 4:
        print(f"{cleaned_name} -> VALID")
    else:
        print(f"{cleaned_name} -> INVALID ")
    