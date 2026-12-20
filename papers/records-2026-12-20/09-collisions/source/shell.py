"""Finite reversible collisions and current measurements.

Run in this directory with Python and NumPy. No experimental data.
The ordered particle labels have the same kinetic law. The grid tests
build the indicated joint shell only, not the entire two-body space.
"""
import csv
from math import factorial, log, pi

import numpy as np


def near(x, y, tol=2e-12):
    assert np.allclose(x, y, atol=tol, rtol=0), (x, y)


def charges(p):
    """Rows contain pairs of 3-vectors. H=1+|p|^2/2 and v=p."""
    h = 1 + np.sum(p*p, axis=-1)/2
    return h.sum(axis=1), p.sum(axis=1), (h[..., None]*p).sum(axis=1)


I, X, Z = np.eye(2), np.array([[0., 1.], [1., 0.]]), np.diag([1., -1.])
LEFT = np.array([[2., 0., 0.], [1., 1., 0.]])
RIGHT = np.array([[0., 0., 0.], [1., -1., 0.]])
PRODUCT = np.array([[l, r] for l in LEFT for r in RIGHT])
H, P, J = charges(PRODUCT)


def gate(theta):
    # In product order 00,01,10,11 only 00=A and 11=B mix.
    u = np.cos(theta)*I - 1j*np.sin(theta)*X
    U = np.eye(4, dtype=complex)
    U[np.ix_([0, 3], [0, 3])] = u
    return u, U


def info(prob, derivative):
    active = prob > 0
    assert np.all(derivative[~active] == 0)
    return float(np.sum(derivative[active]**2 / prob[active]))


def qfi(rho, tangent):
    # Symmetric logarithmic derivative in the eigenbasis of a full-rank state.
    weights, basis = np.linalg.eigh(rho)
    assert min(weights) > 0
    L = basis @ (2*(basis.conj().T @ tangent @ basis) /
                 (weights[:, None]+weights[None, :])) @ basis.conj().T
    near((rho @ L + L @ rho)/2, tangent)
    return float(np.trace(rho @ L @ L).real)


def hidden_tick(u, c):
    # At s=0 choose identity or u with equal probability. First retain
    # the choice and then discard it, with no measurement on the channel.
    rho, derivative = I/2, Z/2
    a, b = np.diag([1., 0.]), np.diag([0., 1.])
    control = np.kron(a, I) + np.kron(b, u)
    flagged = control @ np.kron(I/2, rho) @ control.conj().T
    tangent = control @ np.kron(I/2, derivative) @ control.conj().T
    def forget(M):
        return M[:2, :2]+M[2:, 2:]
    known = qfi(flagged, tangent)
    hidden = qfi(forget(flagged), forget(tangent))
    near(known, 1.)
    near(hidden, (1+c)/2)
    # One ancillary qubit interferes the identity with W=u†ZuZ.
    # The + outcome is the same number as the hidden-tick QFI here.
    W = u.conj().T @ Z @ u @ Z
    interference = np.trace(rho @ W).real
    meter = np.kron(a, I) + np.kron(b, W)
    plus = (I+X)/2
    state = meter @ np.kron(plus, rho) @ meter.conj().T
    pplus = np.trace(np.kron(plus, I) @ state).real
    near(interference, c)
    near(pplus, hidden)
    near(known-hidden, np.trace(rho @ (Z-u @ Z @ u.conj().T) @
                              (Z-u @ Z @ u.conj().T)).real/4)
    return dict(QFI_tick_known=known, QFI_tick_hidden=hidden, QFI_tick_lost=known-hidden,
                echo_real=interference, meter_plus=pplus)


