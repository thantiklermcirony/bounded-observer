"""R314. Fixed-link Maxwell response to an axial diagonal metric.

Python 3.12 + NumPy. All Hessians are reported as polynomial coefficients.
No imports from other runs. No parameters are estimated from the response.
"""
import os
for key in ("OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS", "OMP_NUM_THREADS",
            "BLIS_NUM_THREADS", "VECLIB_MAXIMUM_THREADS"):
    os.environ[key] = "1"
from itertools import combinations
from math import pi, sin, cos
import numpy as np

if not __debug__:
    raise RuntimeError("Enable assertions")


def transverse(L, offset=0.):
    """Fold the y,z momenta by reflection. Keep multiplicities per sample."""
    if offset == 0:
        idx = np.arange(L//2+1)
        weight = np.where((idx == 0) | (2*idx == L), 1., 2.)
    else:
        assert offset == .5 and L % 2 == 0
        idx = np.arange(L//2)+.5
        weight = np.full(L//2, 2.)
    assert sum(weight) == L
    yy = (2*np.sin(pi*idx/L))**2
    return yy[:, None]+yy, (yy[:, None]-yy)**2, weight[:, None]*weight


def finite(L, mode=1):
    """Exact finite sums up to arithmetic rounding, including k=0 subtraction."""
    assert 0 < 2*mode < L
    k = 2*pi*mode/L
    C = cos(k/2)
    r, D2, w = transverse(L)
    total = np.zeros(7)
    for j in range(L):
        v, z = 2*sin(pi*j/L), 2*sin(pi*(j-mode)/L)
        u, t = np.sqrt(v*v+r), np.sqrt(z*z+r)
        inv = np.divide(1., u*t, out=np.zeros_like(u), where=u*t > 0)
        invu = np.divide(1., u, out=np.zeros_like(u), where=u > 0)
        invt = np.divide(1., t, out=np.zeros_like(t), where=t > 0)
        mu, nu, R = v*invu, z*invt, r*inv
        F = u*t/(u+t)
        f1 = 1-R-C*mu*nu
        f2 = C*(1-R)-mu*nu
        aa = -F*(f1*f1+f2*f2)/8
        ab = F*R*(f1+C*f2)/4
        bb = -(1+C*C)*F*R**2/8
        hh = -F*((C*mu+nu)**2+(C*nu+mu)**2+(1+C*C)*D2*inv**2)/2
        bb0 = -r*r*invu**3/8
        hh0 = -2*v*v*invu-D2*invu**3/2
        obstruction = F*((1+C*C)*(mu*mu+nu*nu)-4*C*mu*nu)/4
        total += [np.sum(x*w) for x in (u, aa, ab, bb-bb0, hh-hh0,
                                        obstruction, invu)]
    e, aa, ab, bb, hh, loss, T = total/L**3
    assert abs(loss+2*aa-2*ab) < 1.e-13
    assert T < .75 and e >= 6/np.sqrt(7)-1.e-13
    assert loss <= (1-C)*(2*C*T+(1-C)*e/6)+1.e-13
    assert e*sin(k/2)**2/3 > loss
    return np.array([e, e*sin(k/2)**2/(6*k*k), aa/k**2, ab/k**2,
                     bb/k**2, hh/k**2])


def integrals(L):
    """Independent midpoint sums of the analytic limiting integrals."""
    r, D2, w = transverse(L, .5)
    vals = np.zeros(7)
    for j in range(L):
        a = pi*(j+.5)/L
        v, c = 2*sin(a), cos(a)
        u = np.sqrt(v*v+r)
        m = v*v*c*c/u**7
        vals += [np.sum(x*w) for x in
                 (u, c*c*r**2/u**5, r**2/u**3, r**2*m, D2*m,
                  c*c*r/u**3, D2/u**3+8*c*c/u)]
    e, J, K, M, T, test, shear = vals/L**3
    if L >= 128:
        assert abs(test-e/12) < .1/L**2
        assert abs(shear-e) < 1.2/L**2
    return np.array([e, e/24, 0., J/8, (K+10*M)/64, 7*e/48+5*T/8])


def polynomial(data, point):
    """Delta E2/k^2 in coordinates (P, q1, q2, q3)."""
    _, d, aa, ab, bb, hh = data
    P, x, y, z = point
    S = x+y+z
    A, B, h = P+x, y+z-2*x, (y-z)/2
    direct = d*(2*P*S-(5*(x*x+y*y+z*z)-S*S)/2)
    return direct+aa*A*A+ab*A*B+bb*B*B+hh*h*h


def coefficients(f):
    p, x, y, z = np.eye(4)
    iso = x+y+z
    def mixed(a, b):
        return f(a+b)-f(a)-f(b)
    return np.array([f(p), mixed(p, iso), f(iso), mixed(p, x), mixed(p, y),
                     f(x), mixed(x, y), f(y), mixed(y, z), f(y-z)])


def curl_basis(L):
    """Link-to-face incidence and its physical row space in real coordinates."""
    n = L**3
    curl = np.zeros((3*n, 3*n))
    plus = [np.roll(np.arange(n).reshape((L,)*3), -1, axis=i).ravel()
            for i in range(3)]
    for i in range(3):
        j, l = (i+1)%3, (i+2)%3
        for a in range(n):
            curl[i*n+a, l*n+plus[j][a]] += 1.
            curl[i*n+a, l*n+a] -= 1.
            curl[i*n+a, j*n+plus[l][a]] -= 1.
            curl[i*n+a, j*n+a] += 1.
    _, vals, right = np.linalg.svd(curl)
    S = right[vals > 1.e-8].T
    assert S.shape == (3*n, 2*(n-1))
    return S, curl@S


def energy(S, CS, f, amplitudes):
    """Independently evaluate the prescribed Hamiltonian before expansion."""
    N = 1+amplitudes[0]*f
    lengths = [1-q*f for q in amplitudes[1:]]
    V = np.prod(lengths, axis=0)
    def weight(i, directions):
        def avg(values):
            for axis in directions:
                values = (values+np.roll(values, -1, axis=axis))/2
            return values
        lapse = avg(N/V)/avg(1/V)
        A = [avg(x) for x in lengths]
        return (lapse*A[i]**2/np.prod(A, axis=0)).ravel()
    E = np.concatenate([weight(i, [i]) for i in range(3)])
    H = np.concatenate([weight(i, [(i+1)%3, (i+2)%3]) for i in range(3)])
    T = np.linalg.cholesky(S.T@(E[:, None]*S))
    D = CS.T@(H[:, None]*CS)
    return np.sum(np.sqrt(np.linalg.eigvalsh(T.T@D@T)))/(2*V.size)


def direct_check():
    e = np.eye(4)
    probes = [*e, *(a+b for a, b in combinations(e, 2)),
              np.array([0., 0., 1., -1.]), np.array([1., -.5, .75, .3])]
    tests = 0
    for L, mode in ((3, 1), (4, 1), (5, 2)):
        k = 2*pi*mode/L
        data = finite(L, mode)
        S, CS = curl_basis(L)
        f = np.sqrt(2)*np.cos(k*np.indices((L,)*3)[0])
        flat = np.ones_like(f)
        assert abs(energy(S, CS, f, np.zeros(4))-data[0]) < 1.e-12
        for point in probes:
            def delta(t):
                return energy(S, CS, f, t*point)-energy(S, CS, flat, t*point)
            def central(t):
                return (delta(t)+delta(-t))/(2*t*t*k*k)
            estimate = (4*central(.002)-central(.004))/3
            prediction = polynomial(data, point)
            assert abs(estimate-prediction) < 2.e-8, (L, point, estimate, prediction)
            tests += 1
    print(f"Direct oscillator checks {tests}, including every diagonal coefficient, error < 2e-8.")


def main():
    direct_check()
    count = 0
    for L in range(3, 26):
        for j in range(1, (L+1)//2):
            finite(L, j)
            count += 1
    print(f"Mixed coefficient identity and positive lower bound checked at {count} finite modes.")
    print("Polynomial coefficients, all divided by k^2 after uniform subtraction.")
    print("I = (q1,q2,q3)=(1,1,1), H = (0,1,-1).  X,Y,Z denote individual squeezes.")
    print("Finite first axial mode vs independent integral midpoint sums.")
    print("    Size", *(f"{s:>10}" for s in "PP PI II PX PY XX XY YY YZ HH".split()))
    def show(name, c):
        print(f"{name:>8}", *(f"{x:10.7f}" for x in c))
    for L in (8, 16, 32, 64, 128, 256):
        data = finite(L)
        row = coefficients(lambda point: polynomial(data, point))
        show(L, row)
        assert row[0] < 0 < row[3] and row[5] < 0 and row[-1] < 0
    last = row.copy()
    for L in (64, 128, 256):
        data = integrals(L)
        row = coefficients(lambda point: polynomial(data, point))
        show(f"int{L}", row)
    assert np.max(abs(last-row)) < 1.e-4
    e = data[0]
    assert e/16 < row[3] < e/12
    assert row[5] < -11*e/384 and row[-1] < -19*e/384
    target = coefficients(lambda p: e/8*(p[0]*(p[2]+p[3])-p[2]*p[3]))
    show("Einstein", target)
    print("Integral e, direct d, transition AA AB BB HH")
    print(*(f"{x:.9f}" for x in data))


if __name__ == "__main__":
    main()
