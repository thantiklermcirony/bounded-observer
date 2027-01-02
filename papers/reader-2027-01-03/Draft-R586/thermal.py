"""Finite switch records. Synthetic double-precision checks, Python 3.11 + NumPy."""
from functools import reduce
from itertools import product
from math import pi
import numpy as np


I = np.eye(2, dtype=complex)
X = np.array([[0, 1], [1, 0]], complex)
Y = np.array([[0, -1j], [1j, 0]], complex)
Z = np.diag([1, -1]).astype(complex)
AXES = dict(zip("IXYZ", (I, X, Y, Z)))


def pauli(word):
    return reduce(np.kron, (AXES[x] for x in word))


def adj(a):
    return a.conj().T


def close(a, b, tol=1e-8):
    assert np.max(np.abs(np.asarray(a) - b)) < tol


def gibbs(e, beta):
    p = np.exp(-beta * (e - e.min()))
    return np.diag(p / p.sum())


def trace_distance(a, b):
    return np.abs(np.linalg.eigvalsh(a - b)).sum() / 2


def records(e, rho, probes, h, k):
    """Generate m, y and T. The first probe is A. All arrays in energy coordinates."""
    phase = np.exp(1j * h * np.outer(np.arange(2*k+1), e))
    a = phase[:, :, None] * probes[0] * phase[:, None, :].conj()
    m = np.einsum("ij,tji->t", rho, a[:k+1])
    last = a[k+1:].transpose(0, 2, 1).reshape(k, -1).T
    y, t = [], []
    for b in probes:
        y.append(np.einsum("ij,tji->t", rho @ b, a))
        t.append(((rho @ b) @ a[1:k+1]).reshape(k, -1) @ last)
    return m, np.array(y), np.array(t)


def trial(e, rho, probes, times):
    """Independently sum the physical branches in Schrodinger order."""
    eye = np.eye(len(e))
    ans = 0j
    for kinds in product("JP", repeat=len(probes)-1):
        for signs in product((-1, 1), repeat=len(kinds)):
            r = rho.copy()
            weight = 1
            for j, (kind, sign) in enumerate(zip(kinds, signs)):
                b = probes[j]
                if kind == "J":
                    op = (eye + sign*b) / 2
                    weight *= sign
                else:
                    op = (eye - 1j*sign*b) / np.sqrt(2)
                    weight *= -1j*sign/2
                u = np.diag(np.exp(-1j*(times[j+1]-times[j])*e))
                r = (u @ op) @ r @ adj(u @ op)
            ans += weight * np.trace(r @ probes[-1])
    return ans


def hankel(y, k):
    ind = np.add.outer(np.arange(k), np.arange(k))
    return np.diff(y)[ind], np.diff(y)[ind+1]


