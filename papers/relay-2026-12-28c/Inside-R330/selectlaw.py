"""R330. Independent checks for Select.md. Run with Python and NumPy, assertions on."""
from fractions import Fraction as F
from math import comb, factorial, sqrt
import numpy as np


def lap(n):
    """Path Laplacian, with one incident edge at each end."""
    d = np.diff(np.eye(n, dtype=int), axis=0)
    return d.T @ d


def mixed_powers(n, kmax):
    """Trace rectangular difference for L+a P1+b Pn, a,b in {0,1}.

    Exact integer matrix multiplication, including all repeated endpoint visits.
    """
    out = [0]*(kmax+1)
    for a, b in ((0, 0), (1, 0), (0, 1), (1, 1)):
        mat = lap(n).astype(object)
        mat[0, 0] += a
        mat[-1, -1] += b
        power = np.eye(n, dtype=int).astype(object)
        for k in range(kmax+1):
            out[k] += (-1)**(a+b) * int(np.trace(power))
            power = power @ mat
    return out


def mixed_derivatives(n, maximum, b, t):
    """Keep exactly the coefficients 1, a, d, ad when taking matrix powers."""
    I = np.eye(n, dtype=int).astype(object)
    A = t*lap(n).astype(object) + b*I
    P, Q = np.diag(I[0]), np.diag(I[-1])
    base, left, right, both = I, 0*I, 0*I, 0*I
    series = [0]
    for _ in range(maximum):
        both = both @ A + left @ Q + right @ P
        left, right = left @ A + base @ P, right @ A + base @ Q
        base = base @ A
        series.append(int(np.trace(both)))
    return series


def sqrt_contrast(n, eps, mixed):
    """Certified Taylor interval for tr sqrt(I + eps*(L+a P1+b Pn))."""
    degree = len(mixed)-1
    leading = total = F(0)
    coeff = F(1)
    for k in range(1, degree+1):
        coeff *= (F(1, 2)-(k-1))/k
        total += coeff*eps**k*mixed[k]
        if k == 2*n:
            leading = F(2*n) * coeff * eps**k
    # All four matrices inside the perturbation have norm at most 5.
    q = 5*eps
    assert 0 < q < 1
    err = 4*n*q**(degree+1)/(1-q)
    assert leading < 0 and total+err < 0
    assert abs(err/leading) < F(1, 10**10)
    return total, leading, err


def assign(u, R):
    """Exact walk expansion of tr sum_{k=0}^{4R+3} (2I+L+diag(u))^k.

    Store a walk by its end vertex and extreme marked sites. Independent
    of the matrix-power calculation below. Unmarked walks stay at their root
    for accounting purposes. All indices are zero-based.
    """
    n = len(u)
    assigned = [0]*n
    for origin in range(n):
        paths = {(origin, n, -1): 1}
        for k in range(4*R+4):
            nxt = {}
            for (i, left, right), weight in paths.items():
                if i == origin:
                    if right == -1:
                        anchor = origin
                    else:
                        anchor = (left+right)//2
                        assert max(anchor-left, right-anchor) <= R
                    assigned[anchor] += weight
                def push(key, value):
                    nxt[key] = nxt.get(key, 0) + value
                push((i, left, right), weight*(2 + (i > 0) + (i+1 < n)))
                push((i, min(left, i), max(right, i)), weight*u[i])
                if i > 0:
                    push((i-1, left, right), -weight)
                if i+1 < n:
                    push((i+1, left, right), -weight)
            paths = nxt
    M = (2*np.eye(n, dtype=int) + lap(n) + np.diag(u)).astype(object)
    exact = sum(int(np.trace(np.linalg.matrix_power(M, k))) for k in range(4*R+4))
    assert sum(assigned) == exact
    return assigned


