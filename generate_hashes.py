import hashlib

passwords = [
    "hello123",
    "password",
    "welcome123",
    "student2026",
    "Cyber@2026",
    "SecurePassword!2026"
]

with open("hashes/sample_hashes.txt", "w") as file:
    for password in passwords:
        hashed = hashlib.sha256(
            password.encode()
        ).hexdigest()

        file.write(f"{password}:{hashed}\n")

print("Password hashes generated successfully!")
print("Saved in hashes/sample_hashes.txt")