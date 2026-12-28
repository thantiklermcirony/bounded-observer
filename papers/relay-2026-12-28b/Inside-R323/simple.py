"""One coherent switch, no readout until k whole ticks. Python 3 + NumPy."""
from math import pi, sin, cos, sqrt, hypot

import numpy as np

assert __debug__, "Run without -O so checks execute."

I = np.eye(2)
Z = np.diag([-1., 1.])
X = np.array([[0., 1.], [1., 0.]])


def closed(m, k, s, sign=1):
    """Complete four-dimensional gate. Collapse the integer phase analytically."""
    N = 2*m*m
    n = N-1
    d = (n*n + N)/(N*N)
    z = sqrt(1+s*s*d)
    w = sign*sqrt(N)
    L = np.block([[n*Z, s*I], [s*I, n*Z+2*w*X]])
    D = s*(n*Z+w*X)/N
    Q = np.block([[-I, D], [D, I]])/z
    U = np.zeros((4, 4), complex)
    for tau in (-1, 1):
        P = (np.eye(4)+tau*Q)/2
        r = sqrt((N+tau*z)**2+s*s*(1-d))
        # Rationalize r-N, avoiding loss of the fractional part when N is large.
        theta = pi*k*((1+s*s+2*tau*N*z)/(r+N))
        U += cos(theta)*P - 1j*(sin(theta)/r)*(L@P)
    return U  # the physical exp(-i kT/2) is omitted


def fock(v):
    """Occupation bits a,b,r,companion. Only the a-r hop is off-diagonal."""
    h = np.zeros((16, 16))
    for i in range(16):
        a, b, r, u = [(i >> j) & 1 for j in range(4)]
        h[i, i] = -a+b+2*r+2*u
        if a != r:
            h[i, i ^ 5] = v*(-1)**b
    return h


def direct(m, k, s, sign):
    """Compare the projector solution with both complete 32-state experiments."""
    n = 2*m*m-1
    T = 2*pi*n/3
    v = sign*3/sqrt(2)*(2*m/n)
    g = pi*s/T
    flat = fock(0)
    switch = g*np.eye(16)
    idx = [1, 4, 17, 20]
    for model in ("A", "B"):
        h = fock(v if model == "B" else 0)
        K = np.block([[flat, switch], [switch, h]])
        initial = np.eye(32)[:, 1]
        assert K[1, 1] == -1
        assert abs(np.linalg.norm(K@initial+initial)-g) < 1.e-13
        e, u = np.linalg.eigh(K)
        U = (u*np.exp(-1j*k*T*e))@u.T
        out = U[:, 1]
        assert abs(np.vdot(out, K@out)+1) < 2.e-10
        assert np.linalg.norm(np.delete(U[:, idx], idx, axis=0)) < 1.e-9
        prob = np.linalg.norm(out[16:])**2
        cost = np.vdot(out[:16], flat@out[:16])+np.vdot(out[16:], h@out[16:])+1
        assert abs(cost) <= 2*g*sqrt(max(0., prob*(1-prob)))+2.e-10
        if model == "A":
            assert abs(prob-sin(pi*k*s)**2) < 2.e-10
        else:
            gate = np.exp(1j*k*T/2)*U[np.ix_(idx, idx)]
            assert np.linalg.norm(gate-closed(m, k, s, sign), 2) < 1.e-9
            if s <= 1 and k*(hypot(1, s)-1) <= .5:
                assert prob <= limit(k, s)+2.e-10


def limit(k, s):
    t = hypot(1, s)
    return (s/t*sin(pi*k*s*s/(t+1)))**2


def run():
    count = 0
    for m in (2, 3, 7, 17):
        for k in (1, 2, 4, 10):
            for s in (0, .488, .5/k, 1.5/k, 2.5/k, 4.5):
                for sign in (-1, 1):
                    direct(m, k, s, sign)
                    count += 1
    print(count, "pairs of complete 32-state evolutions checked, both orientations.")
    print("Full active gate, leakage, energy, dephasing cost and A transfer checked.")
    count = 0
    for k in (1, 2, 3, 4, 7, 12):
        for m in (2, 3, 5, 8, 17, 64, 512):
            for s in np.linspace(0, min(1., sqrt(1/k+.25/k**2)), 61):
                block = closed(m, k, s)[2:, :2]
                assert np.linalg.norm(block, 2)**2 <= limit(k, s)+1.e-10
                count += 1
    print(count, "transfer-block norm checks in the phase-arc regime.")
    print(" k       s       B flip at m=2     B supremum       worst success")
    for k, s in [(1, .488)]+[(k, .5/k) for k in (1, 2, 3, 4, 10, 100)]:
        p = np.linalg.norm(closed(2, k, s)[2:, 0])**2
        b = limit(k, s)
        assert abs(np.linalg.norm(closed(10**6, k, s)[2:, 0])**2-b) < 1.e-11
        if s == .5/k:
            assert b < pi*pi/(256*k**4) < 1/(25*k**4)
        print(f"{k:3d} {s:8.5f}     {p:.9e}   {b:.9e}    {(1+sin(pi*k*s)**2-b)/2:.12f}")
    count = 0
    for k in range(1, 51):
        for p in range(3, 4*k*k+12, 2):
            assert limit(k, p/(2*k)) >= 1/(25*k**4)
            count += 1
    print(count, "higher odd rotations checked against the limiting lower bound.")


if __name__ == "__main__":
    run()
