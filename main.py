# Sum of divisors sigma(X) for up to 128 integers X < 2^62.
# Trial division by primes < 1000, deterministic Miller-Rabin for < 2^64,
# Pollard rho (Brent cycle search, batched gcd), sigma multiplicative.
import os
from math import gcd, isqrt

# Primes below 1000 by sieve.
_sieve = bytearray(b"\x01") * 1000
for _i in range(2, 32):
    if _sieve[_i]:
        _sieve[_i * _i :: _i] = b"\x00" * len(_sieve[_i * _i :: _i])
SMALL = [i for i in range(2, 1000) if _sieve[i]]

# Bases deciding primality for every n < 2^64.
BASES = (2, 325, 9375, 28178, 450775, 9780504, 1795265022)


def is_prime(n):
    if n < 2:
        return False
    for p in SMALL:
        if p * p > n:
            return True
        if n % p == 0:
            return n == p
    d = n - 1
    s = (d & -d).bit_length() - 1
    d >>= s
    for a in BASES:
        a %= n
        if a == 0:
            continue
        x = pow(a, d, n)
        if x == 1 or x == n - 1:
            continue
        for _ in range(s - 1):
            x = x * x % n
            if x == n - 1:
                break
        else:
            return False
    return True


def rho(n):
    """A nontrivial factor of composite n (Brent, restart constants)."""
    if n % 2 == 0:
        return 2
    c = 1
    while True:
        y, r, q, g = 2, 1, 1, 1
        while g == 1:
            x = y
            for _ in range(r):
                y = (y * y + c) % n
            k = 0
            while k < r and g == 1:
                ys = y
                for _ in range(min(128, r - k)):
                    y = (y * y + c) % n
                    q = q * abs(x - y) % n
                g = gcd(q, n)
                k += 128
            r <<= 1
        if g == n:
            g = 1
            while g == 1:
                ys = (ys * ys + c) % n
                g = gcd(abs(x - ys), n)
        if g != n:
            return g
        c += 1


def factor(n, out):
    """Append prime factors of n (with multiplicity) to out."""
    if n == 1:
        return
    r = isqrt(n)
    if r * r == n:
        factor(r, out)
        factor(r, out)
        return
    if is_prime(n):
        out.append(n)
        return
    d = rho(n)
    factor(d, out)
    factor(n // d, out)


def sigma(x):
    fac = []
    n = x
    for p in SMALL:
        if p * p > n:
            break
        while n % p == 0:
            fac.append(p)
            n //= p
        if n == 1:
            break
    if n > 1:
        factor(n, fac)
    fac.sort()
    total = 1
    i = 0
    while i < len(fac):
        p = fac[i]
        term = 1
        power = 1
        while i < len(fac) and fac[i] == p:
            power *= p
            term += power
            i += 1
        total *= term
    return total


def main():
    names = []
    if os.path.isdir("/input"):
        names = [f for f in os.listdir("/input") if f.endswith(".in")]
    if names:
        name = sorted(names)[0]
        with open("/input/" + name, "rb") as fh:
            data = fh.read().split()
    else:
        data = os.read(0, 1 << 20).split()
    nums = [int(t) for t in data]
    count = nums[0] if nums else 0
    cache = {}
    lines = []
    for x in nums[1 : 1 + count]:
        ans = cache.get(x)
        if ans is None:
            ans = cache[x] = sigma(x)
        lines.append(str(ans))
    text = "\n".join(lines) + "\n"
    if names:
        os.makedirs("/output", exist_ok=True)
        with open("/output/" + name[:-3] + ".out", "w") as fh:
            fh.write(text)
    else:
        os.write(1, text.encode())


main()
