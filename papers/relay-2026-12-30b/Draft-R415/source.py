"""Two independently routed reference pairs, synthetic density matrices."""
import itertools
import numpy as np

I = np.eye(2)
Y = np.array([[0., -1j], [1j, 0.]])
Z = np.diag([1., -1.])
E = np.add.outer(np.arange(3), np.arange(3)).ravel()
chi = np.array([1, 1, 1j])/np.sqrt(3)
v2 = np.kron(chi, chi)
sigma = np.outer(v2, v2.conj()) * (E[:, None] == E)
tau = sigma.real
u = np.eye(9)[4]
v = (np.eye(9)[2] + np.eye(9)[6])/np.sqrt(2)
J = 1j*(np.outer(v, u)-np.outer(u, v))
B = np.kron(Y, J).real
star = 2*np.sqrt(2)/9


def omega(s, c=star):
    return (np.kron(I, tau) + s*c/2*B)/2


def product(s, g=1):
    return np.kron((I+s*g*Y)/2, sigma if g == 1 else sigma.conj())


def entropy(t):
    w = np.linalg.eigvalsh(t)
    assert w.min() >= -2e-13 and abs(w.sum()-1) < 1e-12
    w = w[w > 1.e-14]
    return -w@np.log2(w)


def info(t):
    a = t.reshape(2, 9, 2, 9)
    return entropy(a.trace(axis1=1, axis2=3))+entropy(a.trace(axis1=0, axis2=2))-entropy(t)


def h(a):
    return entropy(np.diag([a, 1-a]))


def price(c):
    return (h(1/3) - h((1+3*np.hypot(1/9, c))/2))/3


def close(x, y):
    np.testing.assert_allclose(x, y, atol=4e-13, rtol=0)


def pair_scores(t, sign):
    # path one and reference one or two, tracing out all remaining wires
    a = t.reshape(2, 9, 2, 9, 2, 9, 2, 9)
    self_pair = np.einsum('aijkbujk->aibu', a)
    crossed = np.einsum('aijdbijh->adbh', a)
    return np.array([sign*np.trace(x.reshape(18, 18)@B) for x in (self_pair, crossed)])


def main():
    close(omega(1), product(1).real)
    close(omega(-1), np.kron(Z, np.eye(9))@omega(1)@np.kron(Z, np.eye(9)))
    close(info(product(1)), 0)
    close(info(omega(1)), entropy(tau)-entropy(sigma))
    assert np.linalg.matrix_rank(omega(1)) == 10
    for c in np.linspace(-star, star, 101):
        for s in (-1, 1):
            t = omega(s, c)
            close(info(t), price(c))
            close(s*np.trace(t@B), c)
    assert np.linalg.eigvalsh(omega(1, star+1e-6)).min() < -1e-9
    print("score     minimum bits    (real joint state, fixed marginals)")
    for c in (0., star/2, star):
        print(f"{c:.8f}  {abs(price(c)):.8f}")
    # A family with fixed marginals and extra coherences. Two real product
    # terms share a random path sign with a small signed reference offset.
    rng = np.random.default_rng(20261230)
    w, a = np.linalg.eigh(tau)
    a = a[:, w > 1e-10]
    mask = np.tile(E, 2)[:, None] == np.tile(E, 2)
    R = np.kron((1j*Y).real, np.eye(9))
    for _ in range(120):
        b = rng.normal(size=(6, 6))
        b = b+b.T-np.eye(6)*(np.trace(b)/3)
        d = a@b@a.T/(10*np.linalg.norm(b))
        t = np.kron(I, tau)/2 + np.kron(Z, d)/2
        s = rng.choice([-1, 1])
        r = rng.random()
        t = r*omega(s)+(1-r)*t
        pinched = t*mask
        close((pinched+R@pinched@R.T)/2, omega(s, r*star))
        assert info(t) >= price(r*star)-1.e-12
    print("202 signed tradeoff checks, 120 perturbed simulators")
    for s, t in itertools.product((-1, 1), repeat=2):
        nominal = np.kron(product(s), product(t))
        real = np.kron(omega(s), omega(t))
        no = np.kron(omega(s, 0.), omega(t, 0.))
        for state, expect in ((nominal, [star, star]), (nominal.real, [star, star]),
                              (real, [star, 0]), (no, [0, 0])):
            close(pair_scores(state, s), expect)
    print("pair scores before / after swap, all four label pairs checked")
    for name, state in (("product", nominal), ("shared", nominal.real),
                        ("fresh", real), ("local", no)):
        a, b = pair_scores(state, 1).real
        print(f"{name:<8} {abs(a):.8f} {abs(b):.8f}")
    radius = np.sqrt(2*np.log(400)/2000)
    assert 2*radius < star
    print(f"simultaneous 99% statistical radius only {radius:.8f}")


if __name__ == "__main__":
    main()
