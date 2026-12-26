"""Finite recoiling spinless charge with two opposite soft modes and one hard mode."""
import os
for key in ("OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS", "OMP_NUM_THREADS"):
    os.environ[key] = "1"

import numpy as np
from math import exp, hypot, sqrt

P = np.array([0.47, 0.27])
ex, ey = np.eye(2)
eta = 0.13
hard = 0.53


def coherent(n, z):
    # Keep the omitted tail's probability in the comparison.
    c = np.empty(n)
    c[0] = exp(-z*z/2)
    for j in range(1, n):
        c[j] = c[j-1]*z/sqrt(j)
    return c


def run(r, n=6, h=9):
    # Cut off each oscillator before squaring the kinetic momentum.
    a = np.diag(np.sqrt(np.arange(1., n)), 1)
    b = np.diag(np.sqrt(np.arange(1., h)), 1)
    f = np.kron(np.kron(a, np.eye(n)), np.eye(h))
    g = np.kron(np.kron(np.eye(n), a), np.eye(h))
    l = np.kron(np.eye(n*n), b)
    I = np.eye(n*n*h)
    nf, ng, nl = (x.T @ x for x in (f, g, l))
    m = r*r
    w = hypot(r, m)
    vx = P[0]*I-r*(nf-ng)+0.21*(l+l.T)
    vy = P[1]*I-hard*nl+eta*r*(f+g+f.T+g.T)
    H = (vx@vx+vy@vy)/2+w*(nf+ng)+hypot(hard, m)*nl
    vals, vecs = np.linalg.eigh(H)
    E, state = vals[0], vecs[:, 0]
    assert vals[1] > E+0.1*r
    v = np.array([state @ x @ state for x in (vx, vy)])
    K = H-E*I

    def energy(x):
        return np.linalg.eigvalsh(K+x[0]*vx+x[1]*vy+(x@x)*I/2)[0]

    def trial(x):
        return x@v+(x@x)/2-energy(x)

    s = 1e-5
    fd = np.array([(energy(s*e)-energy(-s*e))/(2*s) for e in (ex, ey)])
    assert np.linalg.norm(fd-v) < 1e-7
    assert np.linalg.norm(v-P) > 0.03
    approx, occ, direct, bound = [], [], 0., 0.
    for sign, op in ((1, f), (-1, g)):
        u = sign*ex
        D = K-r*sign*vx+(w+r*r/2)*I
        lam = w/r-u@v+r/2
        B = 2*r*lam-trial(-2*r*u)
        assert B > 0 and np.linalg.eigvalsh(2*D-K)[0] >= B-1e-11
        c = v[1]/lam
        t = ey+c*u
        delta = (trial(r*t)+trial(-r*t))/2
        assert 0 < delta < B
        z = r*np.linalg.solve(D, vy @ state)
        amplitude_bound = 2*sqrt(delta/B)
        assert np.linalg.norm(z-c*state) <= amplitude_bound+1e-10
        # Finite oscillator commutators have a top-level correction.
        removed = op @ state
        defect = np.linalg.norm(removed+eta*z)
        assert defect < 1e-6
        target = v[1]/(1-u@v)
        approx.append(coherent(n, -eta*target))
        occ.append(np.linalg.norm(removed))
        direct += np.linalg.norm(removed+eta*target*state)**2
        bound += (eta*(amplitude_bound+abs(target-c))+defect)**2

    inferred = (occ[0]-occ[1])/sum(occ)
    coeff = np.kron(*approx)
    joint = state.reshape(n*n, h)
    fidel = np.linalg.norm(coeff @ joint)**2
    tv = (np.abs((joint*joint).sum(axis=1)-coeff**2).sum()+1-coeff@coeff)/2
    assert tv**2 <= 1-fidel+5e-13 <= direct+1.e-12 <= bound+2.e-12
    return np.array([v[0], inferred, tv, sqrt(max(direct, 0)), sqrt(bound)])


print("Toy oscillator model. P_x = 0.470000. Only the two soft modes enter the ratio.")
print("r         dE/dP_x   inferred  count TV   residual   upper")
rows = []
for r in (0.05, 0.01, 0.002, 0.0004, 0.00008):
    row = run(r)
    print(f"{r:.5f}   {row[0]:.6f}  {row[1]:.6f}  {row[2]:.3e}  {row[3]:.3e}  {row[4]:.3e}")
    rows.append(row)
d = np.array(rows)
assert np.all(np.diff(np.abs(d[:, 0]-d[:, 1])) < 0)
assert np.all(np.diff(d[:, 2]) < 0)
assert abs(d[-1, 0]-d[-1, 1]) < 0.0001
assert np.max(np.abs(run(0.002, n=7, h=11)[:3]-d[2, :3])) < 1.e-6
print("Finite-difference velocity, recoil inequalities and coherent-state bound passed.")
print("Larger basis at r=0.002 changes velocity, inversion and count TV by less than 1e-6.")

