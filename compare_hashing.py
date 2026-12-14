import hashlib
import bcrypt
import time
from argon2 import PasswordHasher

password = "Cyber@2026"

print("PASSWORD HASHING COMPARISON")
print("-" * 45)

# 1. SHA-256
start = time.perf_counter()
sha_hash = hashlib.sha256(password.encode()).hexdigest()
sha_time = time.perf_counter() - start

print("\nSHA-256")
print("Hash:", sha_hash)
print("Time:", round(sha_time * 1000, 3), "ms")

# 2. bcrypt
start = time.perf_counter()
bcrypt_hash = bcrypt.hashpw(
    password.encode(),
    bcrypt.gensalt(rounds=12)
)
bcrypt_time = time.perf_counter() - start

print("\nbcrypt")
print("Hash:", bcrypt_hash.decode())
print("Time:", round(bcrypt_time * 1000, 3), "ms")

# 3. Argon2id
ph = PasswordHasher()

start = time.perf_counter()
argon_hash = ph.hash(password)
argon_time = time.perf_counter() - start

print("\nArgon2id")
print("Hash:", argon_hash)
print("Time:", round(argon_time * 1000, 3), "ms")

print("\nVERIFICATION")
print("SHA-256:", hashlib.sha256(password.encode()).hexdigest() == sha_hash)
print("bcrypt:", bcrypt.checkpw(password.encode(), bcrypt_hash))
print("Argon2id:", ph.verify(argon_hash, password))