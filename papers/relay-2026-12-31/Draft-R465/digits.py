"""Synthetic checks for Digits.md. Python 3.11, NumPy, no device queries."""
import os
for key in ("OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS", "OMP_NUM_THREADS"):
    os.environ[key] = "1"

from itertools import product
import numpy as np


tau = 2*np.pi
N, d = 5, 2
p = np.array([1, 0, 1])
v = np.array([(1, 0, 0), (0, 1, 1), (-1, 0, -1), (5, 0, 0),
              (-4, 2, -2), (10, 5, -2), (1, 3, -1)])
x = v @ p
u = np.array([3., 4.])/5
rng = np.random.default_rng(465)
B = rng.normal(size=(len(v), d, d))/np.sum(v*v, axis=1)[:, None, None]
B /= np.linalg.norm(B)
t = np.sum(B**2, axis=(1, 2))
w = np.sum((B @ u)**2, axis=1)
assert 2*np.sqrt(t.sum()) < np.pi  # global spectral upper bound
D = d*(1+len(v))
psi = np.r_[u, np.zeros(D-d)]
vectors = ((4, np.array([-1., 3, -3, 1, 0])),
           (1, np.array([-1., 2, 0, -2, 1])))


def close(a, b):
    np.testing.assert_allclose(a, b, rtol=2e-9, atol=2e-10)


def H(theta):
    """Uniform spatial sector after the gauge change, including edge ports."""
    angles = np.asarray(theta).reshape(-1)
    factor = 1-np.exp(1j*angles[:, None]*x)
    out = np.zeros((len(angles), D, D), complex)
    out[:, d:, :d] = (factor[:, :, None, None]*B).reshape(len(angles), -1, d)
    out[:, :d, d:] = out[:, d:, :d].conj().transpose(0, 2, 1)
    return out


def prop(ham, n):
    vals, vec = np.linalg.eigh(ham)
    return (vec*np.exp(-1j*n*vals)[:, None, :]) @ vec.conj().transpose(0, 2, 1)


