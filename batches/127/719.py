"""ID 719. Exact integer tests for the phase conversion and spectral estimate."""
from itertools import product

if not __debug__:
    raise RuntimeError("Enable assertions")

# Encode a fourth root of unity by its exponent modulo 4.
total = mismatches = 0
for n in range(4):
    size = 1 << n
    for x in range(size):
        for l in range(size):
            S = sum(((l & x) >> i) & 1 for i in range(n))
            pairs = sum(((l & x) >> i & 1) * ((l & x) >> j & 1)
                        for i in range(n) for j in range(i+1, n))
            for q in range(1 << (n*n)):
                Q = sum((q >> (n*i+j) & 1) * (x >> i & 1) * (x >> j & 1)
                        for i, j in product(range(n), repeat=2))
                catalog = (S % 2 + 2 * (Q % 2)) % 4
                corrected = (S + 2 * (Q + pairs)) % 4
                naive = (S + 2 * Q) % 4
                assert corrected == catalog
                mismatches += naive != catalog
                total += 1
print(719, "phase tests", total, "naive errors", mismatches)

# Liu-Zhou Section 2, k=20. All tests are over integers.
# sqrt(3) < 97/56, W=1+sqrt(3)<41/15, alpha=40*(2-sqrt(3))/W.
assert 3 * 56**2 < 97**2
assert 153 * 15 < 41 * 56
assert 40 * (112-97) * 51 == 200 * 153
# 2^(-alpha) < 2^(-200/51) < 33/500.
assert 2**200 * 33**51 > 500**51
# 1 + (41/15) log_2(467/500) > 240/329.
D = 329
assert 2**((D-240)*15) * 467**(41*D) > 500**(41*D)
print(719, "k=20 arithmetic certificate passed, conditional denominator", D)

# Exact tail test for the constructive N(d,C) in the note.
cases = 0
for d, C in product(range(7), (0, 1, 2, 31, 1024)):
    m = max(d+1, 1 + C * (d+1)**(d+1) * (2*D)**d)
    for h in (m, m+1, 2*m+13):
        for n in (D*h, D*(h+1)-1):
            assert n // D == h
            assert C * n**d * (d+1)**(d+1) < h**(d+1)
            cases += 1
print(719, "threshold checks", cases)
