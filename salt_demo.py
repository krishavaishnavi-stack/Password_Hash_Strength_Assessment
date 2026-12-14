import hashlib
import secrets

password = "Cyber@2026"


salt1 = secrets.token_hex(16)
salt2 = secrets.token_hex(16)


hash1 = hashlib.sha256((salt1 + password).encode()).hexdigest()
hash2 = hashlib.sha256((salt2 + password).encode()).hexdigest()

print("PASSWORD SALTING DEMONSTRATION")
print("--------------------------------")
print("Password:", password)

print("\nFirst salt:", salt1)
print("First hash:", hash1)

print("\nSecond salt:", salt2)
print("Second hash:", hash2)

print("\nAre the hashes identical?", hash1 == hash2)