emails = [
    "a@gmail.com", "b@gmail.com", "c@yahoo.com",
    "a@gmail.com", "d@outlook.com", "e@yahoo.com"
]
email=set(emails)
print("Unique emails:", email)
domain_counts = {}
for email in emails:
    domain = email.split("@")[1]
    if domain in domain_counts:
        domain_counts[domain] += 1
    else:
        domain_counts[domain] = 1

print("\nDomain counts:")
for domain, count in domain_counts.items():
    print(f"{domain} -> {count}")