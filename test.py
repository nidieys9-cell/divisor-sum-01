"""Correctness checks: naive oracle, fuzz, edges, kit examples."""
import os
import random
import subprocess
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from main import sigma


def naive(n):
    return sum(d for d in range(1, n + 1) if n % d == 0)


def main():
    count = 0
    for n in range(1, 3001):  # exhaustive small range vs naive
        assert sigma(n) == naive(n), n
        count += 1
    rng = random.Random(20261215)
    for _ in range(400):  # random mid-size vs trial-division oracle
        n = rng.randrange(2, 10**12)
        m, fac, d = n, {}, 2
        while d * d <= m:
            while m % d == 0:
                fac[d] = fac.get(d, 0) + 1
                m //= d
            d += 1 if d == 2 else 2
        if m > 1:
            fac[m] = fac.get(m, 0) + 1
        want = 1
        for p, e in fac.items():
            want *= (p ** (e + 1) - 1) // (p - 1)
        assert sigma(n) == want, n
        count += 1
    edges = {  # known values, incl. pseudoprimes and the top of range
        1: 1, 2: 3, 3: 4, 4: 7, 12: 28, 561: 864, 2047: 2160,
        3215031751: 3240747008, 999999937: 999999938,
        1000000016000000063: 1000000018000000080,
        4611686018427387903: 6148914702689763328,
        4611686018427387847: 4611686018427387848,
        2305843009213693952: 4611686018427387903,
        4052555153018976267: 6078832729528464400,
        (2**31 - 1) ** 2: 4611686016279904257,
        999999937**2: 999999875000003907,
        1009**4: 1037517185381,
    }
    for n, want in edges.items():
        assert sigma(n) == want, n
        count += 1
    # Constructed large cases: sigma from known factorisation.
    for _ in range(60):
        fac = {}
        n = 1
        for p in (1000003, 999999937, 2147483647, 1009, 65537):
            if rng.random() < 0.6:
                e = rng.randint(1, 3)
                if n * p**e < 2**62:
                    fac[p] = e
                    n *= p**e
        if n < 2:
            continue
        want = 1
        for p, e in fac.items():
            want *= (p ** (e + 1) - 1) // (p - 1)
        assert sigma(n) == want, n
        count += 1
    kit = os.path.join(os.path.dirname(os.path.abspath(__file__)),
                       "..", "divisor-sum-01-kit")
    if os.path.isdir(kit):
        for root, _, files in os.walk(kit):
            for f in files:
                if f.endswith(".in"):
                    ref = os.path.join(root, "..", "reference",
                                       f[:-3] + ".out")
                    got = subprocess.run(
                        [sys.executable, "-P", "-s",
                         os.path.join(os.path.dirname(
                             os.path.abspath(__file__)), "main.py")],
                        stdin=open(os.path.join(root, f), "rb"),
                        capture_output=True, check=True).stdout
                    assert got == open(ref, "rb").read(), f
                    count += 1
    print(f"all {count} checks passed")


if __name__ == "__main__":
    main()
