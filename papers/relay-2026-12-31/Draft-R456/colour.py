"""R456. Balanced-colour channel checks and a collective energy control."""
from itertools import combinations
from math import comb,sqrt
import numpy as np


def root(r,q):
    a, b = r-2, r-1-2/(q+1)
    return 2/(q+1)**2/(b+sqrt(b*b+4*a/(q+1)**2))


def coefficients(r,q):
    x = root(r,q)
    v = x+1/(q+1)
    signs = []
    for plus in combinations(range(r), r//2):
        signs.append([-x+(v if i in plus else -v) for i in range(r)])
    vals = np.array(signs)
    assert vals.min() >= -1/(q-1)-1e-13 and vals.max() <= 1/(q+1)+1e-13
    assert np.max(abs(vals.mean(axis=0)+x)) < 1e-11
    cov = (vals.T @ vals)/len(vals)
    assert np.max(abs(cov[~np.eye(r,dtype=bool)]+x)) < 1e-11
    return x/(1+x)


if __name__ == "__main__":
    print(" q   r   assignments   certified endpoint fraction")
    for q in (2,3,5,11):
        for r in (2,4,6,8,12):
            c = coefficients(r,q)
            if r==2:
                assert abs(c-1/q**2)<1e-12
            print(f"{q:2d} {r:3d} {comb(r,r//2):9d}       {c:.9f}")
    print("Complete graphs. Energies (sum Z)^2/n. Central shell degeneracy in bits.")
    from math import log2
    for n in (4,16,64,256,1024,4096):
        width=n
        # Exact normalized trace, checking the multiplicities by recurrence.
        total=0
        v=1
        for i in range(n+1):
            total += v*(n-2*i)**2
            v = v*(n-i)//(i+1)
        assert total == n*(1 << n)
        contact = 2*(n-1)/n
        assert root(n,2)/(1+root(n,2)) <= 1/n
        print(f"n={n:4}  mean/span={1/n:.8f}  contact={contact:.6f}  "
              f"log2(shell)={log2(comb(n,n//2)):.4f}")
    print("All signed first and edge moments passed. Exact collective trace checked.")
