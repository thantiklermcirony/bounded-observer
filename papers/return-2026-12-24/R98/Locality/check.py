"""R98 Locality. Exact series and blind inversions, plus finite matrix checks."""
from fractions import Fraction as F
from math import cos, factorial, pi, sin, sqrt

import numpy as np

if not __debug__:
    raise RuntimeError("Run without -O")


def matrix(a, b, delta, U=None):
    h = [[0, a, b], [a, delta, 0], [b, 0, delta]]
    if U is not None:
        for row, extra in zip(h, (0, b, a)):
            row.append(extra)
        h.append([0, b, a, 2*delta+U])
    return h


def expansion(a, b, delta, U=None):
    # Powers of -i removed. Derive coefficients of rho_10 and rho_11
    # directly from H^n|00>, including the |11> component for finite U.
    h = matrix(a, b, delta, U)
    col = [1] + [0]*(len(h)-1)
    v = []
    for n in range(7):
        v.append([F(c, factorial(n)) for c in col]+[F(0)])
        col = [sum(u*w for u, w in zip(col, row)) for row in h]
    def coef(n, i, j):
        return sum((-1)**(n-k)*v[k][i]*v[n-k][j] for k in range(n+1))
    return [[coef(n, 1, j)+coef(n, 3, j+2) for n in range(7)] for j in (0, 1)]


for a in (1, 3, 7):
    for b in (2, 5):
        for delta in (0, 1, 8):
            z, p = expansion(a, b, delta)
            z0, p0 = expansion(a, 0, delta)
            # Ordinary Taylor coefficients here are multiplied by (-i)^n.
            assert z[:3] == z0[:3] and z[3]-z0[3] == F(2*a*b*b, 3)
            assert p[:4] == p0[:4] and p[4]-p0[4] == -F(a*a*b*b, 3)
            for U in (0, 3, 11):
                z, p = expansion(a, b, delta, U)
                assert z[:4] == z0[:4] and z[4]-z0[4] == -F(a*b*b*U, 4)
                assert p[:6] == p0[:6]
                assert p[6]-p0[6] == F(a*a*b*b*U*(9*delta+4*U), 180)
print("PASS exact first remote terms, 18 hard-blockade and 54 finite-penalty examples")


def evolve(a, b, delta, time, U=None):
    val, vec = np.linalg.eigh(np.array(matrix(a, b, delta, U), dtype=float))
    state = vec @ (vec[0]*np.exp(-1j*time*val))
    W = np.pad(state, (0, 4-len(state))).reshape(2, 2).T
    return W@W.conj().T


def formula(a, b, delta, time):
    h = delta/2
    w = sqrt(a*a+b*b+h*h)
    C, S = cos(w*time), sin(w*time)/w
    p, z = (a*S)**2, -a*h*S*S-1j*a*S*C
    return np.array([[1-p, z.conjugate()], [z, p]])


for a in (0.2, 1.0):
    for b in (0., 0.9, 3.5):
        for delta in (0., .75, 3.):
            for time in (.001, .3, 2., 17.):
                for U in (None, 0):
                    obs = evolve(a, b, delta, time, U)
                    expected = formula(a, b if U is None else 0., delta, time)
                    assert np.max(abs(obs-expected)) < 1.e-12
print("PASS 144 reduced density matrices including independent mediator controls")

print("Fixed Hamiltonian, left G, right twice-spin 12 versus 0")
for ell, n, predicted in ((12, 19, F(143, 266)), (0, 20, F(0))):
    xi = 836-ell*(ell+2)
    h2 = F(664, 13)
    assert (h2+836+xi)*F(13, 56) == n*n
    assert (836/(h2+836+xi))*(n % 2) == predicted
    rho = evolve(sqrt(836), sqrt(xi), 2*sqrt(h2), pi*sqrt(13/56)/2)
    assert abs(rho[1, 1]-float(predicted)) < 1.e-12
    print(f"  ell={ell:2d}, xi_R={xi}, left register failure = {predicted}")

print("Real G, a=1, b=0 or 1, bare register readout")
for m, n in ((4, 3), (24, 17), (140, 99)):
    assert m*m-2*n*n == -2 and m % 2 == 0 and n % 2 == 1
    delta = 2*sqrt(2/(n*n-2))
    time = pi*sqrt(n*n-2)/2
    off, on = (evolve(1, b, delta, time) for b in (0, 1))
    p = F(n*n-2, n*n)
    assert abs(off[1, 1]-float(p))+abs(on[1, 1]) < 1.e-12
    assert abs(np.max(abs(np.linalg.eigvalsh(off-on)))-sqrt(p)) < 1.e-12
    print(f"  n={n:2d}, Delta={delta:.8f}, t/hbar={time:.8f}, TV={p}, causal error >= {p/2}")
    if n == 17:
        assert (2*p-1)/3 == F(95, 289)
        assert p*p >= 2*p-1 == F(285, 289)
        print(f"  Three-setting coincidence bound >= {2*p-1}, hard restriction gives zero")