def infer(d, h, data, tol=1e-8):
    """No access to simulated energies, states, vectors or Hamiltonian terms."""
    means, ys, ts = data
    k, m = ts.shape[-1], d*(d-1)
    h0, h1 = hankel(ys[0], k)
    u, s, vh = np.linalg.svd(h0)
    assert k >= m+1 and s[m-1] > tol and s[m] < tol
    mat = (adj(u[:, :m]) @ h1 @ adj(vh[:m])) / s[:m]
    z = np.linalg.eigvals(mat)
    close(np.abs(z), 1)
    ang = np.r_[0., np.angle(z)]
    grid = np.exp(1j * np.outer(np.arange(1, 2*k+1), ang))
    g, f = np.linalg.pinv(grid[:k]), np.linalg.pinv(grid[k:])
    cs = (g @ ys[:, 1:k+1].T).T
    tensors = (g @ ts) @ f.T
    c, t = cs[0], tensors[0]
    lines = range(1, m+1)
    reverse = {i: np.argmin(abs(ang + ang[i])) for i in lines}
    join = {i: frozenset(j for j in lines if abs(t[i, j]) > tol or
                         j == reverse[i]) for i in lines}
    nodes = list(dict.fromkeys(join.values()))
    assert len(nodes) == d and all(len(x) == d-1 for x in nodes)
    idx = {(nodes.index(join[reverse[i]]), nodes.index(join[i])): i for i in lines}
    assert len(idx) == m
    offsets = np.array([0.] + [ang[idx[i, 0]] / h for i in range(1, d)])
    order = np.argsort(offsets)
    e = offsets[order] - offsets.min()
    edges = {(a, b): idx[order[a], order[b]] for a in range(d)
             for b in range(d) if a != b}
    for (a, b), i in edges.items():
        close(e[a] - e[b], ang[i] / h)

    def ratio(a, b, r):
        return t[edges[a, b], edges[b, r]] / c[edges[a, r]]

    aa = np.zeros((d, d), complex)
    for (a, b), i in edges.items():
        aa[a, a] = t[0, i] / c[i]
    for a in range(1, d):
        if d == 2:
            square = 1 - aa[a, a]**2
        else:
            r = next(i for i in range(d) if i not in (0, a))
            square = ratio(a, 0, r) * ratio(0, a, r)
        aa[0, a] = aa[a, 0] = np.sqrt(square.real)
    for a, b in edges:
        if a and b:
            aa[a, b] = ratio(a, b, 0)*aa[a, 0]/aa[b, 0]
    close(aa, adj(aa))
    close(aa @ aa, np.eye(d))
    rb = np.zeros((len(ts), d, d), complex)
    for (a, b), i in edges.items():
        rb[:, b, a] = cs[:, i] / aa[a, b]
        rb[:, a, a] = tensors[:, i, reverse[i]] / abs(aa[a, b])**2
    rho = rb[0] @ aa
    close(adj(rho), rho)
    close(np.trace(rho), 1)
    if np.max(abs(np.diff(means))) < tol:
        close(rho, np.diag(np.diag(rho)))
        for (a, b), i in edges.items():
            assert c[i].real > 0
            close(c[reverse[i]] / c[i], rho[a, a] / rho[b, b])
    probes = [aa] if len(ts) == 1 else [np.linalg.solve(rho, v) for v in rb]
    return e, rho, np.array(probes), s[m-1], np.max(np.abs(np.diff(means)))


def check_three():
    names = "XII YII ZII IXI IYI IZI IIX IIY IIZ XZI YXI ZZI IYZ IXY IZX".split()
    coeff = np.array([-7,-6,7,-3,-4,-5,1,-1,-7,15,10,-1,13,-8,-9])/32
    h0 = sum(c*pauli(w) for c, w in zip(coeff, names))
    e, u = np.linalg.eigh(h0)
    h, k, beta = 1., 192, 0.46
    assert h*np.ptp(e) < pi
    probes = [adj(u) @ pauli(w) @ u for w in names[:9]]
    tau = gibbs(e, beta)
    v = np.arange(1, 9) + 1j*np.arange(8, 0, -1)
    pure = np.outer(v, v.conj()) / np.vdot(v, v)
    # Fix the same physical state if an eigensolver changes basis phases.
    rho = .9*tau + .1*(adj(u) @ pure @ u)
    data = records(e, rho, probes, h, k)
    for j in [0, 3, 8]:
        close(trial(e, rho, [probes[j], probes[0]], [0, 7]), data[1][j, 7])
        close(trial(e, rho, [probes[j], probes[0], probes[0]], [0, 7, k+13]),
              data[2][j, 6, 12])
    eh, rh, bh, s, drift = infer(8, h, data)
    assert drift > 1e-5
    phase = np.r_[1, probes[0][1:, 0] / np.abs(probes[0][1:, 0])]
    change = np.diag(phase)
    close(eh, e-e.min())
    close(rh, adj(change) @ rho @ change)
    close(bh, [adj(change) @ b @ change for b in probes])
    # Regroup all ordered probes by anticommutation without names.
    blocks = {frozenset([i] + [j for j, c in enumerate(bh)
                               if np.linalg.norm(b@c-c@b) > .01])
              for i, b in enumerate(bh)}
    assert blocks == {frozenset(range(j, j+3)) for j in (0, 3, 6)}
    recovered = {}
    for word in product("IXYZ", repeat=3):
        if "".join(word) == "III":
            continue
        p = np.eye(8)
        for i, a in enumerate(word):
            if a != "I":
                p = p @ bh[3*i+"XYZ".index(a)]
        recovered["".join(word)] = np.trace(np.diag(eh) @ p)/8
    for w, c in recovered.items():
        close(c, dict(zip(names, coeff)).get(w, 0))
    print(f"Three qubits | rank 56, sigma_56 {s:.6f}, mean drift {drift:.6f}")
    print("Forward sign/pulse branches, state, nine matrices and 63 coefficients verified")
    print("Recovered blocks 3 x 3 axes | nonzero pair terms",
          " ".join(w for w, c in recovered.items() if abs(c) > 1e-6 and w.count("I")==1))
    # Thermal fixture and complex-conjugate control.
    thermal = records(e, tau, probes[:1], h, k)
    inv = infer(8, h, thermal)
    close(inv[1], gibbs(inv[0], beta))
    conjugate = records(e, tau, [probes[0].conj()], h, k)
    close(thermal[0], conjugate[0])
    close(thermal[1], conjugate[1])
    contrast = abs(thermal[2] - conjugate[2]).max()
    assert contrast > .01
    print(f"Conjugate switch | same m,y, maximum triple contrast {contrast:.6f}")


