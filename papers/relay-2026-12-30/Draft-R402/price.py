"""R402 synthetic checks. Python 3.11, NumPy and SciPy. No experiment."""
from fractions import Fraction as Q
from math import atanh, cosh, expm1, hypot, log, sinh, sqrt
import numpy as np
from scipy.linalg import block_diag, expm
from scipy.optimize import root
from scipy.special import xlogy

rng = np.random.default_rng(402051)
pauli_x = np.array([[0., 1.], [1., 0.]])
pauli_z = np.diag([1., -1.])


def close(x, y, tol=2e-10):
    np.testing.assert_allclose(x, y, atol=tol, rtol=tol)


def relative_moments(c, g):
    # Exact coefficients in a formal basis 1, log(t_1), ..., log(t_l).
    # The basis need not be independent for this identity check.
    vals = [(1+i*c)*(1+j*g) for i in (-1, 1) for j in (-1, 1)]
    nodes = sorted(set(vals))
    l = len(nodes)
    n = 2*l
    mat = []
    for i, t in enumerate(nodes):
        unit = [Q(j == i) for j in range(l)]
        mat.append([t**j for j in range(n)]+[Q(0)]+unit)
        mat.append([Q(j)*t**(j-1) for j in range(n)]+[1/t]+[Q(0)]*l)
    raw = [row.copy() for row in mat]
    for j in range(n):
        z = next(h for h in range(j, n) if mat[h][j])
        mat[j], mat[z] = mat[z], mat[j]
        mat[j] = [u/mat[j][j] for u in mat[j]]
        for h in range(n):
            if h != j:
                mat[h] = [v-mat[h][j]*u for v, u in zip(mat[h], mat[j])]
    coef = [row[n:] for row in mat]

    def apply(v):
        return [sum(v[k]*coef[k][h] for k in range(n)) for h in range(l+1)]

    for row in raw:
        assert apply(row[:n]) == row[n:]
    powers = [sum((v/4)**k for v in vals) for k in range(1, n+1)]
    relative = [4**j*u for j, u in enumerate(powers)]
    assert apply(relative) == [Q(0)]+[t*vals.count(t)/4 for t in nodes]
    assert powers[0] == 1
    base = [1.]+[log(t) for t in nodes]
    h = np.array([[float(x) for x in row] for row in coef]) @ base
    close(h@np.array(relative, float), jcost(c)+jcost(g))
    err = np.sum(abs(h[1:])*4.**np.arange(1, n))
    print(f"{n} moments c={c}, g={g}, D=4: " + " ".join(map(str, powers)))
    print(f"  exact Hermite identity, J={jcost(c)+jcost(g):.9f} nat, "
          f"error multiplier (k>=2) {err:.6f}")
    # Test the upper bound on spectra away from the knots, including zeros.
    for d in range(2, 11):
        for _ in range(12):
            p = rng.dirichlet(np.ones(d))
            p[0] = 0.
            p /= p.sum()
            R = d*p
            actual = np.sum(xlogy(p, R))
            upper = sum(h[j-1]*d**(j-1)*np.sum(p**j) for j in range(1, n+1))
            assert upper >= actual-1e-9
    return n


def jcost(c):
    c = float(c)
    return ((1+c)*np.log1p(c)+(1-c)*np.log1p(-c))/2


def deficit(rho):
    p = np.maximum(np.linalg.eigvalsh(rho), 0.)
    return log(len(p))+np.sum(xlogy(p, p))


def partition(a, b, q):
    return (1-q)*cosh(hypot(a, b))+q*cosh(a)*cosh(b)


def dual(c, g, q):
    def grad(v):
        a, b = v
        r = hypot(a, b)
        k = (1-q)*(sinh(r)/r if r else 1.)
        da = k*a+q*sinh(a)*cosh(b)
        db = k*b+q*sinh(b)*cosh(a)
        return np.array([da, db])/partition(a, b, q)-[c, g]

    sol = root(grad, [atanh(c), atanh(g)], tol=1e-12)
    close(grad(sol.x), 0.)
    a, b = sol.x
    assert min(a, b) >= 0.
    return a, b, a*c+b*g-log(partition(a, b, q))


