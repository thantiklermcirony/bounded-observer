"""R358. Common orientation, order tests and two sharp real bounds. NumPy only."""
from math import sqrt
from itertools import product
import numpy as np

I = np.eye
h = 1 / sqrt(2)
X, Z = I(2)[::-1], np.diag([1., -1.])
J = X @ Z


def check(a, b):
    assert np.max(np.abs(np.asarray(a)-np.asarray(b))) < 1e-11


def norm2(x):
    return float(np.vdot(x, x).real)


def direct_sum(a, b):
    u, v = len(a), len(b)
    return np.block([[a, np.zeros((u, v))], [np.zeros((v, u)), b]])


def order(w, j, k):
    """Minus/home amplitude on arbitrary home input, from the two route circuit."""
    n, r = len(w), len(j)
    q = direct_sum(j, I(n-r))
    step = np.linalg.matrix_power(w, k)
    p = (step @ q - q @ step)[:r, :r]/2
    c = step[:r, :r]
    b = (c + j @ c @ j)/2
    check(p, b @ j)
    check((c-b) @ j, j @ (c-b))
    check(b @ j, -j @ b)
    check(np.linalg.norm(p, 2), np.linalg.norm(b, 2))
    if r == 2:
        check(p.T @ p, I(2)*norm2(p[:, 0]))
    return p


def test_signs():
    gamma = [np.kron(X, I(2)), np.kron(Z, I(2)), np.kron(J, J)]
    for i, j in product(range(3), repeat=2):
        a, b = gamma[i], gamma[j]
        check(a, a.T)
        check(a @ b + b @ a, 2*I(4)*(i == j))
    r = gamma[0] @ gamma[1] @ gamma[2]
    check(r, -np.kron(I(2), J))
    check(r @ r, -I(4))
    check(r.T, -r)
    q = direct_sum(r, I(4))
    check(q @ q, direct_sum(-I(4), I(4)))
    for a in gamma:
        check(a @ r, r @ a)
    print("Three signed involutions: central square minus identity.")


