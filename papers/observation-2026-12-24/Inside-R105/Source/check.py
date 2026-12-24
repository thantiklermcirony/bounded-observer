"""R105 finite sources. Synthetic checks with Python 3 and NumPy, no input files."""
from math import exp, pi, sqrt
import numpy as np

# Each branch has the same clock and optical standards. V_b=1 is a unit choice.
a, d, gamma, N, D = .5, .5, 1., 1., 1.e6
m = a*D/N
Fb = 1+a+d
K, C = 4., -5.
marks = np.array([-.78, -.38, .02, .42, .82])
half_width = .002


def force(s):
    dust, light = a*exp(s), d*exp(2*s/3)
    y = exp(-2*s)*(1+dust+light)/Fb
    return dust/2 + light/3 + y*(1 + light/3)


def bounce(step):
    """Solve s''=force(s) from the regular minimum by RK4, then reflect."""
    n = round(1./step)
    s, p = np.zeros(n+1), np.zeros(n+1)
    for i in range(n):
        u, v = s[i], p[i]
        a1, b1 = v, force(u)
        a2, b2 = v+.5*step*b1, force(u+.5*step*a1)
        a3, b3 = v+.5*step*b2, force(u+.5*step*a2)
        a4, b4 = v+step*b3, force(u+step*a3)
        s[i+1] = u + step*(a1+2*a2+2*a3+a4)/6
        p[i+1] = v + step*(b1+2*b2+2*b3+b4)/6
    x = np.arange(-n, n+1)*step
    s = np.r_[s[:0:-1], s]
    p = np.r_[-p[:0:-1], p]
    dust, light = a*np.exp(s), d*np.exp(2*s/3)
    F = 1+dust+light
    y = np.exp(-2*s)*F/Fb
    assert np.max(abs(p*p-F*(1-y))) < 2.e-11
    q = dust/2 + light/3 + y*(1+light/3)
    r = p*(dust/2 + 2*light/9 + y*(2*light/9 -
           (2+dust+4*light/3)*(1+light/3)/F))
    return x, s, p, q, r


def plateau(x, center):
    """Unit plateau with C^3 shoulders. Return value and three derivatives."""
    u = np.clip((abs(x-center)-.01)/.16, 0., 1.)
    g = np.sign(x-center)/.16
    return np.array([1 - 35*u**4 + 84*u**5 - 70*u**6 + 20*u**7,
                     -140*u**3*(1-u)**3*g,
                     -420*u**2*(1-u)**2*(1-2*u)*g**2,
                     -840*u*(1-u)*(1-5*u+5*u*u)*g**3])


def triple(target):
    """Match the middle three B windows with dust and light only.
    u=V^(-1/6) and t=x_end-x increase together. Compare the finite integrals.
    """
    nodes, weights = np.polynomial.legendre.leggauss(64)

    def integral(l, r, power=0):
        u = (l+r)/2 + (r-l)*nodes/2
        return (r-l)*3 * np.dot(weights, u**(2-power)/np.sqrt(u**6+d*u*u+a))

    def invert(t):
        l, r = 0., 8.
        for _ in range(56):
            mid = (l+r)/2
            if integral(0., mid) < t:
                l = mid
            else:
                r = mid
        return (l+r)/2

    def ratio(t):
        l, r = invert(t-half_width), invert(t+half_width)
        return np.log(integral(l, r, 4)/integral(l, r, 6))

    low, high = .005, 4.
    for _ in range(40):
        tau = (low+high)/2
        pred = np.array([ratio(tau+offset) for offset in [.8, .4, 0.]])
        diff = target[1:4]-pred
        if diff[0]-2*diff[1]+diff[2] > 0:
            low = tau
        else:
            high = tau
    slope = (diff[2]-diff[0])/.8
    gain = diff[1]-slope*marks[2]
    gap = max(abs(pred+gain+slope*marks[1:4]-target[1:4]))
    print(f"Standards alone, x_end minus last centre {tau:.8f}")
    print(f"Triple log gain {gain:+.8f} {slope:+.8f} x, log residual <1e-9")
    assert gap < 1.e-9


