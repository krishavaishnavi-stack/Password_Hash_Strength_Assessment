import re

passwords = [
    "123456",
    "password",
    "hello123",
    "student2026",
    "Cyber@2026",
    "Str0ng!Secure#2026"
]

def check_strength(password):
    score = 0

    if len(password) >= 8:
        score += 1
    if re.search(r"[A-Z]", password):
        score += 1
    if re.search(r"[a-z]", password):
        score += 1
    if re.search(r"[0-9]", password):
        score += 1
    if re.search(r"[^A-Za-z0-9]", password):
        score += 1

    if score <= 2:
        return "Weak"
    elif score <= 4:
        return "Moderate"
    else:
        return "Strong"

print("PASSWORD STRENGTH ANALYSIS")
print("--------------------------")

for password in passwords:
    print(password, ":", check_strength(password))