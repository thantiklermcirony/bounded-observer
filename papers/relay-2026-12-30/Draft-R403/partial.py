"""R403 partial readings. Synthetic matrix checks against the frame formulas.

Python 3 with NumPy. Keep loops.py alongside this file. No external data.
"""
from math import atan2, comb, cos, pi, sin, sqrt, tan

import numpy as np

from loops import I, X, Z, route, spectrum


T = pi / 2
RNG = np.random.default_rng(40320261230)


def near(a, b):
    np.testing.assert_allclose(a, b, rtol=0, atol=2e-9)


def adj(a):
    return a.conj().T


def projector(a, r):
    return (np.eye(len(a)) + r*a)/2


def propagator(h):
    energy, vectors = np.linalg.eigh(h)

    def forward(t):
        assert t >= 0
        return (vectors*np.exp(-1j*t*energy)) @ adj(vectors)

    return forward


def axes(d, alternate):
    # The model's target spectral data specify real coordinates independently
    # of the eigensystem used in the matrix calculation.
    law = spectrum(d, alternate)

    def x(t):
        parts = [sqrt(law[0])] if 0 in law else []
        for k in sorted(law):
            if k > 0:
                c = sqrt(2*law[k])
                parts.extend([c*cos(k*t), c*sin(k*t)])
        assert len(parts) == d+1
        return np.array(parts)

    return x


def read_frame(frame, column, axis, r):
    v, w = frame[column], frame[1-column]
    p = (1+r*(v@axis))/2
    assert p > 1e-11
    return_frame = frame.copy()
    return_frame[column] = r*axis
    return_frame[1-column] = w - (w@axis)*(axis+r*v)/(2*p)
    near(return_frame @ return_frame.T, np.eye(2))
    return p, return_frame


def sequence(h, signs, groups, x, initial, trials):
    # The state array represents a pure state of the system and a three-level
    # reference. Matrix probabilities trace over the untouched reference.
    U = propagator(h)
    p0 = np.eye(len(h), dtype=complex)
    for s, a in zip(signs, initial):
        p0 = projector(s, a) @ p0
    near(p0@p0, p0)
    assert np.trace(p0).real > 0.5
    counts = 0
    for _ in range(trials):
        psi = p0 @ (RNG.normal(size=(len(h), 3)) + 1j*RNG.normal(size=(len(h), 3)))
        psi /= np.linalg.norm(psi)
        elapsed = 0.
        frame = np.array([initial[g[0]]*x(i*T) for i, g in enumerate(groups)])
        previous = 1
        for k in range(28):
            # Include both sequential partial and complete reads and permit
            # adaptive waits dependent on the previous physical answer.
            t = RNG.uniform(.17, 1.4) + (.28 if previous < 0 else 0.)
            psi = U(t) @ psi
            elapsed += t
            # Check the mixed Jordan expectation at distinct probe times.
            s0, s1 = .16, .69
            m = adj(U(s0)) @ signs[groups[0][0]] @ U(s0)
            n = adj(U(s1)) @ signs[groups[1][0]] @ U(s1)
            e = np.vdot(m@psi, n@psi).real
            z, y = x(elapsed+s0), x(elapsed+s1+T)
            v, w = frame
            near(e, (v@z)*(w@y)-(v@y)*(w@z))
            labels = (0, 1) if k % 7 == 6 else (int(RNG.integers(2)),)
            for col in labels:
                # A conserved relative sign converts any member of this group
                # into the representative for the frame calculation.
                g = groups[col]
                j = int(RNG.choice(g))
                ratio = initial[j]*initial[g[0]]
                axis = ratio*x(elapsed+col*T)
                q = np.linalg.norm(projector(signs[j], 1)@psi)**2
                near(q, (1+axis@frame[col])/2)
                previous = 1 if RNG.random() < q else -1
                branch = projector(signs[j], previous) @ psi
                branch_prob = np.linalg.norm(branch)**2
                p, frame = read_frame(frame, col, axis, previous)
                near(p, branch_prob)
                psi = branch/sqrt(branch_prob)
                counts += 1
    return counts


def kraus(U, a, t, end):
    # Actual forward free waits, an unread projective operation and a
    # specified final sign. The two outcomes are summed incoherently.
    assert 0 < t < 2*T
    return [projector(a, end)@U(2*T-t)@projector(a, r)@U(t)
            for r in (-1, 1)]