def channel_test(rows):
    near(H, [4, 5, 3, 4])
    near(P[[0, 3]], [[2, 0, 0]]*2)
    near(J[[0, 3]], [[6, 0, 0], [4, 0, 0]])
    near(charges(-PRODUCT)[2], -J)
    # beta=log(2), with nonconstant energies and momenta outside the doublet.
    p0 = np.exp(-log(2)*H)
    p0 /= sum(p0)
    near(p0, np.array([2, 1, 4, 2])/9)
    # A separate classical flag, flip/no flip, realizes the same measured
    # channel. It is not a hidden variable posited for the coherent gate.
    controlled = np.kron(np.diag([1, 0]), I) + np.kron(np.diag([0, 1]), X)
    near(controlled @ controlled, np.eye(4))
    for deg in (0, 15, 22.5, 30, 45, 60, 67.5, 75, 90):
        theta = deg*pi/180
        u, U = gate(theta)
        near(U.conj().T @ U, np.eye(4))
        for label in (H, *P.T, p0):
            near(U @ np.diag(label) @ U.conj().T, np.diag(label))
        near(np.abs(U)**2 * p0, (np.abs(U)**2 * p0).T)
        # Physical time reversal exchanges the two total-momentum blocks
        # and complex conjugates. The mirror has the reversed momenta.
        both, reverse = np.kron(I, U), np.kron(X, np.eye(4))
        near(reverse @ both.conj() @ reverse, both.conj().T)
        c, f = np.cos(2*theta), np.sin(theta)**2
        current = 5*I + Z
        defect = current - u.conj().T @ current @ u
        near(defect @ defect, 4*f*I)
        Jout = np.abs(u[:, 0])**2 @ np.array([6., 4.])
        near(Jout, 6 - 2*f)
        for s in (0., log(3)/2, -.4):
            # Conditional Gibbs tilt p_s proportional to exp(s Z).
            p = np.exp(np.array([s, -s]))
            p /= sum(p)
            dp = p*(np.array([1., -1.]) - np.tanh(s))
            rho = u @ np.diag(p) @ u.conj().T
            dpout = u @ np.diag(dp) @ u.conj().T
            pout, dout = np.diag(rho).real, np.diag(dpout).real
            fin, fout = info(p, dp), info(pout, dout)
            near(fin, 1/np.cosh(s)**2)
            near(fout, c*c*fin**2/(1-(c*np.tanh(s))**2))
            # A flagged implementation has identical final label statistics.
            flag = np.array([1-f, f])
            joint = (controlled @ np.kron(flag, p)).reshape(2, 2)
            deriv = (controlled @ np.kron(flag, dp)).reshape(2, 2)
            near(joint.sum(axis=0), pout)
            near(deriv.sum(axis=0), dout)
            fflag = info(joint, deriv)
            near(fflag, fin)
            condvar = (joint*(np.divide(deriv, joint, out=np.zeros_like(joint),
                                       where=joint > 0)-dout/pout)**2).sum()
            near(condvar, fin-fout)
            # Coherent echo must precede irreversible readout.
            echo = u.conj().T @ rho @ u
            decho = u.conj().T @ dpout @ u
            near(echo, np.diag(p))
            fecho = info(np.diag(echo).real, np.diag(decho).real)
            near(fecho, fin)
            lr = np.diag(np.log(p))
            kl = np.trace(np.diag(p) @ (lr-u @ lr @ u.conj().T)).real
            near(kl, 2*s*np.tanh(s)*f)
            rows.append(dict(test="doublet", dimension=2, degrees=deg, tilt=s,
                             Jx_in=6., Jx_out=Jout, mean_sq_jump=4*f, F_in=fin,
                             F_label=fout, F_with_flag=fflag, F_echo=fecho,
                             F_lost=condvar, relative_entropy=kl))
            if s == 0:
                rows[-1].update(hidden_tick(u, c))
    print("Doublet: 9 angles x 3 tilts. At 45 degrees F_label=0, F_echo=F_in.")
    print("At 90 degrees A -> B changes J_x from 6 to 4 and F_label=F_in.")
    print("At zero tilt, hidden identity/gate QFI = ancillary plus probability = cos^2(theta).")


def mesh_rows(rows):
    for n in range(2, 7):
        # The grid is [-n,n]^3 in units 1/n!. On H=4, P=2 e1, all
        # momenta are e1 +/- u with integer k=n! u and k.k=(n!)^2.
        d = factorial(n)
        x = np.arange(-d, d+1, dtype=np.int64)
        klist = []
        for i in x:
            z2 = d*d-i*i-x*x
            z = np.sqrt(np.maximum(z2, 0)).astype(np.int64)
            for j, v in zip(x[z*z == z2], z[z*z == z2]):
                klist.append((i, j, v))
                if v:
                    klist.append((i, j, -v))
        k = np.array(klist)
        N = len(k)
        assert len(np.unique(k, axis=0)) == N
        assert np.all((k*k).sum(axis=1) == d*d)
        assert np.array_equal(3*k.T @ k, N*d*d*np.eye(3, dtype=np.int64))
        u = k/d
        e = np.array([1., 0., 0.])
        h, p, j = charges(np.stack([e+u, e-u], axis=1))
        near(h, 4.)
        near(p, 2*e)
        near(j, 4*e+2*u[:, :1]*u)
        a = np.where(np.all(k == d*e, axis=1))[0].item()
        # A symmetric unitary on the shell. For -P use the same ordering
        # of reversed labels. Reducing integer phases avoids large angles.
        indices = np.arange(N)
        U = np.exp((2j*pi/N)*(np.outer(indices, indices) % N))/np.sqrt(N)
        near(U.T, U)
        near(U.conj().T @ U, np.eye(N))
        T = np.abs(U)**2
        near(T, 1/N)
        near(T.T, T)
        near(T.sum(axis=0), 1.)
        mean = T[:, a] @ j
        cost = T[:, a] @ np.sum((j-j[a])**2, axis=1)
        near(mean, 14*e/3)
        near(cost, 8/3)
        # The diagonal output of this DFT loses every input population
        # tilt. Here the tilt uses the x component of the energy current.
        p0 = np.ones(N)/N
        dp = p0*(j[:, 0]-p0 @ j[:, 0])
        fin, fout = info(p0, dp), info(T @ p0, T @ dp)
        assert fin > 0 and fout < 1.e-24
        rows.append(dict(test="mesh", dimension=N, n=n, denominator=d,
                         Jx_in=j[a, 0], Jx_out=mean[0], mean_sq_jump=cost,
                         F_in=fin, F_label=fout, F_lost=fin-fout))
        print("Mesh n=%d denominator=%d channels=%d E[Jx_out]=%.9f E[|jump|^2]=%.9f"
              % (n, d, N, mean[0], cost))


