"""R329. Band width, present errors and the next reading. NumPy only."""
from math import pi, cos, sqrt
import numpy as np


def near(x, y, tol=2e-9):
    np.testing.assert_allclose(x, y, atol=tol, rtol=tol)


def lower(p, b):
    alpha = pi-b
    return -cos((p+1)*alpha/2)/cos((p-1)*alpha/2)


def extremal(p, b):
    """A cyclic subspace with p+1 positions. The first p are orthogonal."""
    sign = (-1)**(p-1)
    lam = max(-1., min(1., lower(p, b)))
    t = sqrt(max(0., 1-lam**2))
    U = np.zeros((p+1, p+1))
    U[1:p, :p-1] = np.eye(p-1)
    U[0, p-1:] = [sign*lam, -sign*t]
    U[p, p-1:] = [t, lam]
    return U


def coeff(p, b):
    k = np.arange(p)
    alpha = pi-b
    return (-1.)**k*np.cos((k-(p-1)/2)*alpha)/cos((p-1)*alpha/2)


def expand(a, b):
    """Cosine coefficients in (cos(x)-cos(b))*|A(x)|^2, low to high."""
    n = len(a)
    C = np.r_[np.correlate(a, a, mode="full")[n-1:], 0., 0.]
    return np.r_[C[1]-cos(b)*C[0], C[:n]+C[2:]-2*cos(b)*C[1:-1]]


def penalty(a, b, delta, tail):
    return (np.abs(expand(a, b)[1:len(delta)+1]) @ delta
            + tail*(1+cos(b))*sum(abs(a))**2)


def certify(word, p, errors, b, tail=0.):
    assert 2 <= p <= len(word) and 0 <= b <= pi
    assert word[p:] == word[:-p] and len(errors) == len(word)
    delta = np.array([min(1., min(sqrt(errors[i])+sqrt(errors[i+h])
                      for i in range(len(word)-h) if word[i] != word[i+h]))
                      for h in range(1, p)])
    u = (-1.)**np.arange(p-1)*np.sin(np.arange(1, p)*pi/p)
    necessary = expand(u, b)[0]+penalty(u, b, delta, tail)
    B = max(b, pi*(1-1/p))
    a = coeff(p, B)
    L = max(-1., min(1., lower(p, B)-penalty(a, B, delta, tail)))
    L0 = max(L, 0.)
    e = errors[0]
    prob = max(0., L0*sqrt(1-e)-sqrt((1-L0**2)*e))**2
    return necessary, L, prob, delta


def interval(word, errors, s, symbol, L, delta, tail):
    p = len(delta)+1
    k = np.arange(p)
    z = pi*(2*k+1-p)/p
    c = abs(np.exp(-1j*np.outer(s-k, z)).mean(axis=1))
    hit = [j for j in k if word[j] == symbol]
    ideal = sum(c[j]**2 for j in hit)
    cross = sum(2*c[i]*c[j]*delta[j-i-1] for i in hit for j in hit if i < j)
    lip = c @ abs(s-k)
    e = sqrt((lip*pi/p)**2*(1-L)/2+tail*(1+c.sum())**2)
    e += c @ np.sqrt(errors[:p])+sqrt(cross)
    return max(0.,sqrt(ideal)-e)**2, min(1.,sqrt(ideal)+e)**2


def endpoints():
    count = 0
    for p in range(2, 25):
        k = np.arange(p)
        sign = (-1)**(p-1)
        for alpha in [0., pi/(p+1), pi/p]+[f*pi/p for f in (0.01, 0.3, 0.6, 0.96, 0.999)]:
            b = pi-alpha
            lam = lower(p, b)
            a = coeff(p, b)
            powers = expand(a, b)
            near(powers[0], -lam)
            near(powers[-1], sign)
            near(a[:-2]+a[2:], 2*cos(b)*a[1:-1])
            t = np.linspace(-pi, pi, 111)
            near((np.cos(t)-cos(b))*abs(np.exp(1j*np.outer(t, k)) @ a)**2,
                 np.cos(np.outer(t, np.arange(p+1))) @ powers)
            U = extremal(p, b)
            near(U.T @ U, np.eye(p+1))
            eig = np.linalg.eigvals(U)
            near(eig**(p+1)-lam*eig**p-sign*lam*eig+sign, 0)
            near(np.max(abs(np.angle(eig))), b, 2e-7)
            near(np.column_stack([np.linalg.matrix_power(U, j)[:, 0] for j in k]),
                 np.eye(p+1)[:, :p])
            near(sign*np.linalg.matrix_power(U, p)[0, 0], lam)
            # Once the (p+1)-cycle fits, it achieves zero probability of return.
            V = U if lam >= 0 else extremal(p, pi*p/(p+1))
            assert np.max(abs(np.angle(np.linalg.eigvals(V)))) <= b+2e-7
            near(np.linalg.matrix_power(V, p)[0, 0]**2, max(0., lam)**2)
            narrow = pi*(1-1/p)-0.001
            assert certify('0'+'1'*(p-1), p, [0]*p, narrow)[0] < 0
            count += 1
    print(count, "sharp phase and return tests passed, including p=2 and both endpoints.")

