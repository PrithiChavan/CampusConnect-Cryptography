# CampusConnect Cryptographic Protocol Implementation & Network Security Threat Analysis

## Student Details

- Name: ___________________
- Roll Number: ___________________

---

# Task 1 – RSA Implementation

The RSA script implements public-key cryptography.

It performs the following steps:

- Accepts two distinct prime numbers p and q.
- Computes n = p × q.
- Computes Euler's Totient Function φ(n) = (p − 1)(q − 1).
- Selects a valid public exponent e.
- Calculates the private exponent d where

d × e ≡ 1 (mod φ(n))

- Encrypts a numeric message

c = m^e mod n

- Decrypts it using

m = c^d mod n

- Prints all intermediate values including n, φ(n), e, d, ciphertext and recovered plaintext.

---

# Task 2 – Diffie-Hellman Key Exchange

The Diffie-Hellman script performs secure key exchange.

It:

- Accepts a prime number p.
- Accepts a primitive root α.
- Accepts Alice's and Bob's private keys.
- Computes public keys A and B.
- Computes the shared secret independently.
- Verifies that both shared keys are identical.

---

# Task 3 – Security Principle Mapping

## RSA

### Confidentiality
RSA encrypts sensitive login information so only the intended recipient can decrypt it.

### Authentication
RSA digital signatures can verify the identity of the sender.

### Non-Repudiation
Digital signatures prevent the sender from denying that they sent the message.

---

## Diffie-Hellman

### Confidentiality
Diffie-Hellman securely establishes a shared secret over an insecure network.

### Authentication
Diffie-Hellman alone does not provide authentication and should be combined with certificates or digital signatures.

### Non-Repudiation
Diffie-Hellman does not provide non-repudiation because it does not use digital signatures.

---

## Why Diffie-Hellman is a Key Exchange Protocol

Diffie-Hellman is classified as a key exchange protocol because it allows two parties to securely generate a shared secret over an insecure communication channel. It does not encrypt or decrypt data directly; instead, the generated shared key is later used with encryption algorithms such as AES.

## Why RSA Can Perform Encryption

RSA generates a public/private key pair. The public key encrypts data while the private key decrypts it. RSA can also create digital signatures, making it suitable for authentication and non-repudiation.

---

# Task 4 – Threat Model Write-up

## (a) Firewall

A hardware firewall should be deployed between the Internet and the CampusConnect web server.

Traffic Rule:
Allow only HTTPS traffic on TCP port 443 from the Internet and block all unnecessary inbound ports.

---

## (b) Intrusion Detection System

CampusConnect should deploy both Host-based IDS (HIDS) and Network-based IDS (NIDS).

HIDS monitors file integrity, system logs and unauthorized changes on the server.

NIDS monitors network traffic and detects attacks such as port scanning, denial-of-service and suspicious packets before they reach the server.

---

## (c) HTTP vs HTTPS

CampusConnect should use HTTPS instead of HTTP.

HTTPS encrypts communication using TLS and protects users from credential sniffing, man-in-the-middle attacks and session hijacking.

---

## (d) Authentication Design

CampusConnect should implement Multi-Factor Authentication.

Factor 1:
Username and Password.

Factor 2:
One-Time Password (OTP) sent to the user's registered mobile number or email.

Permissions:

Student:
- View profile
- Register courses
- View attendance
- View results

Instructor:
- Upload marks
- Manage attendance
- Manage course materials

Administrator:
- Full system management
- User management
- Database administration
- Server configuration

This follows the Principle of Least Privilege by giving each role only the permissions required for its work.

---

## (e) Plausible Attack

Attack:
Credential Sniffing

Classification:
Passive Attack

Description:
If CampusConnect uses HTTP, an attacker connected to the same network can capture usernames and passwords using packet-sniffing tools. The attacker silently observes network traffic without modifying any data.

Justification:
This is classified as a passive attack because the attacker only listens to communication without altering the transmitted information.

---

# Conclusion

The project demonstrates RSA encryption, Diffie-Hellman key exchange, security-principle mapping and a complete threat-model analysis for CampusConnect. Both cryptographic implementations satisfy the required test cases and demonstrate secure communication concepts.