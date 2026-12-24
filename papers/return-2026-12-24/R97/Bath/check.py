"""R97. Two absorbing ports, two finite reference bits. NumPy + SymPy offline."""
from itertools import product
from math import sqrt
import numpy as np
import sympy as sp

if not __debug__:
    raise RuntimeError('Run without -O')

R = sp.Rational
# Entries are the rates to sink 0, sink 1, up, down, pure dephasing,
# squared detuning, squared coupling, in units of the reference decay rate.
PAR = (R(2, 3), R(5, 4), R(1, 7), R(2, 9), R(3, 10), R(16, 25), R(1, 1600))
D = sp.Matrix([[R(9, 10), R(1, 20)], [R(1, 10), R(19, 20)]])
REAL = (1672, 1648, 1656, 1632)
COMPLEX = (2172, 2064, 2148, 2040)


def close(a, b, tol=3.e-11):
    np.testing.assert_allclose(np.asarray(a, float), np.asarray(b, float), atol=tol, rtol=tol)


def gamma(par):
    a, b, u, d, phi = par[:5]
    return (a+b+u+d)/2+phi


def slope(par, z):
    h = gamma(par)+z
    return 2*par[6]*h/(h*h+par[5])


def observed(par, x, z, detector=D, override=None):
    a, b, u, d = par[:4]
    k = x*slope(par, z) if override is None else override
    m = sp.Matrix([[a+u+k+z, -d-k], [-u-k, b+d+k+z]])
    return detector*sp.diag(a, b)*m.inv()


def invert_slope(den):
    f0, f1, f2 = den
    p = f1-f0
    h = f2-2*f1+f0
    assert h >= 0 and f0 > h
    if h == 0:
        assert p > 0
        H = f0/p
    else:
        c = 2*p+5*h
        H = (sp.sqrt(c**2+16*h*(f0-h))-c)/(4*h)
    A = p+h*(H+2)/2
    B = h*H*(H+1)*(H+2)/2
    assert A > 0
    return H, A, B


def fit(data, xs):
    # Only the first two strengths are used in learning the inverse.
    x0, x1 = xs[:2]
    offset, grad = {}, {}
    for z in range(3):
        A = data[x0, z].inv()
        grad[z] = (data[x1, z].inv()-A)/(x1-x0)
        offset[z] = A-x0*grad[z]
    product_matrix = (offset[1]-offset[0]).inv()
    a, b = [sum(product_matrix[:, i]) for i in (0, 1)]
    detector = product_matrix*sp.diag(1/a, 1/b)
    assert a > 0 and b > 0 and min(detector) >= 0 and detector.det() != 0
    assert offset[2]-offset[0] == 2*(offset[1]-offset[0])
    m0 = offset[0]*product_matrix
    u, d = -m0[1, 0], -m0[0, 1]
    den = []
    for z in range(3):
        m = grad[z]*product_matrix
        assert m[0, 0] > 0 and m == m[0, 0]*sp.Matrix([[1, -1], [-1, 1]])
        den.append(1/m[0, 0])
    H, A, B = invert_slope(den)
    par = (a, b, u, d, H-(a+b+u+d)/2, B/A, 1/(2*A))
    assert min(par) >= 0
    # Verify all entries, including held-out B and AB sectors.
    assert all(data[x, z] == observed(par, x, z, detector) for x, z in data)
    return par, detector


def cross(f):
    g, a, b, ab = f
    return (g-a)*(b-ab)/((g-b)*(a-ab))


def exact():
    count = 0
    for xs in [REAL, COMPLEX]:
        ratio = R(xs[0]-xs[1], xs[0]-xs[2])
        for par in [PAR, (1, 1, 0, 0, 0, 0, R(1, 400)), (1, 2, 3, 1, 0, 1, R(1, 800)),
                    (1, 2, 4, 1, R(1, 10), 5, R(1, 500)), (2, 1, 0, 0, 2, 9, R(1, 50))]:
            par = tuple(map(R, par))
            for detector in [D, sp.eye(2), sp.Matrix([[R(1, 5), R(2, 3)], [R(4, 5), R(1, 3)]])]:
                tab = {(x, z): observed(par, x, z, detector) for x, z in product(xs, range(3))}
                assert fit(tab, xs) == (par, detector)
                p = [tab[x, 0][1, 0] for x in xs]
                if par[2] == par[1]+par[3]:
                    assert len(set(p)) == 1
                else:
                    assert cross(p) == ratio**2
                prep = sp.Matrix([[4, 1], [1, 4]])/5
                qi = []
                for x in xs:
                    Y = tab[x, 0]*prep
                    q = Y[1, 1]-Y[1, 0]
                    assert q == Y.det() != 0
                    qi.append(1/q)
                assert (qi[0]-qi[1])/(qi[0]-qi[2]) == ratio
                assert qi[0]+qi[3] == qi[1]+qi[2]
                count += 1
    print('PASS', count, 'exact self-calibrations, held-out sectors, signed contrast and blind cases')
    print('recaptured rates alpha beta u d phi, squared detuning, squared coupling')
    print(*PAR)


