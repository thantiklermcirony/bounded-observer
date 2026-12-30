"""R415. Synthetic checks of the sign record law, with no hardware input."""
import itertools
import math

import numpy as np

Y = np.array([[0, -1j], [1j, 0]])
I = np.eye(2)
eps = 3e-11


def near(a, b):
    np.testing.assert_allclose(a, b, atol=eps, rtol=0)


def ket(c):
    """A qubit with Y expectation c and nonnegative conjugate overlap."""
    h = 0.5 * math.asin(c)
    return np.array([math.cos(h), 1j * math.sin(h)])


def outer(x):
    return np.outer(x, x.conj())


def tensor(xs):
    z = np.array([1.0])
    for x in xs:
        z = np.kron(z, x)
    return z


def words(n):
    return np.array(list(itertools.product([1, -1], repeat=n)))


def basis(signs):
    return np.array([tensor(ket(i) for i in word) for word in signs])


def law(signs, biases):
    return np.prod((1 + signs * np.asarray(biases)) / 2, axis=1)


def measures(p):
    q = p[::-1]
    return (np.abs(p-q).sum()/2, np.sqrt(p*q).sum(),
            np.max(np.abs(p-q)/(p+q)))


def trace_contrast(tau):
    return np.abs(np.linalg.eigvalsh(tau - tau.conj())).sum()/2