def horizon():
    # The final link in one cycle reflects exactly one two-dimensional plane.
    cases = 0
    for k, r, dark in product(range(1, 13), (2, 4, 6), (0, 1)):
        n = r + 2*(k-1) + dark
        assert k == (n-r)//2+1
        w = I(n)
        blocks = [0]+list(range(r, n-dark, 2))
        for a in blocks:
            w[a:a+2, a:a+2] = 0
        for src, dst in zip(blocks, blocks[1:]+[0]):
            w[dst:dst+2, src:src+2] = Z if dst == 0 else I(2)
        check(w.T @ w, I(n))
        j = np.kron(I(r//2), J)
        for length in range(1, k+1):
            diff = order(w, j, length)
            check(diff.T @ diff, np.diag([1., 1.]+[0.]*(r-2))*(length == k))
        cases += 1
    print("Sharp last-link horizons:", cases, "real cycles, K=1 through 12.")


def four(w, v, p, q):
    n = len(w)
    check(w.T.conj() @ w, I(n))
    check(p @ v, v)
    check(p @ p, p)
    pair = [p, I(n)-p]
    paths = [w @ a @ w @ v for a in pair]
    joint = np.array([[norm2(b @ path) for b in pair] for path in paths])
    gates = [I(n), I(n)-2*p] + ([] if q is None else [q])
    last = [norm2(p @ w @ g @ w @ v) for g in gates]
    check(sum(joint.ravel()), 1)
    return joint, last


def sign_gap():
    # Three dimensions with x,z at home and y away.
    x, y, z = I(3)
    gap = 1/sqrt(20)
    a, b = .25+gap, .25-gap
    f = sqrt(2*a)*x + sqrt(2*b)*y
    v = x/(2*sqrt(a)) + z*sqrt(1-1/(4*a))
    def basis(u, t):
        q = (t-h*u)/h
        return np.column_stack([u, q, np.cross(u, q)])
    w = basis(h*(x+y), y) @ basis(v, f).T
    check(w @ v, h*(x+y))
    check(w @ f, y)
    pairs, probs = four(w, v, I(3)-np.outer(y, y), None)
    check(pairs, [[b, a], [a, b]])
    check(probs, [.5-gap, .5+gap])
    # Two complex dimensions reproduce the sign-only target.
    c = h*np.array([[1., -1j], [1., 1j]])
    joint, last = four(c, I(2)[0], np.diag([1., 0.]), None)
    check(joint, .25)
    check(last, .5)
    print(f"Real sign-only shortfall attained at D=3: {gap:.10f}.")


def small_examples():
    # Four real dimensions. The local quarter turn and calibration look perfect.
    x, z, y, t = I(4)
    w = h*np.column_stack([x+y, x-y, z+t, z-t])
    q, p = direct_sum(J, I(2)), np.diag([1., 1., 0., 0.])
    check(q @ q, I(4)-2*p)
    joint, last = four(w, x, p, q)
    check(joint, .25)
    check(last, .5)
    probe = h*(x+y)
    read = h*np.stack([z+y, -x+t])
    check(read @ read.T, I(2))
    check([norm2(read @ g @ probe) for g in (I(4), I(4)-2*p, q)], [.5, .5, 1])
    leak = norm2(order(w, J, 1)[:, 0])
    check(leak, .25)
    print(f"Four real dimensions: ideal main and calibration rows, order leak {leak:.6f}.")
    # Five real dimensions. Complete the first three columns, keeping them fixed.
    x, z, y, t, u = I(5)
    r = 1-h
    s = sqrt(1-r*r)
    cols = np.column_stack([h*(x+y), r*z+s*t, h*z-h*r/s*t+h*sqrt(1-r*r/(s*s))*u])
    rest = np.linalg.qr(cols, mode="complete")[0][:, 3:]
    w = np.column_stack([cols, rest])
    joint, last = four(w, x, np.diag([1., 1., 0., 0., 0.]), direct_sum(J, I(3)))
    check(joint, .25)
    check(last, .5)
    leak = norm2(order(w, J, 1)[:, 0])
    check(leak, (sqrt(2)-1)**2/4)
    print(f"Five real dimensions: ideal rows, minimum order leak {leak:.10f}.")
    for t in [0., .01, .05, .10]:
        bound = (sqrt(.5-t+sqrt(.25-t-t*t))-sqrt(.5+t))**2/(2+8*t)
        print(f"Shortfall {t:.2f}, one-plane order leak at least {bound:.10f}.")
    # Eight real dimensions. Store two binary choices using the padded unitary.
    a, b, c, d = I(4)
    m = h*np.column_stack([a+b, c+d, a-b, c-d])
    m = m[[0, 2, 1, 3]][:, [0, 2, 1, 3]]  # sort by final site
    w = np.kron(m, I(2))
    j = np.kron(I(2), J)
    p = direct_sum(I(4), np.zeros((4, 4)))
    joint, last = four(w, I(8)[0], p, direct_sum(j, I(4)))
    check(joint, .25)
    check(last, .5)
    for k in range(1, 10):
        check(order(w, j, k), 0)
    print("Eight real dimensions: ideal main rows and common orientation.")


def realify(a):
    return np.kron(a.real, I(2)) + np.kron(a.imag, J)


def transcripts():
    rng = np.random.default_rng(358)
    count = 0
    for d in range(2, 7):
        r = d//2
        p = np.diag([1.]*r+[0.]*(d-r))
        w, _ = np.linalg.qr(rng.normal(size=(d,d))+1j*rng.normal(size=(d,d)))
        q = I(d)-p+1j*p
        wr = realify(w)
        for k in range(1, d+2):
            check(order(wr, np.kron(I(r), J), k), 0)
        ops = [I(d), I(d)-2*p, q, p, I(d)-p]
        realops = [realify(a) for a in ops]
        for word in product(range(5), repeat=4):
            c, v = I(d)[0], I(2*d)[0]
            for i in word:
                c = ops[i] @ w @ c
                v = realops[i] @ wr @ v
            check(v, np.column_stack([c.real, c.imag]).ravel())
            check(norm2(v), norm2(c))
            count += 1
    print("Complex and real transcript comparisons:", count)


if __name__ == "__main__":
    test_signs()
    horizon()
    sign_gap()
    small_examples()
    transcripts()