def trip(factors, perm):
    product = np.array([[1.]])
    for f in factors:
        product = np.kron(product, f)
    shape = (4,)*len(perm)
    states = np.indices(shape).reshape(len(perm), -1)
    columns = np.ravel_multi_index(tuple(states[i] for i in perm), shape)
    return product[:, columns]


def by_cycles(left, right):
    # Tr(T_i^dagger T_j) computed from individual cycles of exchanges.
    f, a = left
    g, b = right
    perm = np.argsort(a)[b]
    unseen = set(range(len(a)))
    scalar = 1.
    while unseen:
        i = min(unseen)
        mat = np.eye(4)
        while i in unseen:
            unseen.remove(i)
            mat = mat @ (f[i].conj().T @ g[i])
            i = perm[i]
        scalar *= np.trace(mat)
    return scalar


def crowds(rows):
    rng = np.random.default_rng(2147)
    vectors = [gate(t)[1] for t in (0., .17, .55, .9)]
    vectors.extend([np.diag([1., .5, 0., .75]), np.kron(I, X), np.kron(Z, I)])
    coeff = np.array([1., -1., 1j, -1j, 1.+1j, -1.+1j])
    for n in range(1, 5):
        inputs = []
        for t in range(len(coeff)):
            factors = [vectors[(t+2*i) % len(vectors)] for i in range(n)]
            inputs.append((factors, rng.permutation(n)))
        inputs[0] = ([gate(pi/4)[1]]*n, np.arange(n))
        inputs[1] = ([vectors[0]]*n, np.roll(np.arange(n), 1))
        direct = np.stack([trip(*it).ravel() for it in inputs])
        gram = np.array([[by_cycles(a, b) for b in inputs] for a in inputs])
        near(gram, direct.conj() @ direct.T, 3.e-10)
        small = np.linalg.eigvalsh(gram)[0]
        assert small >= -1.e-10
        val = np.vdot(coeff, gram @ coeff)
        y = coeff @ direct
        near(val, np.vdot(y, y), 3.e-10)
        assert val.real > 0
        # The nonconstant H on the complete four-state product block.
        # For arbitrary copy number Gibbs weights are monotonically
        # decreasing with total energy. Check several finite examples.
        energies = np.zeros(1)
        weights = np.ones(1)
        for _ in range(n):
            energies = (energies[:, None]+H).ravel()
            weights = np.kron(weights, np.array([2, 1, 4, 2])/9)
        near(weights, 2.**(-energies)/sum(2.**(-energies)))
        assert np.max(np.diff(weights[np.argsort(energies)])) < 1.e-15
        W = direct[0].reshape(4**n, 4**n)
        near(W @ np.diag(weights) @ W.conj().T, np.diag(weights))
        rows.append(dict(test="crowd", dimension=4**n, n=n,
                         min_gram=small, positive_cost=val.real))
        print("Copies %d: mixed trips and exchange cycles give %.8f, Gibbs order passed."
              % (n, val.real))


def run():
    rows = []
    channel_test(rows)
    mesh_rows(rows)
    crowds(rows)
    assert len(rows) == 36
    fields = list(dict.fromkeys(k for row in rows for k in row))
    with open("shell.csv", "w", newline="", encoding="utf-8") as f:
        out = csv.DictWriter(f, fieldnames=fields)
        out.writeheader()
        for row in rows:
            out.writerow({k: (f"{v:.12g}" if abs(v) > 1.e-14 else "0")
                          if isinstance(v, (float, np.floating)) else v
                          for k, v in row.items()})
    print("PASS  27 tilted doublets, 5 Fourier shells and 4 crowd samples.")


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Enable assertions")
    run()
