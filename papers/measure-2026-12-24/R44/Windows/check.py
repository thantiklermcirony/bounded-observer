"""R44 symmetric fields. Numerical checks with Python and NumPy."""
import numpy as np
from math import pi, sqrt

g = 1 / (2 * sqrt(3))
c = 1 / (2 * sqrt(2))
tol = 1e-9


def grid(m, n):
    first = g - 1/32 + np.arange(m)/(16*m)
    second = -g - 1/32 + np.arange(n)/(16*n)
    return [(a, b) for a in first for b in second]


def reduced(a, b):
    return np.array([[0, c, c, 0], [c, -2*a, 0, c],
                     [c, 0, -2*b, -c], [0, c, -c, -2*(a+b)]])


def physical():
    # Four-dimensional hidden state with a coherent two-level reference.
    eye = np.eye(2)
    x = np.array([[0., 1.], [1., 0.]])
    y = np.array([[0., -1j], [1j, 0.]])
    z = np.diag([1., -1.])
    s = np.kron(y, x)
    h = np.array([[1, 1j], [2j, 3], [1+2j, 1], [-1, 2-1j]])
    h = h / np.linalg.norm(h)
    start = np.kron(np.ones((4, 1))/2, h)
    m, n = 2, 3
    fields = grid(m, n)
    qa = np.eye(m) - np.ones((m, m))/m
    qb = np.eye(n) - np.ones((n, n))/n
    for q in [False, True]:
        t = np.kron(eye, y) if q else np.kron(y, eye)
        assert np.allclose(s@t, (-1 if q else 1)*t@s)
        h0 = (np.kron(np.kron(z, eye), s+t) + np.kron(np.kron(eye, z), s-t))/4
        h1 = np.kron(np.kron(x-eye, eye), np.eye(4))
        h2 = np.kron(np.kron(eye, x-eye), np.eye(4))
        e, v = np.linalg.eigh([h0+a*h1+b*h2 for a, b in fields])
        assert np.max(abs(e)) < 1
        coeff = v.conj().transpose(0, 2, 1) @ start
        er, vr = np.linalg.eigh([reduced(a, b) for a, b in fields])
        for time in [0, .1, 1.5, 47, 1800]:
            wave = v @ (np.exp(2j*pi*e*time)[:, :, None] * coeff)
            joint = np.einsum('air,bis->arbs', wave, wave.conj())/(m*n)
            flags = np.trace(joint, axis1=1, axis2=3)
            alert = np.trace(flags @ np.kron(qa, qb)).real
            if q:
                u = np.einsum('bij,bj->bi', vr, np.exp(2j*pi*er*time)*vr[:, 0, :])
                ref = h.T @ h.conj()
                predicted = np.einsum('ab,rs->arbs', u @ u.conj().T/(m*n), ref)
                assert np.max(abs(joint-predicted)) < tol
            else:
                assert abs(alert) < tol
    print('Physical label blocks, complex hidden operators and coherent reference passed.')


def separation(m, n):
    e, v = np.linalg.eigh([reduced(a, b) for a, b in grid(m, n)])
    assert np.max(abs(e)) < 1
    assert np.max(abs(e - g*np.array([-3, -1, 1, 3]))) < 1/8
    p = np.stack([np.sum(v[:, signs, :]**2, axis=1)
                  for signs in ([1, 3], [2, 3])])
    assert np.min(p) > 1/18 and np.max(p) < 17/18
    lines = e.reshape(m, n, 4)
    gaps = []
    for axis, size in enumerate((m, n)):
        rows = np.moveaxis(lines, axis, 1).reshape(-1, 4*size)
        gap = np.min(np.diff(np.sort(rows, axis=1), axis=1))
        assert gap >= 1/(144*size)
        gaps.append(gap)
    print(f'{m} x {n}   min p {np.min(p):.8f}   directional gaps {gaps[0]:.9g} {gaps[1]:.9g}')
    return e, v


def windows(m, n, e, v):
    # Integrate the entire density. No unequal-frequency term is dropped.
    vectors = (v.transpose(0, 2, 1)*v[:, 0, :, None]).reshape(-1, 4)
    gram = vectors @ vectors.T
    diff = np.subtract.outer(e.ravel(), e.ravel())
    width = np.ptp(e)
    pa = np.ones((m, m))/m
    pb = np.ones((n, n))/n
    ready1 = np.kron(pa, np.eye(n))
    ready2 = np.kron(np.eye(m), pb)
    hit = np.kron(np.eye(m)-pa, np.eye(n)-pb)
    for start, length in [(0, .05), (0, 1000), (1700, 4000), (1e4, 1e6)]:
        kernel = np.sinc(length*diff)*np.exp(2j*pi*(start+length/2)*diff)
        rho = (gram*kernel).reshape(m*n, 4, m*n, 4).sum(axis=(1, 3))/(m*n)
        assert abs(np.trace(rho)-1) < tol
        p1, p2, phit = [np.trace(proj @ rho).real for proj in (ready1, ready2, hit)]
        err = (1-phit)/2
        term = 288/(sqrt(3)*length)
        upper = .5/m + .5/n + term
        assert p1 <= 1/m + term + tol and p2 <= 1/n + term + tol
        assert max(p1, p2)-tol <= 2*err <= p1+p2+tol
        assert err <= upper+tol
        if start == 0:
            assert err+tol >= min(.25, 1/(8*width*length))
        print(f'  start {start:g}   L {length:g}   error {err:.9f}   upper {min(.5, upper):.9f}')


if __name__ == '__main__':
    if not __debug__:
        raise RuntimeError('Enable assertions')
    physical()
    for m, n in [(2, 3), (5, 8), (12, 12), (32, 23), (128, 128)]:
        e, v = separation(m, n)
        if m*n <= 144:
            windows(m, n, e, v)
    assert 1/256 + 288/(sqrt(3)*30000) < .0095
    print('All numerical checks passed.')
