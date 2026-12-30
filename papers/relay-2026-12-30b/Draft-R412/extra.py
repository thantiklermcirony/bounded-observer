"""R412. A new direction invisible for exactly 2N-1 steps."""
from math import comb, factorial


def sequence(n, coupling):
    # Extend diag(0,...,n-1) by one direction joined to a last difference.
    v = [(-1)**i*comb(n-1, i) for i in range(n)]
    x = [1]*n
    y = 0
    result = []
    for _ in range(2*n+1):
        result.append(sum(x))
        x, y = ([i*a+coupling*b*y for i, (a,b) in enumerate(zip(x,v))],
                coupling*sum(a*b for a,b in zip(v,x)))
    return result


for n in range(1, 31):
    a = sequence(n, 0)
    assert a == [sum(i**k for i in range(n)) for k in range(2*n+1)]
    for coupling in (1, 2, -3):
        b = sequence(n, coupling)
        assert a[:-1] == b[:-1]
        assert b[-1]-a[-1] == (coupling*factorial(n-1))**2
    if n in [1, 2, 3, 4, 10, 20, 30]:
        print(f"N = {n:2d}. Same through {2*n-1:2d}. First difference at {2*n:2d}.")
        if n == 2:
            print("Trace returns", a)
            print("Rival returns", sequence(n, 1))
print("90 positive models with an extra direction. Exact integer arithmetic.")
