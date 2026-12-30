"""R442. When a clock accelerates, what else has to change?"""
from math import sin, cos, sqrt, log2, factorial, comb, isclose

print("Fixed total time, unit coupling, fresh ancillary qubit initially zero.")
print("Rotate the ancillary qubit by angle 1/N. Warn at state one.")
print(" N   probability of any warning   distance bound   inverse-N bound")
for n in (2, 8, 32, 128, 512, 2048):
    eta = sin(1/n)**2
    actual = 1 - cos(1/n)**(2*n)
    estimate = n*(1-sqrt(1-eta)+eta/2)
    assert 0 <= actual <= estimate + 1e-10 and estimate <= 1.5/n + 1e-10
    print(f"{n:4d}         {actual:.9f}             {estimate:.9f}       {1.5/n:.9f}")

print("At scale 1/sqrt(N), exceptional quiet letters with probability 1/N.")
k = 1
while 1/factorial(k) > .01:
    k += 1
assert k == 5
for n in (8, 16, 64, 256):
    prob = 1 - sum(comb(n,i)*n**(-i)*(1-1/n)**(n-i) for i in range(k))
    union = comb(n, k) / n**k
    assert prob <= union <= 1/factorial(k)
    print(f"N={n:3d}   fifth hit {prob:.7f}   union {union:.7f}   uniform {1/factorial(k):.7f}")

print("Matched warning probabilities. Tolerance 1/4.")
print(" N  first quiet X-minus gap  identity exact dimension  dephaser lower")
for n in (2, 8, 16, 32, 64):
    p = 2**(-1/n)
    # Compare distributions by summing geometric weight and all-quiet.
    assert isclose(p**n, .5)
    assert isclose(p**n + sum(p**i*(1-p) for i in range(n)), 1)
    lower = 2**(n-1)
    assert isclose(p**n*(1-lower/2**n), .25)
    assert log2(lower)/n == 1-1/n
    print(f"{n:2d}           {p/2:.7f}                  {2+2*n:4d}            {lower}")
print("All scale and survival identities passed.")
