bugs = [101, 102, 101, 103, 104, 102, 105, 106, 105]
total_reported= len(bugs)
print("Total reported bugs:", total_reported)
unique_bugs= set(bugs)
print("Unique bug IDs:", unique_bugs)
print("Total unique bugs:", len(unique_bugs))
duplicates_removed = total_reported - len(unique_bugs)
print("Duplicates removed:", duplicates_removed)