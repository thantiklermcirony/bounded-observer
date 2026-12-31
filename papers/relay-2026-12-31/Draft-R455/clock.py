"""R455. A clock with embedded swaps and explicit coherent readouts.
Python 3.11.9, NumPy, SciPy. Work in the commuting free interaction picture.
"""
import os
for key in ("OPENBLAS_NUM_THREADS", "OMP_NUM_THREADS", "MKL_NUM_THREADS"):
    os.environ[key] = "1"
from math import pi, sin, sqrt, exp, asin
import numpy as np
from scipy.linalg import eigh_tridiagonal, expm
from scipy.stats import binom


def clock(L):
    j = np.arange(1,L+1)
    w = np.sqrt(j*(L+1-j))/L
    e, Q = eigh_tridiagonal(np.zeros(L+1), w)
    assert abs(max(abs(e))-1) < 1e-12

    def evolve(t):
        return (Q*np.exp(-1j*t*e)) @ Q.T
    return w, evolve


def direct():
    # Two ports with two private cells. Direct clock x register Hamiltonian.
    h, L = 2, 6
    w, U = clock(L)
    A = np.zeros(((L+1)*16,)*2)
    perm = np.arange(16)
    maps = [perm]
    energy = np.tile([x.bit_count() for x in range(16)], L+1)
    for j in range(1,L+1):
        gate = np.arange(16)
        if j in (h,2*h):
            i = j//h-1
            f = ((gate >> i) ^ (gate >> (i+2))) & 1
            gate ^= (f << i) | (f << (i+2))
        A[16*j+gate,16*(j-1)+np.arange(16)] = w[j-1]
        maps.append(gate[maps[-1]])
    A = A+A.T
    assert not np.any(A*(energy[:,None]-energy[None,:]))
    H = np.zeros_like(A)
    for j,p in enumerate(maps):
        H[16*j+p,16*j+np.arange(16)] = 1
    for t in [0.,1.4,4.2,L*pi/2]:
        ref = H @ np.kron(U(t),np.eye(16)) @ H.T
        assert np.linalg.norm(expm(-1j*A*t)-ref)<1e-10
    print("Direct 112-dimensional generator matched at four times. Energy preserved.")


def reads(n,h,offset):
    L = (n+1)*h
    T = pi*L/2
    _, U = clock(L)
    all_high = 2**n-1
    # Rows j are the clock positions. For fixed uniform input x, the system
    # at each j has unique basis state F_j(x, all_high). Columns are copies.
    # All initial x are averaged as an incoherent mixture.
    state = np.zeros((L+1,2**n,2**n),complex)
    state[0,:,0] = 1
    positions = np.arange(L+1)
    last = 0
    for i in range(n):
        s = h*(i+1)
        mu = s+h*offset
        t = L*asin(sqrt(mu/L))
        step = U(t-last)
        state = (step @ state.reshape(L+1,-1)).reshape(state.shape)
        plain = abs(U(t)[:,0])**2
        assert np.max(abs(plain-binom.pmf(positions,L,mu/L))) < 1e-10
        if offset >= 1/3:
            assert plain[:s+1].sum() <= exp(-2*h*h/(9*L))+1e-10
        # Apply one controlled copy, not a measurement of the clock.
        for x in range(2**n):
            start = 0 if (x>>i)&1 else s
            rows = state[start:,x,:]
            rows[:] = rows[:,np.arange(2**n)^(1<<i)]
        last = t
    state = (U(T-last)@state.reshape(L+1,-1)).reshape(state.shape)
    assert abs((abs(state)**2).sum()/2**n-1)<1e-10
    perfect = U(T)[L,0]
    assert abs(abs(perfect)-1)<1e-10
    prob_err = 1-(abs(state[:,:,all_high])**2).sum()/2**n
    target = np.zeros_like(state)
    target[L,:,all_high] = perfect
    dist = np.linalg.norm(state-target)/sqrt(2**n)
    bound = 2*T*exp(-h*h/(9*L))
    if offset >= 1/3:
        assert prob_err <= dist+1e-10 and dist <= bound+1e-10
    return max(0,prob_err),dist,bound


if __name__ == "__main__":
    direct()
    print("Three fresh uniform inputs. Worst of three legal read schedules.")
    print("Spacing    copy error     vector norm     norm ceiling")
    for h in [1,2,4,8,16,32,64]:
        cases = [reads(3,h,o) for o in [1/3,.5,2/3]]
        print(f"{h:5d}   {max(c[0] for c in cases):12.8f}   "
              f"{max(c[1] for c in cases):12.8f}   {min(2,cases[0][2]):12.8f}")
    print(f"Earlier than the window, h=16, error {reads(3,16,-.5)[0]:.8f}.")
    c,d,bound = reads(1,180,1/3)
    assert 0 < d < bound < .1
    print(f"One input, spacing 180. Joint vector norm {d:.3g} <= {bound:.4g}.")
    print("Analytic ceiling only, without any large clock matrices.")
    for n in (10,100,1000):
        h = int(np.ceil(54*(n+1)*np.log(n+1)))
        L = h*(n+1)
        print(f"N={n} levels={L+1} T={pi*L/2:.2f} bound={pi*L*exp(-h*h/(9*L)):.4g}")
