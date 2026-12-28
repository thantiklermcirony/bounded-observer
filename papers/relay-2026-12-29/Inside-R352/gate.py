"""Four real target axes, positive words, complex physical gates. NumPy only."""
from itertools import combinations
from math import sqrt
import numpy as np

if not __debug__:
    raise RuntimeError("Run with assertions enabled.")

E = np.eye(4)
R = []
for j in range(3):
    g = E.copy()
    g[j:j+2, j:j+2] = np.array([[1, -1], [1, 1]])/sqrt(2)
    R.append(g)
TARGETS = [(str(i+1), E[i]) for i in range(4)]
TARGETS += [(f"{i+1}{j+1}", (E[i]+E[j])/sqrt(2))
            for i, j in combinations(range(4), 2)]
TARGETS.append(("b", np.ones(4)/2))
X = np.array([x for _, x in TARGETS]).T
TOL = 2e-12


def move(i, j):
    # Positive powers only. Two quarter-turns fix a minus on odd left routes.
    if i <= j:
        return "".join(str(k+1)*2 for k in range(i, j))
    left = "".join(str(k)*2 for k in range(i, j, -1))
    return left + str(j+1)*(4*((i-j) % 2))


def words(i, name):
    # Strings are chronological. Return (write W, read L).
    if name == "b":
        return move(i, 0)+"12213", "13223"+move(3, i)
    j = int(name[0])-1
    if len(name) == 1:
        return move(i, j), move(j, i)
    k = int(name[1])-1
    return (move(i, j)+str(j+1)+move(j+1, k),
            move(j, k-1)+str(k)+move(k, i))


def product(gates, word):
    m = np.eye(len(gates[0]), dtype=complex)
    for s in word:
        m = gates[int(s)-1] @ m
    return m


def show_schedules():
    length = 0
    print("Chronological W/L. A dash is the empty word.")
    for i in range(4):
        print(f"Launch {i+1}")
        for name, x in TARGETS:
            w, l = words(i, name)
            assert np.linalg.norm(product(R, w) @ E[i]-x) < TOL
            assert np.linalg.norm(product(R, l) @ x-E[i]) < TOL
            print(f"  {name:2s} {w or '-'}/{l or '-'}")
        lengths = [words(i, name) for name, _ in TARGETS]
        length = max(length, max(len(w) for w, _ in lengths)
                     +1+max(len(l) for _, l in lengths))
    print("Longest write, one gate and read:", length)


def gap():
    # Hilbert-Schmidt orthonormal basis spanning traceless complex matrices.
    basis = [np.outer(x, y) for i, x in enumerate(E)
             for j, y in enumerate(E) if i != j]
    for k in range(1, 4):
        basis.append(np.diag([1]*k + [-k] + [0]*(3-k))/sqrt(k*(k+1)))
    v = np.array(basis, complex).reshape(15, 16)
    assert np.linalg.norm(v @ v.conj().T-np.eye(15)) < TOL
    assert np.linalg.norm(v @ E.ravel()) < TOL
    cols = [np.concatenate([(g.T @ x @ g-x).ravel() for g in R]) for x in basis]
    values = np.linalg.svd(np.array(cols, complex).T, compute_uv=False)
    expected = sqrt(2-sqrt(2))
    assert abs(values[-1]-expected) < TOL
    assert np.count_nonzero(abs(values-expected) < TOL) == 3
    assert all(abs(np.trace(g)-(2+sqrt(2))) < TOL for g in R)
    print("Traceless complex singular gap %.10f, multiplicity 3." % values[-1])
    print("All target gate traces %.10f." % np.trace(R[0]))


rng = np.random.default_rng(352)


def unitary(d):
    u, _ = np.linalg.qr(rng.standard_normal((d, d))+1j*rng.standard_normal((d, d)))
    return u


def implementation(d, mixed):
    copies = d//4
    q = unitary(d)
    rest = d-4*copies
    gates = []
    for g in R:
        ph = np.exp(2j*np.pi*rng.random(copies))
        if mixed:
            ph[:] = ph[0]
        u = np.zeros((d, d), complex)
        u[:4*copies, :4*copies] = np.kron(g, np.diag(ph))
        if rest:
            u[-rest:, -rest:] = unitary(rest)
        gates.append(q @ u @ q.conj().T)
    labels = [np.eye(copies, dtype=complex)[i % copies] for i in range(4)]
    if mixed:
        labels[2], labels[3] = np.array([1, 1])/sqrt(2), np.array([1, 1j])/sqrt(2)
    launches = [q @ np.pad(np.kron(E[i], labels[i]), (0, rest)) for i in range(4)]
    assert np.linalg.norm(np.array(launches).conj() @ np.array(launches).T-E) < TOL
    assert all(np.linalg.norm(g.conj().T @ g-np.eye(d)) < TOL for g in gates)
    return gates, launches


def audit(d, mixed=False):
    gates, launches = implementation(d, mixed)
    largest = 0.
    count = 0
    for i, seed in enumerate(launches):
        recipes = [words(i, label) for label, _ in TARGETS]
        writes = np.column_stack([product(gates, w) @ seed for w, _ in recipes])
        reads = np.stack([seed.conj() @ product(gates, l) for _, l in recipes])
        for actual, ideal in zip([np.eye(d)]+gates, [E]+R):
            p = abs(reads @ actual @ writes)**2
            target = (X.T @ ideal @ X)**2
            largest = max(largest, np.max(abs(p-target)))
            count += p.size
    cross = abs(np.vdot(launches[1], product(gates, "11") @ launches[0]))**2
    assert largest < TOL and count == 1936
    assert abs(cross-(1 if d < 8 else 0)) < TOL
    print("d=%d  %-12s  private=%d  max error < 2e-12  cross=%.0f"
          % (d, "mixed labels" if mixed else "basis labels", count, cross))
    return count


if __name__ == "__main__":
    show_schedules()
    gap()
    total = sum(audit(d) for d in range(4, 10))
    total += sum(audit(d, True) for d in (8, 9))
    print("All", total, "private probability comparisons passed.")
