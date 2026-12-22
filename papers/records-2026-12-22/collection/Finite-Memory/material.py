"""Homogeneous Einstein, tilted material memory and reciprocal scalar dynamics.
Run python -B material.py. NumPy and SciPy. Units 8*pi*G=1.
Corrected constraint equations are diagnostics only.
"""
import math

import numpy as np
from scipy.integrate import solve_ivp

KAPPA = 24.
INERTIA = 1.
START = .04
STOP = .14


def gate(T):
    x = 2*(T-START)/(STOP-START)-1
    if abs(x) >= 1:
        return 0., 0.
    d = 1-x*x
    g = math.exp(1-1/d)
    return g, -4*x*g/(d*d*(STOP-START))


def model(y, eta, frozen_clock=False):
    # Metric -dt^2+A^2 dZ^2+B^2 exp(Z)(dx^2+dy^2), z=Z+d, m=g=P=1.
    A, B, H, K, d, v, T, c, chi, h, q, pi, tau, area, source = y
    theta = H+2*K
    u = 1/A
    s = math.sqrt(u*u-v*v)
    beta = -v/u
    gamma = u/s
    f = math.exp(d)/(B*B)
    n = eta*f*s
    F, Ft = gate(T)
    M = pi*pi/(2*INERTIA)+KAPPA*F*(q-chi)**2/2
    Mt = KAPPA*Ft*(q-chi)**2/2
    Mchi = KAPPA*F*(chi-q)
    rho = n*M
    Q = rho*gamma*gamma/(s*s)
    dv = (u*u - f - f*f - theta*v
          + Q*H*(2*beta*u+beta*beta*v)
          + n*gamma*beta*(Mt*c+Mchi*h)/s)/(1+Q)
    V = chi*chi/2
    rhs = (
        A*H, B*K,
        1.5*u*u - f*f/2 + V + rho*(gamma*gamma*beta*beta+.5) - theta*H,
        .5*u*u + f + f*f/2 + V + rho/2 - theta*K,
        v, dv, c, -theta*c - (0. if frozen_clock else n*Mt),
        h, -theta*h-chi-n*Mchi, pi/(INERTIA*gamma), Mchi/gamma,
        1/gamma, F/gamma, F*chi/gamma,
    )
    energy = .5*(v*v+c*c+h*h+u*u+2*f+f*f)+V+rho*gamma*gamma
    ham = 2*H*K + K*K - .75*u*u - energy
    mom = H-K-v+rho*gamma*gamma*beta/u
    return rhs, (ham, mom, beta, rho, gamma*c, M)


def run(eta, sign=1, tol=1e-12, frozen_clock=False):
    chi = sign*.08
    H0 = math.sqrt(13/12+chi*chi/6)
    y0 = [1., 1., H0, H0, 0., 0., 0., 1., chi, 0., 0., 0., 0., 0., 0.]

    def rhs(t, y):
        return model(y, eta, frozen_clock)[0]

    def opens(t, y):
        return y[6]-START

    def closes(t, y):
        return y[6]-STOP

    grid = np.linspace(0., 1.5, 1501)
    sol = solve_ivp(rhs, (0., grid[-1]), y0, method="DOP853", rtol=tol,
                    atol=.005*tol, t_eval=grid, dense_output=True,
                    events=(opens, closes), max_step=.006)
    assert sol.success and all(len(z) == 1 for z in sol.t_events)
    y = sol.y
    Hres, Mres, beta, density, clockrate, M = np.array(
        [model(z, eta, frozen_clock)[1] for z in y.T]).T
    errors = np.max(abs(Hres)), np.max(abs(Mres))
    if frozen_clock:
        return errors
    assert min(clockrate) > 0 and max(abs(beta)) < 1
    a, b = [item[0] for item in sol.t_events]
    inside = sol.sol(np.linspace(a, b, 2001))
    low = np.min(sign*inside[8])
    high = np.max(sign*inside[8])
    duration = inside[12,-1]-inside[12,0]
    after = grid > b+.01
    assert np.ptp(y[11,after]) < 1e-10
    kinetic = y[11,-1]**2/(2*INERTIA)
    assert np.max(np.abs(M[after]-kinetic)) < 1e-10
    read = sign*y[11,-1]
    gain = KAPPA*y[13,-1]
    angle = math.sqrt(KAPPA/INERTIA)*duration
    assert low > 0 and angle < math.pi/2
    lower = low*math.cos(angle)*gain
    upper = high*gain
    assert lower <= read <= upper
    assert abs(read-KAPPA*sign*y[14,-1]) <= upper*(1-math.cos(angle))
    # Delayed finite difference of the material coordinate.
    delayed = INERTIA*(y[10,-1]-y[10,-501])/(y[12,-1]-y[12,-501])
    assert abs(delayed-y[11,-1]) < 1e-11
    return y, (duration, max(density), max(abs(beta)), lower, read, upper,
               delayed, *errors)


if __name__ == "__main__":
    print("eta duration max_rest_density max_speed lower +pi upper delayed_pi max_Herr max_Merr")
    for eta in (0., .1, 1., 3.):
        y, row = run(eta)
        print(f"{eta:4g}", *(f"{z:.8g}" for z in row))
        assert max(row[-2:]) < 1e-8
    neg, _ = run(3., -1)
    neg[8:12] *= -1
    neg[14] *= -1
    parity = np.max(abs(neg-y))
    coarse, _ = run(3., tol=1e-9)
    drift = np.max(abs(coarse-y))
    print("bit symmetry defect, tolerance change", parity, drift)
    assert parity < 1e-10 and drift < 1e-6
    bad = run(3., frozen_clock=True)
    print("omit reciprocal clock force, max Hamiltonian, momentum defects", *bad)
    assert bad[0] > .15