def ground_examples():
    """Two distinct mass ratios. The second frequency in each group is doubled."""
    gen = np.random.default_rng(330)
    worst, unpaired, approx_ratio = 0., 0., 0.
    for n in (2, 5, 9, 15):
        for _ in range(6):
            t, x, delta = gen.uniform(.1, .8), 1.25, .35
            u = gen.uniform(-delta, delta, size=n)
            M = np.diag(x+u) + t*lap(n)
            lam = np.linalg.eigvalsh(M)
            for m, v in ((1., 1.), (.5, 1.5)):
                freq = np.sqrt(m*m+v*v*lam)
                # One oscillator per mode at twice the scale.
                osc = np.sum(np.sqrt((2*m)**2+(2*v)**2*lam))/2
                L = np.vstack([np.diag(np.sqrt(m*m + v*v*(x+u))),
                               abs(v)*sqrt(t)*np.diff(np.eye(n), axis=0)])
                h = np.block([[np.zeros((n, n)), L.T],
                              [L, np.zeros((2*n-1, 2*n-1))]])
                eig = np.linalg.eigvalsh(h)
                assert np.allclose(eig[:n], -freq[::-1])
                assert np.max(abs(eig[n:2*n-1])) < 1e-12
                ferm = eig[:n].sum()
                worst = max(worst, abs(osc + ferm))
                unpaired = max(unpaired, abs(np.sum(np.sqrt((2*m+.3)**2+(2*v)**2*lam))/2+ferm))
                # Local polynomial at the spectral interval midpoint.
                center = m*m+v*v*(x+2*t)
                q = v*v*(2*t+delta)/center
                z = v*v*(lam-(x+2*t))/center
                assert np.max(abs(z)) <= q < 1
                for R in range(3):
                    degree = 4*R+3
                    poly = np.ones(n)
                    for k in range(1, degree+1):
                        c = (-1)**(k-1)*comb(2*k, k)/(4**k*(2*k-1))
                        poly += c*z**k
                    error = abs(freq.mean() - sqrt(center)*poly.mean())
                    bound = sqrt(center)*q**(degree+1)/(1-q)
                    assert error <= bound + 1e-13
                    if bound > 1e-10:
                        approx_ratio = max(approx_ratio, error/bound)
    assert worst < 1e-12 and unpaired > .1
    print("48 finite fermion and oscillator ground comparisons agree to 1e-12.")
    print(f"Changed-mass control, maximum absolute residual {unpaired:.6f}.")
    print(f"144 local polynomial bounds passed, max resolved error / bound {approx_ratio:.6f}.")


def main():
    print("R   vertices   first mixed power   coefficient   sqrt contrast / leading term")
    for R in range(6):
        n = 2*R+2
        powers = mixed_powers(n, 60)
        first = next(i for i, d in enumerate(powers) if d)
        assert first == 2*n and powers[first] == 2*n
        eps = F(1, 10**5)
        value, leading, err = sqrt_contrast(n, eps, powers)
        ratio = value/leading
        assert abs(ratio-1)+abs(err/leading) < F(1, 1000)
        # Equal weight, different squared mass ratios. At M=I+eps*B,
        # sqrt(3I+M) has contrast twice that at eps/4 for sqrt(I+eps*B).
        other, _, err2 = sqrt_contrast(n, eps/4, powers)
        assert value-2*other + err+2*err2 < 0
        # One fixed positive coupling. Check the top coefficients of T_k(b)
        # by forward differences of orders 0 to 3, then one vanishing order.
        t = 2
        rows = [mixed_derivatives(n, 2*n+3, b, t) for b in range(5)]
        assert all(not any(row[:2*n]) for row in rows)
        for j in range(4):
            k = 2*n+j
            vals = [row[k] for row in rows]
            for _ in range(j):
                vals = [b-a for a, b in zip(vals, vals[1:])]
            assert all(x == factorial(j)*comb(k, 2*n)*2*n*t**(2*n-2) for x in vals)
        print(f"{R}   {n:8d}   {first:17d}   {powers[first]:11d}   {float(ratio):.8f}")
    print("Square-root ratios at epsilon=1e-5, series remainder below 1e-10 in ratio.")
    print("Equal weights, distinct mass ratios: sqrt(M)-sqrt(3I+M) has negative mixed contrast in all six tests.")
    print("Fixed-coupling derivative checks: 24 polynomial leading coefficients passed.")
    checks = 0
    for R in range(4):
        n = 2*R+5
        u = [1 + (i*i+1) % 4 for i in range(n)]
        base = assign(u, R)
        for i in range(n):
            v = u.copy()
            v[i] += 2
            moved = assign(v, R)
            for j in range(n):
                if abs(i-j) > R:
                    assert base[j] == moved[j]
                    checks += 1
    print(f"Exact local reconstruction and {checks} out-of-radius tests passed.")
    ground_examples()


if __name__ == "__main__":
    main()
