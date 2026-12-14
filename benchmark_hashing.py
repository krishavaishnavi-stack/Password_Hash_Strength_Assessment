import hashlib
import bcrypt
import time
from statistics import mean
from argon2 import PasswordHasher

password = b"Cyber@2026"
rounds = 5

argon = PasswordHasher()

def measure(function):
    times = []

    for _ in range(rounds):
        start = time.perf_counter()
        function()
        end = time.perf_counter()

        times.append((end - start) * 1000)

    return times

sha_times = measure(
    lambda: hashlib.sha256(password).hexdigest()
)

bcrypt_times = measure(
    lambda: bcrypt.hashpw(password, bcrypt.gensalt())
)

argon_times = measure(
    lambda: argon.hash(password)
)

print("REPEATED PASSWORD HASHING BENCHMARK")
print("-----------------------------------")

for name, times in [
    ("SHA-256", sha_times),
    ("bcrypt", bcrypt_times),
    ("Argon2id", argon_times)
]:
    print(f"\n{name}")
    print("Individual times (ms):",
          [round(t, 3) for t in times])
    print("Average time (ms):",
          round(mean(times), 3))