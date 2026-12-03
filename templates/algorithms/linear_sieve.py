"""Linear Sieve (Smallest Prime Factor / SPF Sieve).

Finds all primes in [2, n] and computes the lowest prime factor lp[i]
for every integer in [2, n] in strictly O(n) time.
"""


def linear_sieve(n: int) -> tuple[list[int], list[int]]:
    """Computes lowest prime factors and all primes up to n.

    Args:
        n: Upper bound (inclusive). Practical up to ~10^7 in C++ / ~10^6 in Python.

    Returns:
        A tuple (lp, primes) where:
            - lp[i] is the smallest prime factor of i (0 for i < 2).
            - primes is the sorted list of all prime numbers <= n.

    Time Complexity: O(n)
    Space Complexity: O(n)
    """
    lp: list[int] = [0] * (n + 1)
    primes: list[int] = []

    for i in range(2, n + 1):
        if lp[i] == 0:
            lp[i] = i
            primes.append(i)

        for p in primes:
            if i * p > n:
                break
            lp[i * p] = p
            if p == lp[i]:
                break

    return lp, primes


def factorize(x: int, lp: list[int]) -> list[int]:
    """Returns the prime factorization of x in non-decreasing order using lp[].

    Args:
        x: Positive integer to factorize (1 <= x < len(lp)).
        lp: Lowest prime factor array produced by linear_sieve().

    Returns:
        List of prime factors of x (empty list for x == 1).

    Time Complexity: O(log x)
    Space Complexity: O(log x)
    """
    factors: list[int] = []
    while x > 1:
        p = lp[x]
        factors.append(p)
        x //= p
    return factors
