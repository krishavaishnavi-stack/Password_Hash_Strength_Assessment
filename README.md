Password Hash Strength Assessment



Project Overview:

Password Hash Strength Assessment is a beginner-friendly cybersecurity project developed using Python. It explores password strength, password hashing algorithms, salting, and dictionary-based password auditing.



Objectives:

\- Understand password hashing and password security.

\- Compare SHA-256, bcrypt, and Argon2id.

\- Demonstrate the importance of salting.

\- Perform a controlled dictionary attack using John the Ripper.

\- Evaluate password strength using Python.



Technologies Used:

\- Python 3.14

\- SHA-256

\- bcrypt

\- Argon2id

\- John the Ripper

\- Windows 11



Project Features:

1\. Password hash generation.

2\. Dictionary-based password auditing.

3\. Password strength analysis.

4\. Salt demonstration.

5\. Hashing algorithm comparison.

6\. Repeated hashing performance benchmark.



Project Structure:

Password\_Hash\_Strength\_Assessment/

├── generate\_hashes.py

├── compare\_hashing.py

├── benchmark\_hashing.py

├── password\_analysis.py

├── salt\_demo.py

├── hashes/

├── wordlists/

├── reports/

├── project\_results.txt

└── README.md



Key Findings:

\- Five out of six sample hashes were identified using the test dictionary.

\- SHA-256, bcrypt, and Argon2id were compared.

\- Salting produced different hashes for the same password.

\- Repeated benchmark tests measured individual and average execution times.



Security Recommendations:

\- Use long and unique passwords.

\- Avoid common or predictable passwords.

\- Prefer Argon2id or bcrypt for password storage.

\- Use a unique random salt for every password.



Disclaimer:

This project uses synthetic passwords and hashes for educational purposes only. All password auditing is performed in a controlled environment.



Author



Krisha Sharma

