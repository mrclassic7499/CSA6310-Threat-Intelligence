# Threat Intelligence Report Classification

report = input("Enter threat intelligence report description: ").lower()

audience = input("Enter intended audience: ").lower()

if any(word in report for word in
       ["trend", "business risk", "geopolitical", "long-term"]):
    category = "Strategic"

elif any(word in report for word in
         ["tactic", "technique", "procedure", "mitre", "ttp"]):
    category = "Tactical"

elif any(word in report for word in
         ["ip address", "malware", "incident", "alert", "attack"]):
    category = "Operational"

else:
    category = "General Threat Intelligence"

print("\nThreat Intelligence Classification:", category)
print("Intended Audience:", audience)
