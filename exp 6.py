# Phishing URL Detection

from urllib.parse import urlparse
import ipaddress

url = input("Enter a URL: ")

parsed = urlparse(url if "://" in url else "http://" + url)

domain = parsed.hostname or ""

suspicious_words = [
    "login", "verify", "bank", "password",
    "secure", "account", "update"
]

reasons = []

if any(word in url.lower() for word in suspicious_words):
    reasons.append("Suspicious keywords found")

try:
    ipaddress.ip_address(domain)
    reasons.append("IP address used instead of domain")
except ValueError:
    pass

if len(domain.split(".")) > 3:
    reasons.append("Excessive subdomains detected")

if parsed.scheme != "https":
    reasons.append("HTTPS is not used")

print("\nPhishing URL Detection Result")

if reasons:
    print("Warning: Suspicious URL detected!")
    for reason in reasons:
        print("-", reason)
else:
    print("No common phishing indicators detected.")
