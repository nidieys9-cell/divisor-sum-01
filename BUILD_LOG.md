# Build log

Ranking note from the kit rules: places go by hidden tests passed
(20 x 5 points), ties by smaller compressed repo size; speed only
matters through the 0.75 s per-test wall cap. Hidden tests hold at
most about 5 products of two primes above 2^28, so the goal is a
small program comfortably under the cap, not raw speed at any size.

## Round 1
Trial division by primes < 1000, deterministic Miller-Rabin (7 bases,
exact < 2^64), Pollard-Brent (batch gcd every 128 steps, restart with
next constant), exact square shortcut, sigma from factorisation.
Kit examples byte-identical. Local Python 3.12 timings:
128 semiprimes (two ~2^31 primes) 6.91 s in-process (far beyond any
hidden test by design), 128 primes near 2^62 0.044 s, mixed128
1.60 s, whole process on kit p2-full 0.173 s.

## Round 2
Removed duplicate trial division inside is_prime (caller already
stripped small factors), dropped abs() in the Brent batch product,
added exact cube shortcut, e=1 sigma special case, duplicate-X cache.
Trial limits 47/100/251/1000 measured on a representative 128-batch:
1000 kept (0.449 s vs 0.595 s at 47). After: primes128 0.038 s,
representative128 0.43 s, p2-full process min 0.168 s.

## Round 3 (micro-tuning, mostly rejected)
Brent batch 32/64/128/256/512: 128 best (32 semiprimes 1.69 s vs
1.97/1.71/1.98/1.83 s). Deferred batch reduction and 4x unrolling:
no gain. Starting constant c=3 beat c=1 on three synthetic semiprime
sets (1.60/1.14/1.20 s vs 1.81/1.33/1.29 s) but lost on the kit
p2-full example (0.26 s vs 0.18 s process); path luck, kept c=1.
Final: semi32 1.80 s in-process (~56 ms per hard semiprime, so the
~5 hardest hidden numbers cost ~0.3 s worst case), primes128
0.038 s, p2-full process min 0.168 s / median 0.205 s, well under
the 0.75 s cap. main.py 3450 bytes.

## Tests
test.py: 3480 checks passed - exhaustive 1..3000 vs naive oracle,
400 random < 10^12 vs trial-division oracle, 17 known edges
(pseudoprimes 2047/3215031751, Carmichael 561, 2^62-1, largest prime
below 2^62, prime squares/cubes/fourth powers), constructed large
factorisations, and all 4 kit examples byte-identical.
