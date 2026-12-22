"""Deterministic checks for Observer.md. Run python -B observer.py.
Requires local flow.py, NumPy and SciPy. The fields are classical inputs.
"""
import math

import numpy as np
from scipy.interpolate import CubicSpline
from scipy.integrate import simpson

from flow import integrate


def position():
    print("P, raw speed, delayed speed, delayed speed with one extra factor 1/P")
    for P in (3., 10., 100., 1000.):
        g = math.sqrt(1.5)*P**2  # a=w=1, P*b0=g
        H = math.sqrt(2/3 + P**2/2)
        stop = math.log1p(H/g)
        U, _, _, y, raw, *_ = integrate(P/2, P/2, g, homothety=True, stop=stop)
        N = np.linspace(0., stop, y.shape[1])
        t = np.expm1(N)/H
        R = np.exp(N)/H
        A = np.exp(y[0]+N)/U
        transverse = np.exp(P*y[3]-y[1]-y[2]-2*N)/U
        c = y[8]/R
        density = transverse/A
        shift = np.log(density/c)/P
        assert np.max(abs(shift-y[3])) < 1e-10
        # Independently differentiate the logarithms using the rates.
        h = y[4:7]/R
        v = y[7]/R
        Jlog = P*v - h.sum(axis=0)
        clog = -h.sum(axis=0)
        corrected = -A*(v - (Jlog-clog)/P)
        assert max(abs(corrected)) < 1e-10
        velocity = CubicSpline(t, v)

        def delayed(fraction):
            return A[-1]*(velocity((1-fraction)/g)-v[-1])

        print(f"{P:5.0f} {raw[-1]:12.7f} {delayed(.5):13.7f} {delayed(1/P):13.7f}")
    limit = math.sqrt(1.5)/math.cosh(1)**2
    print("last-column limit", limit)
    assert abs(delayed(1/P)-limit) < .002


def exposure(stop, tol):
    # Loose optimum J=w=g=1, alpha=2, hbar=L=mu=1.
    P = (2/3)**.25
    U, H, _, y, *_ = integrate(P/2, P/2, homothety=True,
                              stop=stop, tolerance=tol)
    assert U == 1.
    N = np.linspace(0., stop, y.shape[1])
    # Recover c from clock conservation to avoid a tiny late-time variable.
    scaled = np.exp(-y[:3].sum(axis=0))
    assert np.max(abs(scaled - y[8]*H*np.exp(2*N))) < 1e-5
    shape = CubicSpline(N, scaled)
    k = P**2+2
    slope = math.sqrt(k)/2
    gamma = slope**-3
    W = .75*P*P
    Lgeom = math.sqrt(3)*H/math.sqrt(W+.5)
    energy = P**2/(2*(k-1)) * 1/P**2
    cmax = Lgeom**3 * (2*(1+k*energy/P**2))**(2/k)
    end = math.expm1(stop)/H
    values = []
    for t in (2., 20., 200., 2000.):
        # Positive kernel min(u-t,t) c(u) du, broken at 2t.
        def part(start, finish):
            n = np.linspace(math.log1p(H*start), math.log1p(H*finish), 4097)
            u = np.expm1(n)/H
            return simpson(np.minimum(u-t, t)*shape(n)*np.exp(-2*n)/H, x=n)

        I = part(t, 2*t) + part(2*t, end)
        tail = t*cmax*math.exp(-2*stop)/(2*H)
        elementary = (1/(1+H*t) - 1/(1+2*H*t))/(2*H*H)
        assert elementary < I + tail and I < cmax*elementary
        normalized = 4*t*I/gamma
        # Optimal norm-limited success, and the mean-budget infimum for 75%.
        success = (1+math.sin(min(math.pi/2, I)))/2
        energy75 = (1-math.sqrt(.75))/I
        values.append((t, I, tail, normalized, success, energy75))
    return np.array(values)


def blocks():
    # Two-level active blocks in the interaction picture. E=mu=hbar=1.
    # Test trace distance 1/2. The optimal equal-prior success is 3/4.
    target = math.pi/6
    print("blocks, cost, excess cost, largest energy level, max mean, trace distance")
    optimum = 1-math.cos(target)
    prev = math.inf
    for steps in (1, 8, 64, 512):
        dtheta = target/steps
        cost = peak = mean = 0.
        pair = np.array([[1., 1.], [0., 0.]])
        for j in range(1, steps+1):
            theta = j*dtheta
            k0 = .5/math.cos(theta/2)**2
            k1 = .5/math.sin(theta/2)**2
            peak = max(peak, k1)
            mean = max(mean, np.max([k0, k1] @ (pair*pair)))
            amount = dtheta*math.sin(theta)
            cost += amount
            angle = amount*math.sqrt(k0*k1)/2
            signs = np.array([1., -1.])
            off = np.stack([-pair[1], pair[0]])
            pair = math.cos(angle)*pair + math.sin(angle)*off*signs
            mean = max(mean, np.max([k0, k1] @ (pair*pair)))
        delta = pair @ np.diag([1., -1.]) @ pair.T
        dist = sum(abs(np.linalg.eigvalsh(delta)))/2
        print(f"{steps:5d} {cost:12.9f} {cost-optimum:12.9f} {peak:13.4f}"
              f" {mean:10.8f} {dist:10.8f}")
        assert optimum < cost < prev
        assert abs(mean-1) < 1.e-11 and abs(dist-.5) < 1.e-11
        prev = cost
    print("limiting cost", optimum)


if __name__ == "__main__":
    position()
    coarse = exposure(14., 2e-11)
    fine = exposure(17., 2e-12)
    print("t, exposure, tail bound, ratio to asymptote, norm success, E75")
    for t, I, tail, ratio, success, E75 in fine:
        print(f"{t:4.0f} {I:14.10g} {tail:10.2e} {ratio:11.8f}"
              f" {success:11.8f} {E75:14.8f}")
    difference = np.max(abs(coarse[:, 1]/fine[:, 1]-1))
    print("max relative change with horizon and tolerance", difference)
    assert difference < 1e-4 and abs(fine[-1, 3]-1) < .005
    blocks()
