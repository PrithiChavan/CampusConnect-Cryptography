def is_prime(n):
    if n < 2:
        return False
    for i in range(2, int(n**0.5) + 1):
        if n % i == 0:
            return False
    return True


def prime_factors(n):
    factors = set()
    d = 2
    while d * d <= n:
        while n % d == 0:
            factors.add(d)
            n //= d
        d += 1
    if n > 1:
        factors.add(n)
    return factors


def is_primitive_root(g, p):
    if not is_prime(p):
        return False

    phi = p - 1
    factors = prime_factors(phi)

    for factor in factors:
        if pow(g, phi // factor, p) == 1:
            return False
    return True


def diffie_hellman(p, alpha, a, b):
    if not is_prime(p):
        print("Error: p must be prime.")
        return

    if not is_primitive_root(alpha, p):
        print("Error: alpha is not a primitive root modulo p.")
        return

    if not (1 < a < p - 1 and 1 < b < p - 1):
        print("Error: Private keys must satisfy 1 < key < p-1.")
        return

    # Public keys
    A = pow(alpha, a, p)
    B = pow(alpha, b, p)

    # Shared secrets
    KA = pow(B, a, p)
    KB = pow(A, b, p)

    print("Prime (p):", p)
    print("Primitive Root (α):", alpha)
    print("Alice Private Key (a):", a)
    print("Bob Private Key (b):", b)
    print("Alice Public Key (A):", A)
    print("Bob Public Key (B):", B)
    print("Shared Secret (Alice):", KA)
    print("Shared Secret (Bob):", KB)

    if KA == KB:
        print("Success: Shared secrets match.")
    else:
        print("Error: Shared secrets do not match.")


print("------ Test Case 1 ------")
diffie_hellman(29, 2, 5, 12)

print("\n------ Test Case 2 ------")
diffie_hellman(23, 5, 6, 15)