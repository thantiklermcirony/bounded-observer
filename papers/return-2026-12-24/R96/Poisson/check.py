"""R96. Synthetic compound-Poisson records. Python + NumPy only."""
from itertools import combinations, product
from math import pi, sqrt
from fractions import Fraction as Q
import numpy as np
from numpy.polynomial.polynomial import polyval, polyder, polyroots

if not __debug__:
    raise RuntimeError("Assertions required")

angles = 2*pi*np.arange(9)/9
w = np.exp(1j*angles)
view = np.column_stack([np.cos(angles), np.sin(angles), np.zeros(9)])
pol = np.column_stack([-1j*np.sin(angles), 1j*np.cos(angles), -np.ones(9)])
pairs = [(i, j) for block in ((0, 1, 2), (3, 4), (5, 6), (7, 8))
         for i, j in combinations(block, 2)]
steps = (.42, .42*sqrt(2))


def close(a, b, tol=1.e-10):
    np.testing.assert_allclose(a, b, atol=tol, rtol=tol)


def event(E, d1, d2, m=.25):
    a, b = [np.asarray(d)/np.linalg.norm(d) for d in (d1, d2)]
    F = ((1-m*m)/2-E)/(1-E*(1-a@b))
    assert min(E, F, 1-E-F) > 0 and abs(np.cross(a, b)[2]*a[2]*b[2]) > .001
    ps = np.array([E*a, F*b, -E*a-F*b])
    close((1-E-F)**2-ps[2]@ps[2], m*m)
    # R95's Y(w)/w, calculated from the physical products.
    Z = 2*np.sum((pol@ps.T)**2/(np.array([E, F, 1-E-F])-view@ps.T), axis=1)
    return np.column_stack([Z.real, Z.imag]).ravel(), np.sort([E, F])


def invert(x):
    z = x[::2]+1j*x[1::2]
    matrix = np.column_stack([w[:, None]**np.arange(5), -z[:, None]*w[:, None]**np.arange(4)])
    sol = np.linalg.solve(matrix, z*w**4)
    p, q = sol[:5], np.r_[sol[5:], 1.]
    gain = -p[-1]/2
    assert gain.real > 0 and abs(gain.imag) < 1.e-6
    roots = polyroots(q)
    loss, i, j = min((abs(roots[i]*roots[j].conjugate()-1), i, j)
                     for i, j in combinations(range(4), 2))
    assert loss < 1.e-6
    energies, directions = [], []
    for b in np.delete(roots, [i, j]):
        a = 1/b.conjugate()
        residue = b*polyval(b, p)/(gain*polyval(b, polyder(q)))
        E = -(1+abs(a)**2)*residue/(8*b*(b-a))
        assert E.real > 0 and abs(E.imag) < 1.e-6
        energies.append(E.real)
        directions.append(np.array([2*a.real, 2*a.imag, 1-abs(a)**2])/(1+abs(a)**2))
    recoil = np.array(energies)@np.array(directions)
    mass = sqrt((1-sum(energies))**2-recoil@recoil)
    return np.r_[gain.real, np.sort(energies), mass]


def noise(t):
    # A rank-two correlated Gaussian, a shared Cauchy draw within each station,
    # and an independent two-point offset per station. Means need not exist.
    a, b = t[:, ::2], t[:, 1::2]
    gauss = -.006*((a.sum(1)+.4*b.sum(1))**2+((a-b)@np.cos(angles))**2)
    cauchy = -.04*np.abs(a+.7*b).sum(1)
    jumps = np.prod(.75+.25*np.exp(.38j*(a-b)), axis=1)
    return np.exp(gauss+cauchy+5.1j*(a+b).sum(1))*jumps


def observed(t, x, mass):
    return noise(t)*np.exp((np.exp(1j*(t@x.T))-1)@mass)


def stencil():
    st, coeff = [], []
    basis = np.eye(18)
    for s, r in pairs:
        for i, j, a, b in product((2*s, 2*s+1), (2*r, 2*r+1), steps, steps):
            for u, v in product((-1, 0, 1), repeat=2):
                st.append(a*u*basis[i]+b*v*basis[j])
                coeff.append((1 if u else -2)*(1 if v else -2))
    points, indices = np.unique(st, axis=0, return_inverse=True)
    c = np.bincount(indices.ravel(), weights=coeff)
    assert c.sum() == 0
    return points, c


shifts, coefficients = stencil()


def transform(t, x, mass):
    # Only observed characteristic values in this computation.
    phi = observed((t[:, None, :]+shifts).reshape(-1, 18), x, mass)
    assert abs(phi).min() > 1.e-8
    logs = np.log(phi).reshape(len(t), -1)@coefficients
    # Chosen synthetic cases have |Im true transform| < pi, verified below.
    return logs.real+1j*np.angle(np.exp(1j*logs.imag))