def measured():
    rng = np.random.default_rng(32902)
    count = 0
    for word, p in [('01', 2), ('001', 3), ('01010', 2), ('0000011', 7)]:
        for j in range(50):
            b = pi*(1-rng.uniform(0.01, 1.0)/p)
            # A separate diagonal lift sends one low-weight energy outside the band.
            G = extremal(p, b)
            eig, F = np.linalg.eig(G)
            near(F.conj().T @ F, np.eye(p+1), 1e-6)
            t = rng.uniform(0., 1e-5) if j%2 else 0.
            levels = np.r_[-np.angle(eig), 17.3*pi]
            launch = np.r_[F[0, :].conj()*sqrt(1-t), sqrt(t)]
            X = rng.normal(size=(p+2, p+2))+1j*rng.normal(size=(p+2, p+2))
            x, V = np.linalg.eigh(X+X.conj().T)
            Y = (V*np.exp(-1j*(10**rng.uniform(-8,-3))*x)) @ V.conj().T
            basis = np.eye(p+2, dtype=complex)
            basis[:p+1, :p+1] = F
            A = Y @ basis
            mask = np.array(list(word[:p]) + ['1','1']) == '1'

            def prob(s, sym):
                vec = A @ (np.exp(-1j*s*levels)*launch)
                return np.sum(abs(vec[mask if sym == '1' else ~mask])**2)

            errors = [prob(i, '0' if c == '1' else '1') for i,c in enumerate(word)]
            h, L, floor, delta = certify(word, p, errors, b, t)
            assert h >= -1e-7 and prob(p, word[0])+1e-7 >= floor
            if word == '001':
                lo, hi = tight_half(b, errors, t)
                assert lo-1e-7 <= prob(.5, '1') <= hi+1e-7
            assert (-1)**(p-1)*(np.cos(p*levels) @ abs(launch)**2) >= L-1e-7
            for s in rng.uniform(-0.3, p+0.3, 3):
                lo, hi = interval(word, errors, s, '1', L, delta, t)
                assert lo-1e-7 <= prob(s, '1') <= hi+1e-7
                count += 1
    print(count, "fractional probability comparisons with imperfect readings passed.")


def half_data(b):
    # y=cos(x/2)^2. Both contact polynomials use the same two nodes.
    a = cos(b/2)**2
    c = min(1., (3-4*a)/(4-8*a))
    w = (c-.5)/(c-a)
    y = np.array([a, c])
    wt = np.array([w, 1-w])
    near([wt @ y, wt @ (y*y)], [.5, .375])
    system = np.array([[1, a, a*a], [1, c, c*c], [0, 1, 2*c]])
    h = np.sqrt(y)
    f = (4*y-3)*h
    low = np.linalg.solve(system, [*h, .5/sqrt(c)])
    high = np.linalg.solve(system, [*f, 6*sqrt(c)-1.5/sqrt(c)])
    return y, wt, low, high


def tight_half(b, errors=(0.,0.,0.), tail=0.):
    y, wt, low, high = half_data(max(2*pi/3,b))
    _, _, _, delta = certify('001', 3, errors, b, tail)
    def slack(P):
        return (abs(P[1]+P[2])*delta[0]/2 + abs(P[2])*delta[1]/8
                + tail*(1+sum(abs(P))))
    H = wt @ np.sqrt(y)-slack(low)
    F = wt @ ((4*y-3)*np.sqrt(y))+slack(high)
    return max(0.,-F-sqrt(errors[2]))**2, 1-max(0.,2*H-sqrt(errors[0])-sqrt(errors[1]))**2/(2+2*delta[0])


def sharp_tests():
    for b in np.linspace(2*pi/3, pi, 201):
        y, wt, low, high = half_data(b)
        g = np.linspace(y[0], 1., 2001)
        assert min(np.sqrt(g)-np.polynomial.polynomial.polyval(g, low)) >= -1e-10
        assert min(np.polynomial.polynomial.polyval(g, high)-(4*g-3)*np.sqrt(g)) >= -1e-10
        e = 2*np.arccos(np.sqrt(y))
        e = np.r_[e,-e]
        launch = np.sqrt(np.r_[wt,wt]/2)
        states = np.exp(-1j*np.outer(e, np.arange(3)))*launch[:,None]
        near(states.conj().T @ states, np.eye(3))
        half = np.exp(-.5j*e)*launch
        lower = states[:,2:] @ states[:,2:].conj().T
        upper = np.eye(4)-states[:,:2] @ states[:,:2].conj().T
        for effect in (lower,upper):
            near(effect@effect, effect)
            near(states.conj().T @ effect @ states, np.diag([0,0,1]))
        near([half.conj() @ P @ half for P in (lower,upper)], tight_half(b))
        near(np.cos(3*e) @ abs(launch)**2, -cos(2*(pi-b))/cos(pi-b))
    print("Both sharp half-tick endpoints attained at 201 band widths.")
    print("001  half-width/pi, error, tail, half-tick interval from two moments")
    for f, e, t in [(2/3,0,0), (2/3+.0001,0,0), (2/3+.0001,1e-8,0),
                    (2/3+.0001,1e-8,1e-4), (.67,0,0), (.7,0,0), (.75,0,0), (1.,0,0)]:
        lo,hi = tight_half(f*pi,[e]*3,t)
        print(f"{f:.8f} {e:.0e} {t:.0e} [{lo:.6f}, {hi:.6f}]")


def table():
    print("001: half-width/pi, label error, tail, return moment floor, P(0 at 3) floor, P(1 at 0.5) interval")
    for f, e, t in [(2/3,0,0), (2/3+.0001,0,0), (2/3+.0001,1e-8,0),
                    (2/3+.0001,1e-8,1e-4), (.67,0,0), (.7,0,0), (.75,0,0)]:
        errors = [e]*3
        h,L,prob,delta = certify('001',3,errors,f*pi,t)
        lo,hi = interval('001', errors, .5, '1', L, delta,t)
        assert h > -1e-10
        print(f"{f:.8f} {e:.0e} {t:.0e} {L:.6f} {prob:.6f} [{lo:.6f}, {hi:.6f}]")


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run with assertions enabled.")
    endpoints()
    measured()
    table()
    sharp_tests()