def replay(step, verbose):
    x, s, p, q, r = bounce(step)
    n = len(x)//2

    def integral(f, l, u):
        i, j = n+round(l/step), n+round(u/step)
        assert 0 <= i < j < len(f) and (j-i) % 2 == 0
        return (f[i]+f[j]+4*f[i+1:j:2].sum()+2*f[i+2:j:2].sum())*step/3

    def observations(L):
        return np.array([np.log(integral(np.exp(2*L/3), t-half_width, t+half_width) /
                                integral(np.exp(L), t-half_width, t+half_width))
                         for t in marks])

    L = np.array([s+C+K*x, p+K, q, r])
    assert np.max(abs(L[0]-s-(C+K*x))) < 1.e-13
    gain = (C+K*marks)/3
    target = observations(s)
    offsets = 3*(observations(L[0])+gain-target)
    for t, value in zip(marks, offsets):
        L += value*plateau(x, t)
    gap = np.max(abs(observations(L[0])+gain-target))
    assert gap < 1.e-12
    assert target[2] > max(target[1], target[3])
    assert max(np.diff(observations(L[0]))) < -(marks[1]-marks[0])/3
    ell, P, Q, R = L
    V = np.exp(ell)
    dust, light = a*V, d*V**(2/3)
    F = 1+dust+light
    A = P**2-F
    B = Q-dust/2-light/3
    Bp = R-P*(dust/2+2*light/9)
    rho = D*A/V**2
    pressure = D*(A-2*B)/V**2
    cs2 = 1-(2*P*B-Bp)/(P*(A-B))
    w = pressure/rho
    assert np.all(P>1) and np.all(rho>0) and np.all((w>0) & (w<1))
    assert np.all((cs2>0) & (cs2<1))
    # Check the sound speed and conservation independently by finite differences.
    inside = slice(1, -1)
    drho = (rho[2:]-rho[:-2])/(2*step)
    dp = (pressure[2:]-pressure[:-2])/(2*step)
    err = max(np.max(abs(dp/drho-cs2[inside])),
              np.max(abs(1+drho/((rho+pressure)*P)[inside])))
    assert err < 1.e-4
    # Count the gap cycles between each adjacent pair of marks.
    def counts(logV):
        return (m/(4*pi*sqrt(gamma*D)) *
                np.array([integral(np.exp(logV), l, u) for l, u in zip(marks, marks[1:])]))

    Bcounts, Ecounts = counts(s), counts(ell)
    h = marks[1]-marks[0]
    assert np.all(np.diff(np.log(Ecounts)) >= h)
    assert Bcounts[1] < min(Bcounts[0], Bcounts[2])
    assert np.max(Bcounts[1:-1]) <= pi*sqrt(D)/(4*N*sqrt(gamma)*h)
    # Reuse the phase integrals on the five original ratio windows.
    def narrow(logV):
        return (m/(4*pi*sqrt(gamma*D)) *
                np.array([integral(np.exp(logV), t-half_width, t+half_width)
                          for t in marks]))
    nb, ne = narrow(s), narrow(ell)
    assert nb[2] < min(nb[1], nb[3]) and max(nb) < .3
    assert np.min(np.diff(np.log(ne))) >= h
    assert max(nb[1:-1]) <= pi*sqrt(D)*(2*half_width)/(4*N*sqrt(gamma)*h*h)
    # Each interval count can be wrong by up to one full cycle.
    budget = -np.log(1-1/(min(Bcounts)-2))
    assert 4*budget < h
    if verbose:
        print("Synthetic B phase ratios, log scale", np.round(target, 8))
        triple(target)
        print(f"Max absolute plateau correction {max(abs(offsets)):.4e}")
        print(f"Max E vs B log-window difference after gain <1e-12")
        print(f"Added source density / D from {min(rho/D):.6g} to {max(rho/D):.6g}")
        print(f"Pressure/density from {min(w):.6f} to {max(w):.6f}")
        print(f"Squared sound speed from {min(cs2):.6f} to {max(cs2):.6f}")
        print("Narrow rest cycles B", np.round(nb, 6))
        print("Rest cycles B", np.round(Bcounts, 6))
        print("Rest cycles E", np.round(Ecounts, 6))
        print(f"Both histories, one-cycle log allowance {budget:.6f}, threshold {h/4:.6f}")
        print(f"Interior cycle upper bound {pi*sqrt(D)/(4*N*sqrt(gamma)*h):.6f}")
    print(f"step {step:g} finite-difference check {err:.3e}")
    return np.r_[target, offsets, Bcounts, Ecounts, nb, ne]


if __name__ == "__main__":
    coarse = replay(.0001, False)
    fine = replay(.00005, True)
    dif = np.max(abs(coarse-fine))
    print(f"largest change in log ratios, offsets or cycle counts <1e-8")
    assert dif < 1.e-8
    print("PASS")
