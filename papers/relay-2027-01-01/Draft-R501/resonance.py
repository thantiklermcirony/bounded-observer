"""Challenges for Forward.md and Intervals.md. All devices are synthetic."""
from math import comb
import numpy as np
from scipy.linalg import expm
from forward import (I, X, Y, Z, Device, check, adj, first_relation, reset_example,
                     four_axes, classical_cycle, rotation)

def fixed(d,j,m):
    # Positive pulse, two sharp end reads. The sign-weighted sum over first
    # outcomes is propagated linearly. It is not itself a physical state.
    A = d.A
    w = (A @ d.rho + d.rho @ A)/2
    P = (np.eye(len(A))-1j*A)/np.sqrt(2)
    for i in range(1,m+1):
        w = d.advance(w)
        if i == j:
            w = P @ w @ adj(P)
    return np.trace(A @ w).real

def prefix(d,r):
    scores = []
    for _ in range(1+comb(r-1,2)):
        scores.append(d.trial(2,pulse=True))
        w = (d.rho + d.A @ d.rho @ d.A)/2
        d = Device(d.A,d.advance(w),d.kraus)
    return scores

def test_prefix():
    for name,d in [('Pauli',Device(X,I/2,(adj(rotation(2*np.pi/3)),))),
                   ('classical',classical_cycle()),
                   ('biased three',reset_example(True)),('biased four',four_axes(True))]:
        d.validate()
        g = np.array([d.trial(m) for m in range(10)])
        S = first_relation(g)
        r = len(S)
        for j in range(1,r):
            b = np.linalg.solve(np.linalg.matrix_power(S,j+1),np.eye(r)[0])
            baseline = [d.trial(m,discard=j) for m in range(j+1,j+r+1)]
            pulsed = [fixed(d,j,m) for m in range(j+1,j+r+1)]
            check(b@baseline,b@pulsed,"positive pulse extrapolation")
        if name != 'classical':
            check(fixed(d,1,2)-g[1]**2,d.trial(2,pulse=True),"positive pulse signal")
            s = prefix(d,r)
            if r==3:
                check(s,np.full(len(s),s[0]),"stable three-axis signal")
            else:
                assert abs(s[0])>0.2 and max(s)-min(s)>0.2
            print(name,"pulse after prefixes"," ".join("%.6f"%(0 if abs(x)<1e-10 else x) for x in s))
    print("Positive pulses and forgotten reads agree after extrapolation.")
    a = np.array([1,1,1,-1])
    rows = np.array([np.roll(a,-j) for j in range(4)])
    w = np.array([1,5,1,1])/8
    assert np.linalg.matrix_rank(rows)==4
    assert len(first_relation(rows@(a*w)))==2
    print("Nonstationary false rank 2, actual orbit rank 4.")

def test_intervals():
    theta = np.sqrt(2)
    Q = np.kron(Z,I)
    H0 = theta*(Q-np.kron(I,Z))/2
    x,y = np.eye(4)[:,[0,3]].T
    v = (x+y)/np.sqrt(2)
    H1 = H0+2*np.pi*np.outer(v,v)
    for m in range(-5,6):
        check(expm(1j*m*H0),expm(1j*m*H1),"same full unitary tick")
    for H,target in [(H0,1),(H1,-1)]:
        state = expm(.5j*H)@x
        check(state.conj()@Q@state,target,"opposite half-tick occupations")
    print("One hidden spin. Eleven integer ticks agree, half-tick signs are opposite.")
    # The same generator directions can offer a unique scale or periodic aliases.
    P = np.diag([0.,1.,2.])
    check(expm(.2j*P),expm((.2+2*np.pi)*1j*P),"integer spectrum alias")
    P[-1,-1] = np.sqrt(2)
    assert np.linalg.norm(expm(.2j*P)-expm((.2+2*np.pi)*1j*P))>1
    print("Integer spectrum admits the added period, irrational gap rejects it.")

if __name__=="__main__":
    test_prefix()
    test_intervals()
