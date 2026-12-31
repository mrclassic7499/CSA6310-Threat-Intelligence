# Security Policy Checker

policy = input("Enter the security policy document:\n").lower()

requirements = {
    "Scope": ["scope"],
    "Roles and Responsibilities": ["roles", "responsibilities"],
    "Enforcement": ["enforcement"],
    "Review Cycle": ["review", "cycle"],
    "Approval Authority": ["approval", "authority"]
}

missing = []

for element, keywords in requirements.items():
    if not all(word in policy for word in keywords):
        missing.append(element)

print("\nSecurity Policy Assessment")

if len(missing) == 0:
    print("All required governance elements are present.")
else:
    print("Missing Governance Elements:")
    for element in missing:
        print("-", element)
