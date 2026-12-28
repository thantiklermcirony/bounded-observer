"""R315. Coherent clock with a fixed address reused after each interval.

Python 3 and NumPy. Rational uniform error tests and explicit small unitaries.
"""
import os
for key in ("OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS", "OMP_NUM_THREADS",
            "BLIS_NUM_THREADS", "VECLIB_MAXIMUM_THREADS"):
    os.environ[key] = "1"
from fractions import Fraction as F
from math import factorial as fac, sqrt, cos, sin
import numpy as np

if not __debug__:
    raise RuntimeError("Enable assertions")

I = np.eye(2)
G = np.diag([1., -1.])


def phase(t):
    return cos(t)*I-1j*sin(t)*G


def bound(K, L):
    eps = F(1, 2**(L+1)*fac(L+1))
    eps += 2*sum(F(1, 4**n*fac(n)) for n in range(K+1, L+1))
    return eps*eps*(3+eps)


def weights(K, L, time):
    assert 0 <= time <= 1 and 1 <= K <= L
    x = time/4
    a = [(1+(n > 0))*sum((-1)**j*x**(n+2*j)/(fac(j)*fac(n+j))
                          for j in range((L-n)//2+1)) for n in range(K+1)]
    assert min(a) >= 0 and sum(a) < 2
    padding = (2-sum(a))/2
    a[0] += padding
    return a+[padding]


def check(A, B, tol=3e-13):
    np.testing.assert_allclose(A, B, atol=tol, rtol=0)


def plane(n, i, j, c, s):
    R = np.eye(n)
    R[i, i] = R[j, j] = c
    R[i, j], R[j, i] = -s, s
    return R


def prepare(probs, dim):
    """Star tree of sequential rotations, leaving the root amplitude last."""
    out = np.eye(dim)
    for j in range(1, len(probs)):
        total = probs[0]+sum(probs[j:])
        rem = probs[0]+sum(probs[j+1:])
        out = plane(dim, 0, j, sqrt(rem/total), sqrt(probs[j]/total))@out
    check(out[:len(probs), 0], np.sqrt(probs))
    return out


def reflections(sites, clock):
    n = len(sites)
    U = np.kron(prepare(sites, n), I)
    d = U[:, 0]
    D = np.diag([0., 1.])
    B = np.zeros((2*n, 2*n))
    for i, p in enumerate(clock):
        B[2*i:2*i+2, 2*i:2*i+2] = plane(2, 0, 1, sqrt(1-p), sqrt(p))
    C = B.T@np.kron(np.eye(n), D)@B
    sign = -np.eye(2*n)
    sign[0, 0] = 1
    Rd = U@sign@U.T
    Rc = B.T@np.kron(np.eye(n), 2*D-I)@B
    mu = float(sites@clock)
    check(C@C, C)
    check(d@C@d, mu)
    check(Rc, 2*C-np.eye(2*n))
    W = Rd@Rc
    check((W+W.T)@d/2, (2*mu-1)*d)
    return d, Rd, Rc, mu


def circuit(sites, clock, K, L, time):
    d, Rd, Rc, mu = reflections(sites, clock)
    nc = len(d)
    nlabel = 1 << (K+1).bit_length()
    probs = np.array(weights(K, L, time))/2
    label = prepare(probs, nlabel)
    prep = np.kron(label, np.eye(2*nc))
    select = np.eye(len(prep), dtype=complex)
    for n in range(1, K+2):
        if n == K+1:
            V = -np.eye(2*nc)
        else:
            word = Rc.copy()
            for _ in range(1, n):
                word = Rc@Rd@word
            V = np.kron(word, (-1j)**n * (G if n % 2 else I))
        s = slice(n*2*nc, (n+1)*2*nc)
        select[s, s] = V
    U = prep.T@select@prep
    J = np.kron(np.kron(np.eye(nlabel)[:, 0], d)[:, None], I)
    Z = np.eye(len(U))-2*J@J.T
    A = -U@Z@U.conj().T@Z@U
    check(U.conj().T@U, np.eye(len(U)))
    check(A.conj().T@A, np.eye(len(A)))
    # Independent recurrence for the polynomial used in the clean block.
    x = 2*mu-1
    T = [1., x]
    for n in range(2, K+1):
        T.append(2*x*T[-1]-T[-2])
    z = sum(2*probs[n]*(-1j)**n*T[n] for n in range(K+1))-2*probs[-1]
    P = np.diag([z, z.conjugate()])
    check(J.T@U@J, P/2)
    check(J.T@A@J, (3-abs(z)**2)*P/2)
    full = np.kron(np.eye(len(A)//2), phase(time/2))@A
    return full, J, phase(time*mu)


def trial(sites, clock, K, L, time, count=1):
    U, J, target = circuit(sites, clock, K, L, time)
    if count > 1:
        # Noncommuting spin rotation between intervals, with no resets.
        R = plane(2, 0, 1, cos(.31), sin(.31))
        U = np.linalg.matrix_power(np.kron(np.eye(len(U)//2), R)@U, count)
        target = np.linalg.matrix_power(R@target, count)
    error = np.linalg.norm(U@J-J@target, ord=2)
    assert error <= count*sqrt(float(bound(K, L)))*time**(K+1)+2e-11
    return error


def main():
    for K, L, count, cap in ((6, 10, 1, F(434, 10**10)),
                             (8, 12, 1000, F(374, 10**10))):
        assert count**2*bound(K, L) < cap**2
        print(f"K={K}, L={L}, intervals={count}: certified joint error < {float(cap):.2e}")
        print(f"  controlled clock reflections {3*K*count}, "
              f"tree-based reflections {(3*K-1)*count}")
    # One clock flag, all projection overlaps including the endpoints.
    one = np.ones(1)
    errors = [trial(one, np.array([mu]), 6, 10, 1.) for mu in np.linspace(0, 1, 101)]
    print(f"101 overlaps including 0 and 1, largest observed joint error {max(errors):.3e}")
    for t in (0., .25, .5, .75):
        trial(one, np.array([.29]), 6, 10, t)
    clocks = np.array([7/8, 3/4, 1/2])
    for name, weights3 in (("receive", [4, 2, 1]), ("send", [1, 2, 4])):
        sites = np.array(weights3)/7
        err = trial(sites, clocks, 6, 10, 1.)
        rep = trial(sites, clocks, 8, 12, 1., 1000)
        print(f"{name}: mean {sites@clocks:.9f}, joint error {err:.3e}, "
              f"1000 interleaved {rep:.3e}")
    print("Clean blocks, full unitaries and joint errors passed.")


if __name__ == "__main__":
    main()
