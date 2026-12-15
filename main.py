#!/usr/bin/env python3
"""Divisor sums for up to 128 integers below 2^62.

sigma(X) follows from X's prime factorisation, so each X is
factored: trial division by the primes below 1000, a
deterministic Miller-Rabin test for numbers below 2^64, and
Pollard's rho with Brent's cycle search for the composites
that remain. The rho constant steps up whenever a cycle closes
without a factor, so no single unlucky polynomial can stall a
run. Standard library only, deterministic, no network.
"""

import os
from math import gcd
from pathlib import Path


def small_primes(limit=1000):
    """Primes below limit, by a plain sieve."""
    sieve = bytearray(b"\x01") * limit
    sieve[:2] = b"\x00\x00"
    for p in range(2, int(limit ** 0.5) + 1):
        if sieve[p]:
            sieve[p * p::p] = b"\x00" * len(sieve[p * p::p])
    return [p for p in range(limit) if sieve[p]]


PRIMES = small_primes()
# Seven bases that decide primality for every number below 2^64.
BASES = (2, 325, 9375, 28178, 450775, 9780504, 1795265022)


def is_prime(n):
    """Deterministic Miller-Rabin for n below 2^64."""
    if n < 2:
        return False
    for p in PRIMES:
        if p * p > n:
            return True
        if n % p == 0:
            return n == p
    d, s = n - 1, 0
    while d % 2 == 0:
        d //= 2
        s += 1
    for a in BASES:
        if a % n == 0:
            continue
        x = pow(a, d, n)
        if x in (1, n - 1):
            continue
        for _ in range(s - 1):
            x = x * x % n
            if x == n - 1:
                break
        else:
            return False
    return True


def rho(n):
    """One nontrivial factor of composite n, by Pollard-Brent."""
    if n % 2 == 0:
        return 2
    if n % 3 == 0:
        return 3
    for c in range(1, 1000):
        y, r, q, g = 2 + c, 1, 1, 1
        while g == 1 and r <= 1 << 21:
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
        if 1 < g < n:
            return g
    raise ArithmeticError(f"could not factor {n}")


def factor(n, out):
    """Append the prime factors of n to out, with multiplicity."""
    if n == 1:
        return
    if is_prime(n):
        out.append(n)
        return
    d = rho(n)
    factor(d, out)
    factor(n // d, out)


def sigma(x):
    """Sum of all positive divisors of x, 1 and x included."""
    factors = []
    rest = x
    for p in PRIMES:
        if p * p > rest:
            break
        while rest % p == 0:
            factors.append(p)
            rest //= p
        if rest == 1:
            break
    if rest > 1:
        factor(rest, factors)
    total, run = 1, 1
    factors.sort()
    for i, p in enumerate(factors):
        run = run * p + 1 if i and p == factors[i - 1] else p + 1
        if i + 1 == len(factors) or factors[i + 1] != p:
            total *= run
    return total


def main():
    in_dir = Path(os.environ.get("MAKEFUN_INPUT_DIR", "/input"))
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    # The grader mounts one .in file; sorting keeps the choice
    # deterministic even if a stray file sits beside it.
    source = sorted(in_dir.glob("*.in"))[0]
    numbers = [int(t) for t in source.read_text().split()]
    count, values = numbers[0], numbers[1:1 + numbers[0]]
    assert len(values) == count
    cache = {}
    lines = []
    for value in values:
        if value not in cache:
            cache[value] = sigma(value)
        lines.append(str(cache[value]))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / (source.stem + ".out")).write_text("\n".join(lines) + "\n")


if __name__ == "__main__":
    main()
