"""R404. A nonorthogonal three-level continuation and a two-level control.

Run with Python 3 and NumPy, with assertions enabled. All trials are synthetic.
The launch sign is encoded in the state. The same instrument acts on both signs.
"""
from math import sqrt

import numpy as np

Z = complex(-1., sqrt(8.))/3
ROOT = sqrt(2.)
SIGNS = (1, -1)


def adj(x):
    return x.conj().T


def pure(x):
    return np.outer(x, x.conj())


def near(actual, ideal, tol=2e-10):
    np.testing.assert_allclose(actual, ideal, rtol=tol, atol=tol)


def positive(x):
    near(x, adj(x))
    assert np.linalg.eigvalsh(x).min() > -1e-12


def terminal(theta_sign, n):
    """Relative frequency of this signed result on stopping.

    Evaluate with exact integer recurrence, including very small probabilities.
    theta_sign is initial times final sign.
    """
    p, q = 1, -1
    for _ in range(n):
        p, q = q, -2*q-9*p
    return (3**n+theta_sign*p)/(2*3**n)


def filter_model(a, ell):
    assert 0 < a < 1 and 0 < ell < 1
    t = (1-a)*ell/(ROOT*(1-a*Z))
    u = np.diag([1., Z, Z**2])
    g = np.array([[1, t, 0], [t.conjugate(), 1, -t], [0, -t.conjugate(), 1]])
    val, vec = np.linalg.eigh(g)
    near(val, [1-ROOT*abs(t), 1, 1+ROOT*abs(t)])
    assert val[0] > 0
    f = (vec*np.sqrt(val))@adj(vec)
    inv = np.linalg.inv(f)
    near(adj(f)@f, g)
    k = sqrt(a)*f@u@inv
    d, effects, launch = {}, {}, {}
    for sign in SIGNS:
        v0 = np.array([1., sign/ROOT, 0.])
        v1 = np.array([0., 1/ROOT, sign])
        d[sign] = (1-a)/2*((1+sign*ell)*pure(v0)+(1-sign*ell)*pure(v1))
        effects[sign] = adj(inv)@d[sign]@inv
        positive(effects[sign])
        launch[sign] = f@np.array([1., sign*ROOT, 1.])/2
        near(np.vdot(launch[sign], launch[sign]), 1.)
    near(sum(d.values()), g-a*adj(u)@g@u)
    near(sum(effects.values())+adj(k)@k, np.eye(3))
    # Every orbit vector has continuation probability a. Other inputs need not.
    rates = np.linalg.eigvalsh(adj(k)@k)
    assert 0 < rates[0] < a < rates[-1] < 1
    # Diagonalize independently. The only eigenvalue pairs with ratio Z have
    # nonorthogonal eigenvectors. The orthogonal extreme pair has ratio Z**2.
    ev, vectors = np.linalg.eig(k)
    order = [np.argmin(abs(ev-sqrt(a)*Z**i)) for i in range(3)]
    near(ev[order], np.diag(u)*sqrt(a))
    right = vectors[:, order]
    near(abs(adj(right)@right), abs(g))
    pairs = [(i, j) for i in range(3) for j in range(3)
             if abs(ev[order[j]]/ev[order[i]]-Z) < 1e-10]
    assert pairs == [(0, 1), (1, 2)]
    for i, j in pairs:
        assert abs(np.vdot(right[:, i], right[:, j])) > 0
    # The positive normalization in R403 Mode returns a unitary.
    metric = adj(inv)@inv
    near(adj(k)@metric@k, a*metric)
    near(inv@k@f/sqrt(a), u)
    near(np.vdot(launch[1], launch[-1]), -1j*ROOT*t.imag)
    return k, effects, launch, t, f


def qubit(a):
    vec = {s: np.array([1., s], complex)/ROOT for s in SIGNS}
    return sqrt(a)*np.diag([1., Z]), {s: (1-a)*pure(vec[s]) for s in SIGNS}, vec


def orbit(model, a, start, count):
    k, effects, launches = model[:3]
    unit = launches[start]
    raw = unit.copy()
    states, records = [], []
    for n in range(count):
        # Independent normalized and unnormalized trajectories. Compare ratios
        # by removing the known survival factor before testing rare events.
        survival = np.vdot(raw, raw).real
        near(survival/a**n, 1.)
        near(raw/sqrt(survival), unit)
        row = np.array([np.vdot(raw, effects[s]@raw).real for s in SIGNS])
        expected = np.array([terminal(start*s, n) for s in SIGNS])
        near(row/((1-a)*a**n), expected)
        near(start*(row[0]-row[1])/sum(row), (Z**n).real)
        near(sum(row)/survival, 1-a)
        if n > 0:
            # At n=0 the wrong-sign target is exactly zero.
            near((row/sum(row))/expected, np.ones(2), 2e-8)
        states.append(unit)
        records.append(row)
        raw = k@raw
        step = k@unit
        near(np.vdot(step, step), a)
        unit = step/np.linalg.norm(step)
    near(np.sum(records)+a**count, 1.)
    return np.column_stack(states), np.array(records)