def physical_gauge():
    # Construct actual boundary crossings in a finite room. Test both blocks
    # against an arbitrary uniform input, including initial edge amplitudes.
    sites = np.array(list(product(range(N), repeat=3)))
    state = rng.normal(size=D)+1j*rng.normal(size=D)
    state /= np.linalg.norm(state)
    for th in (.1, -1.3, np.pi, tau/64):
        phase = np.exp(1j*th*(sites @ p))
        f = phase[:, None]*state
        result = np.zeros_like(f)
        for j, (step, mat) in enumerate(zip(v, B)):
            edge = slice(d*(j+1), d*(j+2))
            ends = sites+step
            y = np.ravel_multi_index((ends % N).T, (N,)*3)
            twist = np.exp(1j*N*th*((ends//N) @ p))[:, None]
            result[:, edge] = (f[:, :d]-twist*f[y, :d]) @ mat.T
            reverse = f[:, edge] @ mat
            result[:, :d] += reverse
            result[y, :d] -= twist.conj()*reverse
        close(result, phase[:, None]*(H(th)[0] @ state))
    A, C = H([.24, 1.89])
    comm = np.linalg.norm(A@C-C@A, 2)
    assert comm > .01
    print(f"full room boundary and adjoint checks 4, commutator norm {comm:.6f}")


def q(h):
    return np.sum(4*w*np.sin(.5*h*x)**2)/h**2


def R(h):
    return (4*q(h)-q(2*h))/3


def polynomial_check():
    close(R(tau), 0.)
    for k in range(1, 15):
        h = tau/2**k
        z = np.exp(1j*h*x)
        inc = w @ (np.abs(z-1)**6*(4+np.abs(1+z)**2))/(48*h*h)
        close(inc, R(h)-R(2*h))
    print(f"acoustic target {w@(x*x):.10f}, R at k=7 {R(tau/128):.10f}")


def extrapolation():
    # Check the moment cancellation and the coarse-prefix identity, including
    # nonintegral supplied exponents and a signed combination of prefixes.
    K = 9
    prefix = np.array([R(tau/2**k) for k in range(K+1)])
    increments = np.diff(prefix)
    for delta in (1., 2., 4., 4.5, 6., 7.5, 8.25):
        m = max(1, int(np.ceil(delta/2))-1)
        coeff = np.array([1.])
        for q0 in range(2, m+1):
            root = 4.**q0
            coeff = np.convolve(coeff, np.array([-root, 1.])/(1-root))
        close(coeff.sum(), 1.)
        for q0 in range(2, m+1):
            close(np.polynomial.polynomial.polyval(4.**q0, coeff), 0.)
        weights = np.array([sum(coeff[:K-k]) for k in range(K)])
        estimate = coeff @ prefix[K-np.arange(m)]
        close(estimate, increments @ weights)
        if delta > 4:
            assert abs(estimate-w@(x*x)) < abs(prefix[-1]-w@(x*x))
    print("extrapolation roots and prefix checks 7, through delta=8.25")


def digit(scales, K):
    # Integer labels retain distinct nodes even if the physical phases alias.
    nodes = sorted({r*2**(K-k) for k in scales for r in range(5)})
    assert len(nodes) == 2*len(scales)+3
    return np.array(nodes)


def project(state, idx, c, axis):
    # Orthogonal rank-one projection at the selected nodes of one digit.
    src = np.moveaxis(state, axis, 0)
    out = np.zeros_like(src)
    unit = c/np.linalg.norm(c)
    inner = np.tensordot(unit, src[idx], axes=1)
    out[idx] = np.multiply.outer(unit, inner)
    return np.moveaxis(out, 0, axis)


def digit_experiment(K, b, one=False):
    groups = [list(range(k, min(k+b, K+1))) for k in range(1, K+1, b)]
    runs = [[block] for block in groups] if one else [groups]
    answer = 0.
    max_second = 0.
    for blocks in runs:
        nodes = [digit(block, K) for block in blocks]
        shape = tuple(map(len, nodes))
        angles = sum(np.ix_(*nodes)).reshape(-1)*tau/2**K
        hams = H(angles)
        norm = np.sqrt(len(angles))
        max_address = len(angles)
        for n in (None, -2, 1, 4):
            op = hams if n is None else prop(hams, n)
            state = (op @ psi)[:, d:].reshape(*shape, D-d)/norm
            for r in range(b):
                for lam, c in vectors:
                    applied = np.zeros_like(state)
                    rhs = 0.
                    for axis, block in enumerate(blocks):
                        if r >= len(block):
                            continue
                        k = block[r]
                        idx = np.searchsorted(nodes[axis], np.arange(5)*2**(K-k))
                        part = project(state, idx, c, axis)
                        factor = len(nodes[axis])*4**k*lam*(c@c)
                        applied += factor*part
                        mass = np.vdot(part, part).real
                        rhs += 16**k*mass
                        if n is None:
                            z = np.exp(1j*tau*x/2**k)
                            poly = np.polynomial.polynomial.polyval(z, c)
                            close(factor*mass, 4**k*lam*(w @ np.abs(poly)**2))
                    if n is None:
                        answer += np.vdot(state, applied).real/(48*tau**2)
                    else:
                        second = np.vdot(applied, applied).real
                        const = (4/3*max(shape)*lam*(c@c))**2
                        assert second <= const*rhs + 1e-8
                        max_second = max(max_second, second/(48*tau**2)**2)
    close(answer, R(tau/2**K))
    mode = "single" if one else "blocked"
    print(f"{mode:7s} b={b} K={K} peak address {max_address:4d}  "
          f"recovered {answer:.10f}  max scaled tick second moment {max_second:.6f}")


def differences():
    # Actual noncommuting propagators at all offsets of a third difference.
    B1 = np.sqrt(t @ (x**2))
    B2 = np.sqrt(t @ (x**4))
    coeff = np.array([-1., 3, -3, 1])
    trials = 0
    for k in range(1, 13):
        h = tau/2**k
        M = np.sqrt(t @ np.minimum(64., np.abs(h*x)**6))
        for offset in (.033, .154, 1.289):
            ham = H(offset+h*np.arange(4))
            assert np.linalg.norm(np.tensordot(coeff, ham, axes=1), 2) <= M+1e-12
            for n in (-3, 1, 2, 7):
                err = np.linalg.norm(np.tensordot(coeff, prop(ham, n), axes=1), 2)
                degree1 = 12*(n*h*B1)**2
                degree2 = h**3*(27*n*n*B1*B2+9*abs(n)**3*B1**3)
                assert err <= abs(n)*M+min(degree1, degree2)+1e-12
                trials += 1
    print("propagator third differences, both bounds", trials)


def critical_tail():
    # Unit fourth moment on a single remote frequency, including powers of two.
    freq = np.array([sign*(2**r+s) for sign in (-1, 1)
                     for r in range(41) for s in (0, 1)], float)
    h = tau*2.**(-np.arange(1, 65))
    y = np.abs(h[:, None]*freq)
    ratio = (np.minimum(64., y**6)/y**4).sum(axis=0)
    assert np.max(ratio) < 70
    print(f"normalized fourth-moment sum, 64 scales, max {ratio.max():.6f} < 70")


if __name__ == "__main__":
    physical_gauge()
    polynomial_check()
    extrapolation()
    digit_experiment(7, 1, one=True)
    for b in (2, 3, 7):
        digit_experiment(7, b)
    differences()
    critical_tail()
