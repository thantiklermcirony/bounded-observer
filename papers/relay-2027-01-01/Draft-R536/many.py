"""Finite tests of the stationary record bounds and the large-copy coefficient."""
import numpy as np
from itertools import product
from math import pi, sqrt
from scipy.linalg import toeplitz

def root(a):
    s,u=np.linalg.eigh(a)
    assert min(s)>-1e-10
    return (u*np.sqrt(np.maximum(s,0)))@u.conj().T

def trnorm(a):return sum(np.linalg.svd(a,compute_uv=False))

def pair(a,b):return trnorm(root(a)@root(b))

def optimum(a,b):
    return (np.trace(a+b).real-sum(abs(np.linalg.eigvalsh(a-b))))/2

def tensor(a,k):
    b=a
    for i in range(k-1):b=np.kron(b,a)
    return b

rng=np.random.default_rng(53601)
tests=0
for dim, power, n in product([2,3,4], range(1,4),range(1,6)):
    r=rng.normal(size=(dim,dim))+1j*rng.normal(size=(dim,dim))
    rho=r@r.conj().T;rho/=np.trace(rho)
    # Full rank, noncommuting translates under one chosen diagonal step.
    angles=rng.normal(size=dim)
    def state(j):
        x=np.exp(1j*j*angles)
        return rho*x[:,None]*x.conj()[None,:]
    def mix(a,b):
        return sum(tensor(state(j),power) for j in range(a,b))
    err=optimum(mix(-n,0),mix(0,n))
    costs=[]
    for j in range(1,2*n):
        overlap=pair(rho,state(j))**power
        count=min(j,2*n-j)
        costs.append(count*overlap)
        assert count*overlap**2/2<=err+1e-9
        assert count*(1-sqrt(max(0,1-overlap**2)))<=err+1e-9
    assert err<=sum(costs)+1e-9
    tests+=1
print(tests,"finite mixed-state tests passed for 1, 2 and 3 independent records.")
# Consecutive overlaps rho_j = r^|j|. The largest nontrivial lag is 1.
r=.7
for copies in [1,2,4,8,12,16]:
    v=r**copies
    n=48
    G=toeplitz(v**np.arange(2*n))
    b=root(G)
    err=optimum(b[:,:n]@b[:,:n].T,b[:,n:]@b[:,n:].T)
    phases=np.arange(4096)*2*pi/4096
    f=(1-v*v)/(1-2*v*np.cos(phases)+v*v)
    mass=abs(np.fft.fft(np.sqrt(f))/len(f))**2
    s=np.dot(abs(np.fft.fftfreq(len(f))*len(f)),mass)
    D=2*v*v/(1-v*v)**2
    assert err<=s+1e-9 and D/(4*max(f))<=s+1e-9 and s<=D/(4*min(f))+1e-9
    print(f"Copies {copies:2d}. Finite minimum {err:.9f}, monotone estimate {s:.9f}, ratios to leading term {err/(.5*v*v):.6f}, {s/(.5*v*v):.6f}")
    if copies>=12:assert abs(err/(.5*v*v)-1)<.001
# Spectral density 1+2 sum b_m cos(2^m angle), b_m=B*2^(-m/4).
u=2**(-.25)
B=(1/u-1)/4
assert abs(2*B*u/(1-u)-.5)<1e-12
for copies in [1,2,3,4]:
    coeff=lambda j: (B*u**j)**copies
    energy=lambda m: sum(2*2**j*coeff(j)**2 for j in range(1,m+1))
    ratio=2*u**(2*copies)
    observed=2**31*coeff(31)**2/(2**30*coeff(30)**2)
    assert abs(observed-ratio)<1e-10
    print(f"Copies {copies}. Successive energy term ratio {ratio:.6f}. Sum through 64 harmonics {energy(64):.10g}.")
    if copies>2:assert abs(energy(256)-2*B**(2*copies)*ratio/(1-ratio))<1e-12
print("Lacunary family. First finite total at three independent records.")
