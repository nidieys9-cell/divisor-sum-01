# Divisor sum

`main.py` reads N then N integers X (2 <= X < 2^62) from the sole
`/input/<id>.in` file (stdin locally) and writes sigma(X), the sum of
all positive divisors, one per line to `/output/<id>.out` (stdout
locally). Method: trial division by primes below 1000, deterministic
Miller-Rabin for < 2^64, Pollard-Brent factorisation with restarts,
exact square/cube shortcuts, sigma from the prime factorisation.
Run `python3 test.py` for correctness checks.