def direct(x, multiplier=1.):
    """Integrate the active 8-state Lindblad dynamics to a latched classical output.
    The two reference bits start at 1. Only the active space appears in the
    transient generator because the sink space cannot return population.
    """
    a, b, u, d, phi, delta2, g2 = map(float, PAR)
    I = np.eye(2)
    lower = np.array([[0., 1.], [0., 0.]])
    Z = np.diag([1., -1.])
    n = 8
    lift = lambda A, B=I, C=I: np.kron(A, np.kron(B, C))
    H = lift(np.array([[0., sqrt(g2*x)], [sqrt(g2*x), sqrt(delta2)]]))
    jumps = [sqrt(u)*lift(lower.T), sqrt(d)*lift(lower), sqrt(phi/2)*lift(Z)]
    ref_action = np.diag([1., multiplier])
    jumps += [lift(ref_action, lower), lift(ref_action, I, lower)]
    loss = lift(np.diag([a, b]))
    # Column-vectorized density matrix. The active generator loses trace at the
    # two latching ports. The lost probability is assigned to the same bit record.
    gen = -1j*(np.kron(np.eye(n), H)-np.kron(H.T, np.eye(n)))
    for jump in jumps:
        gen += np.kron(jump.conj(), jump)
        loss += jump.T@jump
    gen -= (np.kron(np.eye(n), loss)+np.kron(loss.T, np.eye(n)))/2
    init = np.zeros((n*n, 2))
    init[3*(n+1), 0] = 1
    init[7*(n+1), 1] = 1
    integrated = np.linalg.solve(-gen, init)
    diag = integrated[::n+1]
    assert abs(diag.imag).max() < 1.e-12
    joint = diag.real.reshape(2, 2, 2, 2)*np.array([a, b])[:, None, None, None]
    assert joint.min() >= 0
    close(joint.sum((0, 1, 2)), np.ones(2))
    close(joint[:, 0, 1], joint[:, 1, 0])
    return [joint.sum((1, 2)), joint[:, 1].sum(1), joint[:, 1, 1]]


def numeric():
    print('port 1, live reference, joint port 1 and live reference (true empty launches)')
    for x in REAL+COMPLEX:
        tab = direct(x)
        for z in range(3):
            close(tab[z], observed(PAR, x, z, sp.eye(2)))
            close(np.linalg.inv(tab[z]).sum(0), [1+z/PAR[0], 1+z/PAR[1]])
        p, z, c = tab[0][1, 0], tab[1][:, 0].sum(), tab[1][1, 0]
        a, b = map(float, PAR[:2])
        close((1+1/a)*z+(1/b-1/a)*c, 1)
        print(f'{x}: {p:.9f} {z:.9f} {c:.9f}')
    print('PASS 8 active Lindblad solves, 3 joint matrices each, 2 initial states')
    # References relaxing twice as fast in amplitude on the occupied port.
    tabs = [direct(x, 2.) for x in REAL]
    tab = tabs[0]
    residual = np.linalg.inv(tab[2])-2*np.linalg.inv(tab[1])+np.linalg.inv(tab[0])
    close(residual.sum(0), np.zeros(2))
    G, A, B, AB = [np.linalg.inv(t[0]) for t in tabs]
    defect = np.linalg.norm(G+AB-A-B, np.inf)
    assert defect > 1.e-5
    print(f'conditional references pass column sums, fail affine rectangle by {defect:.9f}')


def ambiguity():
    A = sp.Matrix([[3, -1], [-1, 2]])
    K = sp.diag(2, 1)
    P = sp.Matrix([[4, 1], [1, 4]])/5
    Q = sp.Matrix([[9, 1], [1, 9]])/10
    P2 = Q.inv()*P
    A2 = Q.inv()*A*Q
    K2 = sp.diag(R(19, 10), R(11, 10))
    D2 = K*Q*K2.inv()
    for m in [P2, D2]:
        assert min(m) >= 0 and m.det() != 0 and sp.ones(1, 2)*m == sp.ones(1, 2)
    orig = tuple(map(R, (2, 1, 1, 1)))+PAR[4:]
    new = (R(19, 10), R(11, 10), R(89, 80), R(71, 80))+PAR[4:]
    assert -A2[1, 0] == new[2] and -A2[0, 1] == new[3]
    x0, x1 = REAL[:2]
    tab = {}
    for x, z in product(REAL, (0, 1, 2, 3, 7)):
        m = observed(orig, x, z, sp.eye(2))*P
        assert m == observed(new, x, z, D2)*P2
        tab[x, z] = m.inv()
    grad = [(tab[x1, z]-tab[x0, z])/(x1-x0) for z in range(3)]
    off = [tab[x0, z]-x0*grad[z] for z in range(3)]
    L_inv = (off[1]-off[0]).inv()
    den = [2/(m*L_inv).trace() for m in grad]
    H, scale, shift = invert_slope(den)
    recovered = H-(off[0]*L_inv).trace()/2, shift/scale, 1/(2*scale)
    assert H == gamma(orig) == gamma(new)
    assert recovered == orig[4:] == new[4:]
    print('PASS hidden input and output confusion, identical laws for two different rate sets')
    print('rates', *orig[:4], 'or', *new[:4], 'recoverable phi delta^2 g^2', *recovered)


def alias():
    par = (R(1), R(2), R(0), R(0), R(1, 2), R(6), R(1, 400))
    assert gamma(par) == 2
    assert slope(par, 0) == slope(par, 1) != slope(par, 2)
    x = REAL[0]
    for z in [0, 1, 2]:
        q = observed(par, x, z, sp.eye(2))
        classical = observed(par, x, z, sp.eye(2), x*slope(par, 0))
        assert (q == classical) == (z != 2)
    print('constant-rate alias, exact slopes', *[slope(par, z) for z in range(3)])
    print('PASS one reference can miss the difference, two separate this control')


if __name__ == '__main__':
    exact()
    ambiguity()
    numeric()
    alias()
