import math

def gcd(a, b):
    while b:
        a, b = b, a % b
    return a

def mod_inverse(e, phi):
    for d in range(phi):
        if (d * e) % phi == 1:
            return d
    return None

def is_prime(n):
    if n <= 1:
        return False
    for i in range(2, int(n ** 0.5) + 1):
        if n % i == 0:
            return False
    return True

def rsa(p, q, e, m):

    if not is_prime(p) or not is_prime(q):
        print("Error: p and q must be prime.")
        return

    if p == q:
        print("Error: p and q must be distinct.")
        return

    n = p * q
    phi = (p - 1) * (q - 1)

    if gcd(e, phi) != 1:
        print("Error: e must be coprime with phi(n).")
        return

    if not (0 <= m < n):
        print("Error: message must satisfy 0 <= m < n.")
        return

    d = mod_inverse(e, phi)

    c = pow(m, e, n)

    recovered = pow(c, d, n)

    print("p =", p)
    print("q =", q)
    print("n =", n)
    print("phi(n) =", phi)
    print("e =", e)
    print("d =", d)
    print("Ciphertext =", c)
    print("Recovered Message =", recovered)


print("------ Test Case 1 ------")
rsa(3,11,3,4)

print("\n------ Test Case 2 ------")
rsa(17,11,7,9)