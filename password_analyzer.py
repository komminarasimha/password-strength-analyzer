import re
import hashlib
from getpass import getpass

def analyze_password(password):
    score = 0
    feedback = []

    if len(password) >= 8:
        score += 1
    else:
        feedback.append("Password should be at least 8 characters long.")

    if re.search(r"[A-Z]", password):
        score += 1
    else:
        feedback.append("Add at least one uppercase letter.")

    if re.search(r"[a-z]", password):
        score += 1
    else:
        feedback.append("Add at least one lowercase letter.")

    if re.search(r"[0-9]", password):
        score += 1
    else:
        feedback.append("Add at least one number.")

    if re.search(r"[@$!%*?&#]", password):
        score += 1
    else:
        feedback.append("Add at least one special character.")

    return score, feedback

def hash_password(password):
    return hashlib.sha256(password.encode()).hexdigest()

password = getpass("Enter password to analyze: ")
score, feedback = analyze_password(password)
hashed = hash_password(password)

print("\nPassword Strength Score:", score, "/5")

if score <= 2:
    print("Strength: WEAK")
elif score == 3:
    print("Strength: MEDIUM")
else:
    print("Strength: STRONG")

print("\nHashed Password (SHA-256):")
print(hashed)

if feedback:
    print("\nSuggestions:")
    for f in feedback:
        print("-", f)
