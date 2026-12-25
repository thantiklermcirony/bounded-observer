"""R167. Synthetic checks only. Run python -B records.py with assertions active."""

from fractions import Fraction as F
from itertools import product
from math import comb, cos, log, pi, sqrt

import numpy as np

assert __debug__, "Replay needs assertions."
I = np.eye(2)
X = np.array([[0, 1], [1, 0]])
Y = np.array([[0, -1j], [1j, 0]])
Z = np.diag([1, -1])
kron = np.kron
TOL = 2e-11


def adj(a):
    return a.conj().T


def close(a, b):
    np.testing.assert_allclose(a, b, rtol=0, atol=TOL)


def deficit(a):
    p = (1+a)/2
    return log(2) + sum(x*log(x) for x in (p, 1-p) if x)


def copy_tests():
    # Pair each word y with its complement. Each pair holds one memory label.
    count = 0
    for n in range(2, 11):
        total = 2**n
        for ratio in [F(1), F(2, 3), F(1, 3), F(1, 10), F(0)]:
            weights = [ratio ** min(y.bit_count(), n-y.bit_count()) for y in range(total)]
            norm = sum(weights)
            target = [q/norm for q in weights]
            incoming = []
            joint = [[F(0)] * total for _ in range(2)]
            for a in range(total//2):
                b = total-1-a
                mass = target[a] + target[b]
                incoming.append(mass)
                if a.bit_count() == b.bit_count():
                    for x, y in product(range(2), (a, b)):
                        joint[x][y] = mass/4  # squared overlap in the tie basis
                else:
                    y0, y1 = sorted((a, b), key=int.bit_count)
                    joint[0][y0] = joint[1][y1] = mass/2
            assert sum(incoming) == 1
            assert [joint[0][y]+joint[1][y] for y in range(total)] == target
            expected = sum(p * min(y.bit_count(), n-y.bit_count())
                           for y, p in enumerate(target)) / n
            for x in (0, 1):
                for j in range(n):
                    assert 2 * sum(p for y, p in enumerate(joint[x])
                                   if ((y >> j) & 1) != x) == expected
            if ratio == 1:
                assert expected == F(1, 2)-F(comb(n-1, (n-1)//2), total)
            budget = sum(float(p)*log(float(p*total/2)) for p in incoming if p)
            objective = sum(float(p)*log(float(p*total)) for p in target if p)
            close(budget, objective)
            if ratio:
                close(budget, log(float(total/norm)) + n*float(expected)*log(float(ratio)))
            if n == 3 and ratio == F(1, 3):
                assert expected == F(1, 6)
                print("Three reports: error 1/6 each, preparation %.9f nats." % budget)
            count += 1
    print("Complement pairs:", count, "exact distributions and conditional errors.")

    # Equal biased factors, sorting in excitation sectors.
    count = 0
    for n in range(2, 10):
        for q in [F(1, 5), F(1, 3), F(2, 3)]:
            optimum = 1-q
            for k in range(n+1):
                a = q**k * (1-q)**(n-k)
                spectrum = [-a]*comb(n-1, k) + [a]*(comb(n-1, k-1) if k else 0)
                assert len(spectrum) == comb(n, k)
                optimum += sum(spectrum) * F(k, n)
            assert 1-optimum == F(2*(n-1), n)*q*(1-q)
            count += 1
    print("Equal biased records:", count, "exact shell optima.")


def swap(d):
    return np.eye(d*d).reshape(d, d, d, d).transpose(1, 0, 2, 3).reshape(d*d, d*d)


def controlled_swap(d, other=1):
    f = kron(np.eye(other), swap(d))
    # Order is meter, retained spectators, compared pair.
    return kron((I+X)/2, np.eye(len(f))) + kron((I-X)/2, f)


def remove_last(a, d):
    m = len(a)//d
    return np.trace(a.reshape(m, d, m, d), axis1=1, axis2=3)


def apply(u, state):
    return u @ state @ adj(u)


def score(state):
    return np.trace(kron(Z, np.eye(len(state)//2)) @ state).real


def cycle_tests():
    rho = (I+0.4*Y+0.3*X-0.5*Z)/2
    u = (I+1j*X)/sqrt(2)
    v = (3*I-4j*Z)/5
    w = adj(v) @ u
    gate = controlled_swap(2)
    conditional = controlled_swap(2, other=2)
    n_checks = 0
    for a in [0, 0.25, 0.7, 1]:
        meter = (I+a*Z)/2
        state1 = kron(meter, rho)
        for j in range(1, 5):
            if j > 1:
                state1 = remove_last(apply(gate, kron(state1, rho)), 2)
            left = np.linalg.matrix_power(rho, j)
            close(score(state1), a*np.trace(left).real)
            state2 = kron(state1, rho)
            for k in range(1, 5):
                if k > 1:
                    state2 = remove_last(apply(conditional, kron(state2, rho)), 2)
                right = np.linalg.matrix_power(rho, k)
                result = apply(gate, apply(kron(I, kron(u, v)), apply(gate, state2)))
                z = np.trace(left @ w)*np.trace(right @ w).conjugate()
                close(score(result), a*z.real)
                n_checks += 1
    print("One coherent meter:", n_checks, "two-chain scores and 16 moments.")

    # X, Z, X on a qubit initially in the upper state of Z.
    s0 = (I+Z)/2
    signed = s0
    coherent = kron(s0, s0)
    for op in (X, Z, X):
        signed = (op @ signed + signed @ op)/2
        gate = kron((I+X)/2, I) + kron((I-X)/2, op)
        coherent = apply(gate, coherent)
    close(np.trace(signed), 0)
    close(score(coherent), -1)
    print("Three arbitrary tests X,Z,X: signed 0, coherent -1.")


def orientation_tests():
    t, a = 0.8, 0.5
    zz = kron(Z, Z)
    r = kron(Z, I)+2*kron(I, Z)
    w = np.diag(np.exp(-1j*pi*np.diag(r)/6))
    gate = controlled_swap(4)
    drive = kron(I, kron(w, np.eye(4)))
    for s in (1, -1):
        rho = (np.eye(4)-s*t*zz)/4
        seed = kron((I+a*Z)/2, kron(rho, rho))
        # Reference is I/2 on meter, rho on each of the two pairs.
        ref = kron(I/2, kron(rho, rho))
        close(apply(gate, ref), ref)
        close(apply(drive, ref), ref)
        read = apply(gate, apply(drive, apply(gate, seed)))
        close(score(read), 3*a*(1+s*t)**2/16)
        print("Orientation sign %+d: meter mean %.5f." % (s, score(read)))
    for n in (4, 8, 16, 64):
        v = 0.25
        strength = 1/sqrt(n*v)
        close(1/(n*strength**2), v)
        assert n*deficit(strength) > 1/(2*v)
    print("At fixed variance 1/4: four fresh-meter prices above 2 nats.")


def gate_tests():
    trials = 0
    for m in range(1, 17):
        # The two boundary states do not move.
        v = np.eye(2*m)
        for j in range(1, m):
            v[[j, m+j-1]] = v[[m+j-1, j]]
        q = np.diag([*range(m), *range(1, m+1)])
        close(v @ q, q @ v)
        close(v @ v.T, np.eye(2*m))
        b = np.arange(m)
        x = sqrt(2/(m+1))*np.sin(pi*(b+1)/(m+1))
        rho = np.outer(x, x) * ((b[:, None]-b[None, :]) % 2 == 0)
        close(np.trace(rho), 1)
        lo, hi = v[m:, :m], v[:m, m:]
        adjacent = lo+hi
        top = cos(pi/(m+1))**2
        close(np.linalg.norm(adjacent, 2)**2 / 4, top)
        close(np.trace(adjacent @ rho @ adjacent.T)/4, top)
        diagonal = np.diag(np.diag(rho))
        assert np.trace(adjacent @ diagonal @ adjacent.T)/4 <= .5 + TOL
        # Purified system states with varying populations, overlaps and phases.
        for p, z in product(np.linspace(0, 1, 9), (0, 0.6, 0.6j, -1)):
            psi = np.array([sqrt(p), 0, sqrt(1-p)*z, sqrt(1-p)*sqrt(1-abs(z)**2)])
            phi = kron(X, I) @ psi
            # Contract the physical gate between the joint input and ideal target.
            d = np.einsum('ar,axby,br->xy', phi.conj().reshape(2, 2),
                          v.reshape(2, m, 2, m), psi.reshape(2, 2))
            fidelity = np.trace(d @ rho @ adj(d)).real
            assert top-TOL <= fidelity <= 1+TOL
            if p == .5 and z == 0:
                close(fidelity, top)
            trials += 1
    print("Conserving flips: 16 ladder lengths and", trials, "purified inputs.")
    print("Six-level run: optimal squared fidelity %.9f." % cos(pi/7)**2)


def probe_gap():
    basis = (X, Y, Z)
    targets = [(I + 1j*a)/sqrt(2) for a in (X, Z)]
    walk = np.zeros((3, 3))
    for j, a in enumerate(basis):
        out = a/2 + sum(apply(b, a)+apply(adj(b), a) for b in targets)/8
        walk[:, j] = [(np.trace(p @ out)/2).real for p in basis]
    close(walk, np.diag([.75, .5, .75]))
    gap = 1-np.linalg.eigvalsh(walk).max()
    t4 = 1+np.trace(np.linalg.matrix_power(walk, 4))
    assert t4 < 2 and gap >= 1-(t4-1)**.25
    errors = [1-abs(np.trace(adj(b) @ u)/2)**2
              for b, u in zip(targets, (I, targets[1]))]
    close(errors, [0.5, 0])
    close(sum(errors)/2, 4*gap*.25)
    print("Target probe walk: gap %.2f, controller bound attained." % gap)


if __name__ == "__main__":
    copy_tests()
    cycle_tests()
    orientation_tests()
    gate_tests()
    probe_gap()
    print("PASS. All examples are synthetic.")
