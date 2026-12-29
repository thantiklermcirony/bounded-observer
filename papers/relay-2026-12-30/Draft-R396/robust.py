"""R396. Pair-error profiles and dimension checks. Python 3 and NumPy."""
from itertools import product
from math import pi, sqrt, sin, log2
import numpy as np

I = np.eye(2, dtype=complex)
X, Z = I[::-1], np.diag([1., -1.])
rng = np.random.default_rng(3969)
tol = 4e-11


def profile(x, ret):
    w = np.sqrt(np.clip(1-x if ret else x, 0, 1))
    t = pi/sqrt(2) if ret else pi/2
    l = (np.cos(2*t*np.sqrt(1+w)) + np.cos(2*t*np.sqrt(1-w)))/2
    return (1-l if ret else 1+l)/2


def unitary(h):
    a, v = np.linalg.eigh(h)
    return (v*np.exp(-1j*a)) @ v.conj().T


def random_h(d):
    a = rng.normal(size=(d, d)) + 1j*rng.normal(size=(d, d))
    return (a+a.conj().T)/sqrt(2*d)


def sign(d):
    u = unitary(random_h(d))
    return (u*rng.choice([-1, 1], d)) @ u.conj().T


def pairs():
    grid = np.linspace(0., 1., 10001)
    for ret in (True, False):
        y = profile(grid, ret)
        assert np.all(np.diff(y) > 0)
        assert np.all(np.diff(y, 2)*(-1 if ret else 1) > 0)
    count = 0
    for d in (2, 4, 8):
        eye, q = np.eye(2*d), np.kron(Z, np.eye(d))
        z = np.zeros((d, d))
        for trial in range(24):
            u = unitary(random_h(d))
            a = np.block([[z, u], [u.conj().T, z]])
            b = np.block([[sign(d), z], [z, sign(d)]])
            c = (a @ b + b @ a)/2
            g = random_h(2*d)
            rho = g @ g + .03*eye
            rho /= np.trace(rho)
            for ret in (True, False):
                target = 1 if ret else -1
                kick = unitary((pi/sqrt(2) if ret else pi/2)*(a+b))
                defect = c @ c if ret else eye - c @ c
                eig, v = np.linalg.eigh(defect)
                predicted = (v*profile(eig, ret)) @ v.conj().T
                # Construct the full sequential wrong-outcome effect.
                observed = np.zeros_like(predicted)
                for outcome in (-1, 1):
                    branch = (eye-target*outcome*q) @ kick @ (eye+outcome*q)/4
                    observed += branch.conj().T @ branch
                assert np.linalg.norm(observed-predicted) < tol
                x = np.trace(rho @ defect).real
                e = np.trace(rho @ observed).real
                curve = profile(x, ret)
                if ret:
                    assert sin(pi/sqrt(2))**2*x <= e+tol
                    assert e <= curve+tol and curve <= pi**2*x/8+tol
                else:
                    assert pi**2*x/16 <= curve+tol
                    assert curve <= e+tol and e <= profile(1., False)*x+tol
                pol = .41
                raw = np.trace((eye-target*q) @ kick @ (eye+pol*q)
                               @ kick.conj().T).real/(4*d)
                assert abs(raw-(1-pol)/2-pol*np.trace(observed).real/(2*d)) < tol
                count += 1
    print("Profile grid 10001 points, strict curvature and monotonicity checks passed")
    print(count, "random sequential effects, weighted states and contrast conversions passed")


