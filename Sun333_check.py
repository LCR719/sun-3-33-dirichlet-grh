"""Independent finite check for Sun, arXiv:1211.1588v29, Conjecture 3.33.
Run with Python 3.8+ without dependencies. The analytic proof starts at 100000.
We test the stronger range 2 <= n < 100000 and print ALL missing signs.
No floating-point operations, probable primes or unproved number theory inputs.
"""
from math import isqrt
from bisect import bisect_right

LIMIT = 100_000
NAMES = ("n positive", "n negative (n nonsquare)", "2n positive", "-n negative")

def sieve(upper):
    flags = bytearray([1]) * (upper + 1)
    flags[0] = flags[1] = 0
    for p in range(2, isqrt(upper) + 1):
        if flags[p]:
            for k in range(p*p, upper+1, p):
                flags[k] = 0
    return [p for p in range(upper+1) if flags[p]]

def check():
    primes = sieve(2 * LIMIT)
    missing = [[] for _ in NAMES]
    checked = [0] * len(NAMES)
    for n in range(2, LIMIT):
        need = [n, n, 2*n, -n]
        if isqrt(n)**2 == n:
            need[1] = None
        prime_start = bisect_right(primes, n)
        for i, a in enumerate(need):
            if a is None:
                continue
            checked[i] += 1
            for j in range(prime_start, len(primes)):
                p = primes[j]
                if p >= 2*n:
                    missing[i].append(n)
                    break
                target = 1 if i in (0, 2) else p-1
                if pow(a, (p-1)//2, p) == target:
                    break
            else:
                missing[i].append(n)
    for name, total, failures in zip(NAMES, checked, missing):
        print(name, "tested", total, "missing", failures)
    return missing

if __name__ == "__main__":
    results = check()
    if any(n > 8 and n != 14 for n in results[0]) or results[1] or any(
            n > 5 for n in results[2]) or any(n > 6 for n in results[3]):
        raise SystemExit("FAIL: counterexample in the conjectured range")
    print("PASS: all four statements for every applicable n below", LIMIT)