def interval_check(h, signs, groups, x, sigma, times):
    # Test scalar probabilities on the entire initial sector, with no
    # choice of initial vector or hidden state.
    a, b = [signs[g[0]] for g in groups]
    U = propagator(h)
    p0 = np.eye(len(h), dtype=complex)
    for s in signs:
        p0 = projector(s, 1)@p0
    eigenvalues, eigvec = np.linalg.eigh(p0)
    V = eigvec[:, eigenvalues > .5]
    dim = V.shape[1]
    assert dim > 0
    near(V@adj(V), p0)
    first = [[k@V for k in kraus(U, a, t, -sigma)] for t in times]
    second = [[projector(b, -1)@k for k in kraus(U, a, t, 1)] for t in times]
    x0, y = x(0), x(T)
    reflected = []
    prob = []
    for i, t in enumerate(times):
        z = x(t)
        zperp = z-(x0@z)*x0
        p = np.linalg.norm(zperp)**2/2
        u = zperp/sqrt(2*p)
        reflected.append(y-2*(u@y)*u)
        prob.append(p)
        for k in first[i]:
            near(adj(k)@k, np.eye(dim)*p/2)
    data = np.zeros((len(times), len(times)))
    for i, wi in enumerate(reflected):
        for j, wj in enumerate(reflected):
            expected = prob[i]*prob[j]*(1-wi@wj)/2
            for f in first[i]:
                for g in second[j]:
                    block = g@f
                    effect = adj(block)@block
                    near(effect, np.eye(dim)*expected/4)
                    data[i, j] += np.trace(effect).real/dim
    near(np.diag(data), 0.)
    return np.array(prob), data


def two_qubits():
    a, b = np.kron(Z, I), np.kron(I, Z)
    h = (np.kron(X, I)+np.kron(Z, X))/sqrt(2)
    return h, a, b


def finite_tables():
    h, a, b = two_qubits()
    for m in (3, 7):
        phi = np.linspace(-pi/3, pi/3, m)
        times = [atan2(sqrt(2), tan(angle)) for angle in phi]
        p, table = interval_check(h, [a, b], [[0], [1]], axes(2, False), 1, times)
        near(p, 2*(np.cos(phi)/(1+np.cos(phi)**2))**2)
        near(table, np.outer(p, p)*np.sin(phi[:, None]-phi[None, :])**2)
        Q = table/p[:, None]
        off = Q[~np.eye(m, dtype=bool)].min()
        if m == 3:
            near(off, .24)
            assert m > comb(2, 1)
        else:
            near(off, .32*sin(pi/9)**2)
            delta = .0003
            assert off > .0374 > .03435 > 2*sqrt(delta)-delta
            assert m > comb(4, 2)
        print(f"{m} settings, minimum prefix probability {p.min():.6f}, "
              f"minimum off-diagonal conditional probability {off:.8f}")


def repeated_pairs(m=6):
    h, a, b = two_qubits()
    U = propagator(h)
    effects = {(k, end): kraus(U, a, t, end) for k, t in enumerate((pi/2, pi/4))
               for end in (-1, 1)}
    rho0 = projector(a, 1)@projector(b, 1)
    near(np.trace(rho0), 1.)

    def act(rho, program):
        for step, setting in enumerate(program):
            end = -1 if step % 2 == 0 else 1
            rho = sum(k@rho@adj(k) for k in effects[setting, end])
        return rho

    p = np.zeros((m, m))
    angle = atan2(sqrt(2), 1.)
    for i in range(m):
        first = [0, 1]*i+[0, 0]*(m-1-i)
        rho = act(rho0, first)
        for j in range(m):
            second = [1, 0]*j+[0, 0]*(m-1-j)
            final = act(rho, second)
            scale = (3/16)**(i+j)*(1/4)**(2*m-2-i-j)
            near(np.trace(final), scale)
            p[i, j] = np.trace(projector(b, -1)@final).real
            # Normalize before comparing even the rarest branches.
            near(p[i, j]/scale, sin((i-j)*angle)**2)
    assert p[~np.eye(m, dtype=bool)].min() > 1e-10
    print(f"Two fixed unread times, {m*m} repeated programs, "
          f"{4*(m-1)} required endpoint flips per program.")


if __name__ == "__main__":
    models = [(d, False) for d in range(2, 8)] + [(3, True), (4, True)]
    read_count = 0
    interval_count = 0
    for d, alternate in models:
        h, signs, left, right, _ = route(d, 2, alternate=alternate, mix=True)
        x = axes(d, alternate)
        initial = RNG.choice((-1, 1), size=len(signs))
        read_count += sequence(h, signs, [left, right], x, initial, trials=4)
        settings = np.array([.22, .57, 1., 1.21, 1.76])*T
        _, table = interval_check(h, signs, [left, right], x, (-1)**d, settings)
        interval_count += table.size
    print(f"{len(models)} models, d=2..7, including two nonuniform spectra.")
    print(f"{read_count} conditioned read updates and {interval_count} "
          "two-interval operator checks passed.")
    finite_tables()
    repeated_pairs()