def cost(signs):
    """Explicit dilation and random access bound for two proposed qubits."""
    m, d = len(signs), len(signs[0])
    signs = np.array(signs)
    words = list(product((0, 1), repeat=m))
    ranks = {w:i for i, w in enumerate(words)}
    samples = []
    for w in words:
        a = np.eye(d)
        for bit, s in zip(w, signs):
            if bit:
                a = a @ s
        samples.append(a)
    eps = np.ones((m, m), dtype=int)
    for j in range(m):
        eps[j, j ^ 1] = -1
    r = np.zeros((m, m))
    for j, a in enumerate(signs):
        for k, b in enumerate(signs):
            r[j, k] = np.linalg.norm(a @ b - eps[j, k]*b @ a)**2/(4*d)
    E = r.sum()/2
    v = np.vstack(samples)/sqrt(len(words))
    p = v @ v.conj().T
    avg, bit_loss = p.copy(), []
    for j, a in enumerate(signs):
        shifts, phases, err = [], [], []
        for w, y in zip(words, samples):
            flipped = list(w)
            flipped[j] ^= 1
            shifts.append(ranks[tuple(flipped)])
            phases.append((-1)**w[j+1] if j%2 == 0 else 1)
            corr = np.trace(y.conj().T @ a @ y @ a).real/d
            err.append((1-(-1)**w[j ^ 1]*corr)/2)
        bit_loss.append(np.mean(err))
        assert bit_loss[-1] <= r[j].sum()+tol
        idx = (np.array(shifts)[:, None]*d+np.arange(d)).ravel()
        phase = np.repeat(phases, d)
        moved = phase[:, None]*v[idx]
        inter = np.linalg.norm(moved-v @ a)**2/d
        assert inter <= 4*r[j, j+1:].sum()+tol
        avg = (avg+phase[:, None]*avg[np.ix_(idx, idx)]*phase[None, :])/2
    loss = 1-np.linalg.norm(avg)**2/d
    assert loss <= 2*E + tol
    blocks = 2**(m//2)
    assert d >= blocks*(1-2*E)-tol
    assert abs(d-blocks*round(d/blocks)) <= 4*d*E+tol
    x = min(.5, 2*E/m)
    entropy = 0 if x == 0 else -x*log2(x)-(1-x)*log2(1-x)
    assert log2(d) >= (m/2)*(1-entropy)-tol
    return E, loss, np.mean(bit_loss)


def dimensions():
    exact = [np.kron(a,b) for a,b in [(X,I), (Z,I), (I,X), (I,Z)]]
    print("Two proposed qubits. d, perturbation, total defect, projection loss, bit error")
    for angle in (0., .005, .02, .05):
        ops = []
        for s in exact:
            u = unitary(angle*random_h(4))
            ops.append(u @ s @ u.conj().T)
        print("4  %.3f  %.7f  %.7f  %.7f" % (angle, *map(abs, cost(ops))))
    # Exact four-dimensional summands plus one incomplete two-dimensional block.
    for copies in (0, 1, 3):
        d = 4*copies+2
        ops = []
        for s, extra in zip(exact, (X, Z, I, I)):
            a = np.zeros((d, d), dtype=complex)
            a[:-2, :-2] = np.kron(np.eye(copies), s)
            a[-2:, -2:] = extra
            ops.append(a)
        E, loss, bit = cost(ops)
        assert abs(E-2/d) < tol
        print("%d  extra  %.7f  %.7f  %.7f" % (d, E, loss, bit))
    for _ in range(12):
        cost([sign(4) for _ in range(4)])
    print("12 additional unconstrained sign families passed algebraic inequalities")


def singles():
    """Independent ternary enumeration of omit, apply and invert in section 4."""
    exact = [np.kron(a,b) for a,b in [(X,I), (Z,I), (I,X), (I,Z)]]
    d = 4
    print("Single tests. perturbation, mean test error, mean encoded bit error, log2 bound")
    for angle in (0., .01, .03, .1, .5, 1.):
        kicks = [unitary(angle*random_h(d)) @ a for a in exact]
        questions = [(1-angle/3)*exact[j ^ 1] for j in range(4)]
        tests, errors = [], []
        for j, q in enumerate(questions):
            target = [(-1)**(j == k) for k in range(4)]
            tr = lambda x: np.trace(x).real/d
            failures = [(1-s*tr(q @ u @ q @ u.conj().T))/2
                        for u, s in zip(kicks, target)]
            y = q.copy()
            for u, s in reversed(list(zip(kicks, target))):
                y = y/2+s*(u @ y @ u.conj().T+u.conj().T @ y @ u)/4
            err = (1-tr(q @ y))/2
            direct = 0.
            for a in product((0, 1, -1), repeat=4):
                v, prob = np.eye(d), 1.
                for b, u in zip(a, kicks):
                    if b:
                        v = v @ (u if b == 1 else u.conj().T)
                    prob *= .25 if b else .5
                direct += prob*(1-(-1)**abs(a[j])*tr(q @ v @ q @ v.conj().T))/2
            assert abs(direct-err) < tol
            assert err <= sum(failures)-3*(1-tr(q @ q))/2+tol
            errors.append(err)
            tests.extend(failures)
        x = min(.5, max(0., sum(tests)/4))
        bound = 2 if x == 0 else 2*(1+x*log2(x)+(1-x)*log2(1-x))
        print("%.2f  %.7f  %.7f  %.7f" %
              (angle, abs(np.mean(tests)), abs(np.mean(errors)), abs(bound)))


if __name__ == "__main__":
    pairs()
    dimensions()
    singles()