def qcheck(c, g, q, J):
    delta = J-jcost(c)-jcost(g)
    a, b = atanh(c), atanh(g)
    lam = 1-cosh(hypot(a, b))/(cosh(a)*cosh(b))
    # Check without division near zero.
    assert (1-q)*lam <= -expm1(-delta)+2e-10
    return 1+expm1(-delta)/lam if lam > 1e-12 else None


def known_blocks(plus, minus):
    d = len(plus)
    x = np.kron(pauli_x, np.eye(d))
    z = np.kron(pauli_z, np.eye(d))
    B = block_diag(plus, minus)
    f = z@B
    L = (plus-minus)/2
    q = np.trace(L@L).real/d
    comm = x@B-B@x
    close(q, np.vdot(comm, comm).real/(8*d))
    residue = B-np.kron(pauli_z, L)
    close(np.vdot(residue, residue).real/(2*d), 1-q)
    return x, f, L, q


def attain(c, g, k, r):
    # Explicit sector-controlled unitary and its Gibbs state.
    n = 2*r
    I = np.eye(n)
    B0 = np.kron(np.eye(r), pauli_z)
    flip = block_diag(*[pauli_x if i < k else np.eye(2) for i in range(r)])
    x, f, L, q = known_blocks(B0, flip.T@B0@flip)
    close(q, k/r)
    a, b, val = dual(c, g, q)
    R = expm(a*x+b*f)
    close(np.trace(R)/(2*n), partition(a, b, q))
    rho = R/np.trace(R)
    close(np.trace(rho@x), c)
    close(np.trace(rho@f), g)
    close(deficit(rho), val)
    lower = qcheck(c, g, q, val)
    if k == 0:
        close(val, jcost(hypot(c, g)))
        close(rho, (np.eye(2*n)+c*x+g*f)/(2*n))
    if k == r:
        close(val, jcost(c)+jcost(g))
        close(rho, np.kron((np.eye(2)+c*pauli_x)/2, (I+g*L)/n))
        close(lower, 1.)
    return val, lower


def unitary(n):
    z = rng.normal(size=(n,n))+1j*rng.normal(size=(n,n))
    return np.linalg.qr(z)[0]


def random_case(i):
    d = 2+i % 8
    B0 = np.diag(np.where(np.arange(d) <= (i//8) % (d-1), 1., -1.))
    u, v = unitary(d), unitary(d)
    x, f, L, q = known_blocks(u.conj().T@B0@u, v.conj().T@B0@v)
    z = rng.normal(size=(2*d, d))+1j*rng.normal(size=(2*d, d))
    rho = z@z.conj().T
    rho /= np.trace(rho)
    c = abs(np.trace(rho@x).real)
    g = abs(np.trace(rho@f).real)
    J = deficit(rho)
    qcheck(c, g, q, J)
    a, b = rng.uniform(.01, 1.2, size=2)
    K = a*x+b*f
    ev = np.linalg.eigvalsh(K)
    for k in range(1, 10, 2):
        close(np.sum(ev**k)/sum(abs(ev)**k), 0.)
    z0 = np.trace(expm(K)).real/(2*d)
    vals = np.linalg.eigvalsh(L)
    avg = np.mean([cosh(sqrt(max(0., a*a+b*b+2*a*b*t))) for t in vals])
    close(z0, avg)
    assert z0 <= partition(a, b, q)+1e-11
    assert J+1e-10 >= dual(c, g, q)[2]


if __name__ == "__main__":
    assert relative_moments(Q(1, 2), Q(1, 2)) == 6
    assert relative_moments(Q(1, 2), Q(1, 4)) == 8
    print("c=g=0.5:    q       J (nat)       J (bit)    inferred lower q")
    prev = 1.
    for k in range(5):
        val, lower = attain(.5, .5, k, 4)
        assert val < prev
        prev = val
        print(f"          {k/4:.2f}   {val:.9f}   {val/log(2):.9f}   {max(0., lower):.9f}")
    for k in range(1, 8):
        for c, g in ((.2, .51), (.42, .67), (.8, .82), (.71, .23)):
            attain(c, g, k, 7)
    for i in range(180):
        random_case(i)
    print("33 exact-device Gibbs examples and 180 random complex trials passed.")
    print("216 additional spectra with zeros passed the Hermite upper bounds.")
