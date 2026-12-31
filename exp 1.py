# Threat Intelligence Application Identification

scenario = input("Enter the business scenario: ").lower()

if "bank" in scenario or "financial" in scenario:
    print("Application: Banking Fraud Prevention")

elif "hospital" in scenario or "healthcare" in scenario:
    print("Application: Healthcare Data Protection")

elif "shopping" in scenario or "e-commerce" in scenario:
    print("Application: E-commerce Fraud Prevention")

elif "education" in scenario or "college" in scenario:
    print("Application: Educational Data Protection")

elif "government" in scenario:
    print("Application: Government Cybersecurity")

else:
    print("Application: General Cybersecurity")