def weights(case, k, ell):
    # Independently sum one-site self terms, then subtract the collective Casimirs.
    if case == "real":
        return 264, 144-k*k, 432-ell*(ell+2)
    k = k if case == "left" else -k
    active = 8+k
    C = 12*(F(active, 2)+2*(12-active)) - F(9*k*k, 2)
    S = 12*F(9*active, 2)-F(3*ell*(ell+2), 2)
    return 11*(3*active+6*(12-active)), C, S


def data(case, T, X, detector):
    q = []
    for k, ell in ((2, 0), (4, 0), (2, 2), (4, 2)):
        O, C, S = weights(case, k, ell)
        q.append(F(O)/(O+C*T+S*X))
    return [detector(q[0]*f) for f in masks]+[detector(v) for v in q[1:]]


def invert(y, detector):
    # H^{-1} by the projective coordinate taking mask 1,2,3 to 0,infinity,1.
    a, b, c = masks
    l, m, n = y[:3]
    def unmask(v):
        z1, z2 = (v-l)*(n-m)*(c-a), (v-m)*(n-l)*(c-b)
        return (a*z2-z1*b)/(z2-z1)
    tA, tB, tAB = map(unmask, y[3:])
    ratio = (1-1/tB)/(1/tA-1/tAB)
    case = {F(1): "real", F(6, 7): "left", F(10, 9): "right"}[ratio]
    O, C, S = weights(case, 2, 0)
    o, cA, sA = weights(case, 4, 0)
    determinant = O*cA-o*C
    assert determinant == {"real": -3168, "left": -35640, "right": -21384}[case]
    w = (1-1/tB)/(8 if case == "real" else 12)
    G, A = 1-w*S, ratio/tA-w*sA
    h, t = (G*cA-A*C)/determinant, (O*A-o*G)/determinant
    for p in (F(0), F(1, 3), F(1)):
        assert (O*h)*unmask(detector(p)) == p
    return case, t/h, w/h, (1-ratio/tA)/(1-1/tB)


masks = (F(1), F(5, 11), F(1, 11))
detectors = (lambda p: p, lambda p: (1+3*p)/(6-p), lambda p: (4-3*p)/(5+2*p))
count = 0
for T in map(F, (1, 2, "1/3", "44/195")):
    for X in map(F, (1, 3, "5/7", "44/65")):
        for detector in detectors:
            ratios = []
            for case in ("real", "left", "right"):
                target, t, x, r = invert(data(case, T, X, detector), detector)
                assert (target, t, x) == (case, T, X)
                ratios.append(r)
                count += 1
            assert ratios[0] == F(3, 2)*T/X
            assert (ratios[1]+ratios[2])/2 == F(9, 2)*T/X
print(f"PASS {count} blind one-bank inversions, including reversed and lossy detector controls")
real = data("real", F(1), F(1), detectors[0])
other = data("left", F(1001, 400), F(77, 80), lambda p: F(33, 40)*p)
assert real[:5] == other[:5] and real[-1] != other[-1]
print("First five agree:", " ".join(map(str, real[:5])))
print("Sixth differs:", real[-1], "versus", other[-1])


def ports(case, right, U, time):
    # Explicit three left states (empty, changed, unchanged), two right states.
    # Removing |11> or detuning it cannot redirect the left bright vector.
    O, C, S = weights(case, 2, 0)
    L = np.array([[0., sqrt(O), sqrt(C+S)], [sqrt(O), 5., 0.],
                  [sqrt(C+S), 0., 5.]])
    R = np.array([[0., right], [right, 5.]])
    H = np.kron(L, np.eye(2))+np.kron(np.eye(3), R)
    if U is None:
        H[[3, 5], :] = 0.
        H[:, [3, 5]] = 0.
    else:
        H[3, 3] += U
        H[5, 5] += U
    values, vectors = np.linalg.eigh(H)
    data = abs(vectors @ (vectors[0]*np.exp(-1j*values*time)))**2
    assert sum(data[2:]) > 1.e-8
    assert abs(sum(data[2:4])/sum(data[2:])-float(F(O)/(O+C+S))) < 1.e-12


for case in ("real", "left", "right"):
    for remote in (0., 12., 31.):
        for U in (0., 45., None):
            for time in (.003, .02, .12, .7):
                ports(case, remote, U, time)
print("PASS 108 explicit tag ratios with independent, finite-penalty and hard-blockade dynamics")