def check_ceiling():
    h0 = (pauli("XI")+2*pauli("YI")+3*pauli("ZI")+2*pauli("IX")-3*pauli("IY")
          -pauli("IZ")+3*pauli("XZ")+2*pauli("YX")-pauli("ZZ"))/4
    beta, h, k = .5, .3, 96
    e, u = np.linalg.eigh(h0)
    tau = gibbs(e, beta)
    small = records(e, tau, [adj(u) @ pauli("XI") @ u], h, k)
    result = infer(4, h, small)
    close(result[1], tau)
    p0, p1 = (I+Z)/2, (I-Z)/2
    cnot = np.kron(np.kron(I, p0), I) + np.kron(np.kron(I, p1), X)
    hh = cnot @ (np.kron(h0, I) + pauli("IIZ")/2) @ cnot
    rr = cnot @ np.kron(u @ tau @ adj(u), I/2) @ cnot
    close(np.trace(hh @ pauli("XZI")) / 8, .75)
    close(np.trace(hh @ pauli("IZZ")) / 8, .5)
    el, ul = np.linalg.eigh(hh)
    assert np.ptp(el)*h < pi
    rl = adj(ul) @ rr @ ul
    large = records(el, rl, [adj(ul) @ pauli("XII") @ ul], h, k)
    for a, b in zip(small, large):
        close(a, b)
    dist = trace_distance(rl, gibbs(el, beta))
    close(dist, .5*np.tanh(beta/2))
    print(f"False ceiling 4 | apparent rank 12, actual dimension 8, thermal distance {dist:.6f}")


def check_two():
    e = np.array([0., 1.])
    pure = (I+X)/2
    h, k = pi/3, 6
    est = infer(2, h, records(e, pure, [X], h, k))
    close(est[1], pure)
    close(est[2][0], X)
    tau = gibbs(e, np.log(2))
    alias = records(e + np.array([0, 2*pi/h]), tau, [X], h, k)
    for x, y in zip(records(e, tau, [X], h, k), alias):
        close(x, y)
    print("Two levels | pure nonstationary state recovered, alias gap 1 versus 7 verified")


def filter_weights(a, L):
    """Coefficients at Laurent powers -L,...,L for exp(-a arcsin(sin theta))."""
    c = [1., a]
    for m in range(L-1):
        c.append(c[m] * (m*m + a*a) / ((m+1)*(m+2)))
    p = np.zeros(2*L+1, complex)
    power = np.array([1.])
    for j, val in enumerate(c[:L+1]):
        p[L-j:L+j+1] += val*power
        power = np.convolve(power, np.array([-0.5j, 0, 0.5j]))
    return p