def table(n, c):
    """Total variation from opposite iid binary laws by counting majorities."""
    a, b = (1+c)/2, (1-c)/2
    return sum(math.comb(n, k) * (a**k * b**(n-k) - b**k * a**(n-k))
               for k in range(n//2 + 1, n+1))


def limits(n, C):
    lo, hi = 0., 1.
    for _ in range(64):
        x = (lo+hi)/2
        if table(n, x) <= C:
            lo = x
        else:
            hi = x
    return lo, math.sqrt(1-(1-C*C)**(1/n)), math.tanh(math.atanh(C)/n)


def check_meter(signs, p, tau, H, B):
    """Check the complex compressed POVM, real full effects and real isometry."""
    d, m = len(tau), len(signs)
    near(H @ tau, tau @ H)
    near(B.sum(axis=0), np.eye(d))
    near(B.conj(), B[::-1])
    near(B @ H, H @ B)
    l, U = np.linalg.eigh(B)
    assert l.min() > -eps
    # Spectral clipping avoids taking the square root of roundoff at zero.
    l[abs(l) < 1e-13] = 0
    roots = (U * np.sqrt(l[:, None, :])) @ U.conj().transpose(0, 2, 1)
    y = basis(signs)
    V = sum(np.kron(np.kron(y[j], y[j])[:, None], roots[j]) for j in range(m))
    near(V.imag, 0)
    near(V.T @ V, np.eye(d))
    near(V @ H, np.einsum("ij,abjk->abik", H, V.reshape(m,m,d,d)).reshape(V.shape))
    # Discard the spare register and input. The retained tokens are Y-diagonal.
    D = V.reshape(m,m,d,d)
    token = np.einsum("abij,jk,cbik->ac", D, tau, D.conj(), optimize=True)
    near(token, sum(p[j] * outer(y[j]) for j in range(m)))
    Fsum = np.zeros((d*m, d*m), complex)
    for j in range(m):
        E = sum(np.kron(outer(y[s]), B[s ^ j]) for s in range(m))
        near(E.imag, 0)
        Fsum += E
        for s in range(m):
            block = np.einsum("i,iajb,j->ab", y[s].conj(), E.reshape(m,d,m,d), y[s])
            near(np.trace(block @ tau), p[s ^ j])
    near(Fsum, np.eye(m*d))


def flagged(signs, p, C):
    q = p[::-1]
    common = np.minimum(p, q)
    h = (1-C)*common/common.sum()
    A = outer(np.append(ket(1), 0))
    E = np.diag([0, 0, 1])
    tau = C*A + (1-C)*E
    near(trace_contrast(tau), C)
    B = np.array([((a-r)*A + (b-r)*A.conj())/C + r*E/(1-C)
                  for a, b, r in zip(p, q, h)])
    check_meter(signs, p, tau, 3*E, B)


def unflagged(signs, p, C):
    tau = (I+C*Y)/2
    near(trace_contrast(tau), C)
    B = np.array([((a+b)*I + (a-b)*Y/C)/2 for a, b in zip(p, p[::-1])])
    check_meter(signs, p, tau, 0*I, B)


def split(signs, p, C):
    """Construct a real isometry and check the leftover qubit on every branch."""
    u = ket(C)
    F = measures(p)[1]
    r = math.sqrt(max(0., 1 - (1-C*C)/F**2))
    y = basis(signs)
    w = np.sqrt(p) @ y
    near(w @ w, F)
    out = np.kron(w, ket(r))
    V = np.stack((out.real/u[0].real, out.imag/u[1].imag), axis=1)
    near(V.T @ V, I)
    near(V @ u, out)
    near(V @ u.conj(), out.conj())
    for t, target in [(u, p), (u.conj(), p[::-1])]:
        v = (V @ t).reshape(len(p), 2)
        residual = ket(r) if t is u else ket(r).conj()
        for j, b in enumerate(y):
            near(outer(b.conj() @ v), target[j]*outer(residual))
    return r


def noisy(C):
    alpha = np.array([.91, .72, .63, .54])
    signs = words(len(alpha))
    law0 = law(signs, alpha)
    a, b = law0[0], law0[-1]
    tau = outer(ket(C))
    # Directly test the operator domination for every candidate word.
    A, B = a*tau+b*tau.conj(), b*tau+a*tau.conj()
    for f, g in zip(law0, law0[::-1]):
        t = (f-b)/(a-b)
        slack = t*A + (1-t)*B - (f*tau+g*tau.conj())
        assert np.linalg.eigvalsh(slack).min() >= -eps
    # Compare the real parity meter with the shared-flip law.
    p = np.zeros(len(signs))
    for j, d in enumerate(signs):
        K = I
        for bit, v in zip(d, alpha):
            K = K @ ((I+bit*v*Y)/2)
        p[j] = np.trace(K @ tau).real
    near(p, ((1+C)*law0+(1-C)*law0[::-1])/2)
    near(p @ signs, C*alpha)
    near(p[0], (a+b+C*(a-b))/2)
    for i in range(len(alpha)):
        for j in range(i):
            near(p @ (signs[:, i]*signs[:, j]), alpha[i]*alpha[j])
    return p[0]


def main():
    print("Stationary sign references | synthetic matrices")
    C = .6
    print("C = 0.6 | largest iid bias per record")
    print(" n     best    pure  guaranteed")
    for n in (1, 2, 3, 4, 8, 16, 32):
        b, u, w = limits(n, C)
        print(f"{n:2d}  {b:.6f} {u:.6f} {w:.6f}")
        if n <= 8:
            signs = words(n)
            p, q, r = [law(signs, x) for x in (b, u, w)]
            near(measures(p)[0], C)
            near(measures(q)[1], math.sqrt(1-C*C))
            near(measures(r)[2], C)
            for j, x in enumerate((b, u, w)):
                test = measures(law(signs, x+1e-6))
                assert (test[0], math.sqrt(1-test[1]**2), test[2])[j] > C
        if n <= 4:
            flagged(signs, p, C)
            unflagged(signs, r, C)
            assert split(signs, q, C) < 1e-7
    print("All-word real effects and token isometries through n=4 | passed")
    signs = words(3)
    arbitrary = np.array([.21, .09, .14, .11, .10, .17, .08, .10])
    near(sum(arbitrary), 1)
    flagged(signs, arbitrary, C)
    unflagged(signs, arbitrary, C)
    split(signs, arbitrary, C)
    r = split(signs, law(signs, [.2,.25,.3]), C)
    print(f"Independent biases 0.20, 0.25, 0.30 | pure residual bias {r:.6f}")
    print(f"Four unequal path visibilities | optimal whole word {noisy(C):.6f}")
    print("Nonproduct law, residual branches and noisy word bound | passed")


if __name__ == "__main__":
    main()