def weight(x):
    scores = sum(np.sin(a*x/2)**2 for a in steps)
    scores = scores[:, ::2]+scores[:, 1::2]
    return 16*sum(scores[:, i]*scores[:, j] for i, j in pairs)


def atomic():
    events = [event(.25, [4, 0, 3], [0, 4, -3]),
              event(.235, [1, 4, -2], [3, -1, 2]),
              event(.30, [2, -2, 1], [-1, -2, -3])]
    gains = np.array([.93, 1.15, .81])
    masses = np.array([.18, .23, .16])
    points = np.array([g*e[0] for g, e in zip(gains, events)])
    expected = np.array([np.r_[g, e[1], .25] for g, e in zip(gains, events)])
    assert masses@weight(points) < pi
    # The example assumes three distinct atoms and an alias-free range.
    alpha = np.eye(18)[1]*1.6
    beta = .5
    assert abs(points@alpha).max() < pi and beta*abs(points).max() < pi
    base = np.arange(6)[:, None]*alpha
    query = (base[:3, None, :]+beta*np.eye(18)[None, :, :]).reshape(-1, 18)
    t = np.vstack([base, query])
    values = transform(t, points, masses)
    close(values, np.exp(1j*(t@points.T))@(weight(points)*masses))
    recurrence = np.linalg.solve(np.array([values[j:j+3] for j in range(3)]), -values[3:6])
    nodes = polyroots(np.r_[recurrence, 1.])
    vand = nodes[None, :]**np.arange(3)[:, None]
    weights = np.linalg.solve(vand, values[:3])
    coordinates = np.linalg.solve(vand, values[6:].reshape(3, 18))/weights[:, None]
    close(abs(coordinates), 1, 2.e-8)
    inferred = np.angle(coordinates)/beta
    rates = weights.real/weight(inferred)
    order = np.argsort(inferred@alpha)
    truth = np.argsort(points@alpha)
    close(inferred[order], points[truth], 2.e-8)
    close(rates[order], masses[truth], 2.e-8)
    physical = np.array([invert(x) for x in inferred])
    close(physical[order], expected[truth], 1.e-6)
    print('PASS 60 transformed queries, three-atom inversion, relative rates and nine-site ring')
    print('rate per gate, common gain, lower and higher photon fractions, daughter fraction')
    for j in order:
        print(' '.join(f'{v:.7f}' for v in np.r_[rates[j], physical[j]]))
    print(f'total event rate per gate {sum(rates):.7f}')


def continuous(n):
    # Independent reference uniforms on theta,x. The two joint laws perturb
    # these with opposite signs, correlating gain with energy.
    q, wq = np.polynomial.legendre.leggauss(n)
    gain = 1+q
    P = (15*q*q-6*q-3)/10
    E = .23+.03*q
    vec = np.array([event(e, [4, 0, 3], [0, 4, -3])[0] for e in E])
    points = (vec[:, None, :]*gain[None, :, None]).reshape(-1, 18)
    masses = np.outer(wq, wq)/4
    pert = np.outer(q, P)/2
    assert abs(pert).max() < 1
    plus, minus = (masses*(1+pert)).ravel(), (masses*(1-pert)).ravel()
    close(plus.sum(), 1.)
    close(minus.sum(), 1.)
    close((plus-minus)@points, 0.)
    close((points.T*(plus-minus))@points, 0.)
    energy = np.repeat(E, n)
    close((plus-minus)@energy, .002)
    rate = .12
    obs = []
    for law in (plus, minus):
        F = transform(np.zeros((1, 18)), points, law*rate)[0]
        close(F, rate*(weight(points)@law))
        obs.append(F.real)
    return np.array(obs)


def coverage():
    assert len(pairs) == 6
    for occupied in combinations(range(9), 5):
        assert any(i in occupied and j in occupied for i, j in pairs)
    # Algebraic moment collision for a continuous gain distribution.
    def moment(k):
        return Q(0) if k%2 else Q(1, k+1)
    def product_moment(k):
        return (15*moment(k+2)-6*moment(k+1)-3*moment(k))/10
    assert product_moment(0) == Q(1, 5)
    assert product_moment(0)+product_moment(1) == 0
    assert product_moment(0)+2*product_moment(1)+product_moment(2) == 0
    print('PASS all 126 five-station supports and exact continuous moment identities')


if __name__ == '__main__':
    coverage()
    atomic()
    vals = continuous(24)
    close(vals, continuous(32), 1.e-10)
    assert abs(vals[0]-vals[1]) > 1.e-6
    print('PASS same signal mean and full covariance, lower photon means 0.231 and 0.229')
    print('isolated weighted integrals at zero', ' '.join(f'{v:.9f}' for v in vals))