def certificate(d, h, omega, beta, k, L, mhat, yhat, eta):
    assert 0 < h*omega < pi/2
    s = np.linalg.svd(hankel(yhat, k)[0], compute_uv=False)[d*(d-1)-1] - 2*k*eta
    if s <= 0:
        return None
    p = filter_weights(beta/h, L)
    C = np.exp(pi*beta/(2*h))
    xi = C * np.sin(h*omega)**(L+1)
    assert abs(p).sum() <= C + 1e-10
    w = np.linspace(-omega, omega, 1025)
    interp = np.exp(1j*h*np.outer(w, np.arange(-L, L+1))) @ p
    assert abs(interp-np.exp(-beta*w)).max() < xi + 1e-12
    dy = np.diff(yhat)
    r = dy[L:L+k].conj() - np.convolve(dy, p[::-1], mode="valid")[:k]
    Q = np.linalg.norm(np.diff(mhat[:k+1])) + 2*np.sqrt(k)*eta
    R = np.linalg.norm(r) + 2*np.sqrt(k)*(1+C)*eta
    off = np.sqrt(k)*Q/s
    amin = max(s/(2*k), (np.sqrt(off**2 + 2*s/k)-off)/2)
    diag = np.sqrt(k)*(R+(1+C)*Q)/(s*amin) + np.sqrt(d)*xi
    return min(1., np.sqrt(d)*np.hypot(off, diag)/2)


def check_bound():
    e, beta, h, k, L = np.array([0., 1.]), np.log(2.), pi/3, 6, 144
    eta = 1e-5
    tau = gibbs(e, beta)
    times = np.arange(k+2*L+1)
    at = X * np.exp(1j*h*times[:, None, None]*(e[:, None]-e))
    for label, rho in (("Gibbs", tau), ("diagonal", tau+.002*Z),
                       ("moving", tau+.001*X+.0003*Y+.002*Z)):
        m = np.einsum("ij,tji->t", rho, at)
        y = np.einsum("ij,tji->t", rho @ X, at)
        mhat = (1-eta/2)*m + eta/2*np.sin(times)
        yhat = (1-eta/2)*y + eta/2*np.exp(1j*times)
        assert abs(mhat-m).max() <= eta and abs(yhat-y).max() <= eta
        bound = certificate(2, h, 1., beta, k, L, mhat, yhat, eta)
        actual = trace_distance(rho, tau)
        assert actual <= bound < .5
        if label == "Gibbs":
            assert bound < .002
        print(f"{label:8} | true distance {actual:.6f}, upper bound {bound:.6f}")
    assert certificate(2, h, 1., beta, k, L, mhat, yhat, .5) is None
    print("Large data error | no rank certificate")

    e = np.array([0., 1., 4., 6.])/6
    a = np.eye(4)-np.ones((4, 4))/2
    beta, h, k, L, eta = .5, 1., 64, 144, 1e-7
    tau = gibbs(e, beta)
    rho = tau + 1e-5*(pauli("XY")+pauli("IZ"))
    times = np.arange(k+2*L+1)
    at = a * np.exp(1j*h*times[:, None, None]*(e[:, None]-e))
    m = np.einsum("ij,tji->t", rho, at[:k+1])
    y = np.einsum("ij,tji->t", rho @ a, at)
    mhat = (1-eta/2)*m + eta/2*np.sin(times[:k+1])
    yhat = (1-eta/2)*y + eta/2*np.exp(1j*times)
    assert abs(mhat-m).max() <= eta and abs(yhat-y).max() <= eta
    bound = certificate(4, h, 1., beta, k, L, mhat, yhat, eta)
    actual = trace_distance(rho, tau)
    assert actual <= bound < .05
    print(f"Four levels | true distance {actual:.6f}, upper bound {bound:.6f}")


if __name__ == "__main__":
    check_three()
    check_ceiling()
    check_two()
    check_bound()