def distance(u, v):
    return np.linalg.norm(pure(u)-pure(v), ord='nuc')/2


def gram(states):
    cols = states[:, :4]
    return abs(adj(cols)@cols)**2


def compare(a, ell, count=66):
    tri = filter_model(a, ell)
    two = qubit(a)
    t, f = tri[-2:]
    records = []
    for start in SIGNS:
        states, body = orbit(tri, a, start, count)
        other, control = orbit(two, a, start, count)
        records.append(body)
        near(body, control)
        powers = start*Z**np.arange(count)
        ideal = f@np.vstack([np.ones(count), ROOT*powers, powers**2])/2
        near(states, ideal)
        # Whole-system means from swaps of two independent preparations.
        g3, g2 = gram(states), gram(other)
        i, j = np.indices((4, 4))
        near(g2, (1+(Z**(j-i)).real)/2)
        near(g3, g2**2+(t*(powers[i]-powers[j])).imag**2/2)
        near(g3[0, 1], 1/9+2/9*(ell*(1-a)**2/abs(1-a*Z)**2)**2)
        assert g3[0, 1] < g2[0, 1]
        assert np.linalg.matrix_rank(g2, tol=1e-9) == 3
        assert np.linalg.matrix_rank(g3, tol=1e-9) == 4
        v = np.array([3., -1., 1., -3.])
        near(v@g2@v, 0.)
        assert v@g3@v > 1.
        for n in range(4):
            for m in range(n+1, 4):
                for g, s in ((g2, other), (g3, states)):
                    near(distance(s[:, n], s[:, m]), sqrt(1-g[n, m]))
                # Give the two input states the same future instrument, then
                # compare their complete terminal records through a finite horizon.
                # The remaining survival mass is the same for both inputs.
                length = min(30, count-m)
                pn = body[n:n+length]/a**n
                pm = body[m:m+length]/a**m
                tv = np.sum(abs(pn-pm))/2
                assert tv <= min(sqrt(1-g2[n, m]), sqrt(1-g3[n, m]))+1e-9
    # The whole joint law for either initial sign, including arbitrary bias.
    near(records[0], records[1][:, ::-1])
    prior = .37
    joint = np.stack((prior*records[0], (1-prior)*records[1]))
    near(joint.sum(axis=(1, 2)), (1-a**count)*np.array([prior, 1-prior]))
    return g2, g3


def split_terminal(a, eta, visibility, ell):
    # Lower visibility by randomizing the emitted sign. A spare failure
    # outcome absorbs unused stopping mass if eta < 1-a.
    assert 0 < eta <= 1-a and 0 < visibility <= 1
    k, effects, launches, _, _ = filter_model(a, ell)
    report = {s: eta/(2*(1-a))*((1+visibility)*effects[s]+(1-visibility)*effects[-s])
              for s in SIGNS}
    lost = (1-eta/(1-a))*sum(effects.values())
    positive(lost)
    near(adj(k)@k+sum(report.values())+lost, np.eye(3))
    for sign in SIGNS:
        raw = launches[sign].copy()
        for n in range(61):
            row = [np.vdot(raw, report[s]@raw).real for s in SIGNS]
            near(sum(row)/(eta*a**n), 1.)
            near(sign*(row[0]-row[1])/(eta*a**n), visibility*(Z**n).real)
            near(np.vdot(raw, lost@raw)/a**n, 1-a-eta)
            raw = k@raw


if __name__ == "__main__":
    examples = [(.1, .99), (.25, .15), (.75, .9), (.9375, .5), (.99, .5), (.5, .8)]
    for a, ell in examples:
        g2, g3 = compare(a, ell, 417 if a == .5 else 66)
    split_terminal(3/16, 13/16, 3/13, .8)
    split_terminal((1-2**-16)*(1-(5/8)**48), 2**-16, 1., .8)
    print("Six filters, both initial signs, survival, terminal laws, and two split instruments passed.")
    print("Adjacent right eigenvectors are nonorthogonal. Physical and normalized metrics differ.")
    print("At a=1/2, ell=4/5, conditional four-state swap matrices")
    for name, g in (("qubit", g2), ("qutrit", g3)):
        print(name, "rank", np.linalg.matrix_rank(g, tol=1e-9))
        for row in g:
            print(" ".join(f"{x:.9f}" for x in row))
    print("n, survival, same-sign conditional probability, qutrit swap(0,n), "
          "qubit distance, qutrit distance")
    vec, _ = orbit(filter_model(a, ell), a, 1, 417)
    for n in (1, 5, 74, 416):
        p = terminal(1, n)
        swap = abs(np.vdot(vec[:, 0], vec[:, n]))**2
        near(swap, p**2+(filter_model(a, ell)[3]*(1-Z**n)).imag**2/2)
        assert (swap < p) if n == 1 else (swap > p)
        print(f"{n} {a**n:.8e} {p:.8e} {swap:.9f} {sqrt(1-p):.9f} {sqrt(1-swap):.9f}")
