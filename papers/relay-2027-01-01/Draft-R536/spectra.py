"""The cost of labelling the two sides of an event. Exact examples and spectral checks."""
from fractions import Fraction as F
from math import pi,sin,sqrt
import numpy as np

def check_finite(G):
    n=len(G)//2
    t=np.diag(np.repeat([-1.,1.],n))
    w,v=np.linalg.eigh(G)
    assert min(w)>-2e-10
    b=(v*np.sqrt(np.maximum(0,w)))@v.conj().T
    val=np.linalg.eigvalsh(b@t@b)
    opt=(len(G)-sum(abs(val)))/2
    cost=2*np.linalg.norm(b[:n,n:])**2
    assert -2e-9<=opt and cost/2-2e-9<=opt<=cost+2e-9
    return opt,cost

rng=np.random.default_rng(2536)
for i in range(1,33):
    n=2*i
    t=np.exp(2j*pi*np.outer(np.arange(n),rng.uniform(size=i+4)))
    r=rng.uniform(size=i+4); r/=sum(r)
    check_finite((t*r)@t.conj().T)
print("32 complex spectra passed the finite two-sided bounds.")
# A state with three Fourier coefficients 1,2,1 divided by sqrt(6).
def old_read(i):
    def coeff(j): return max(0,2-abs(i-j))
    before=sum(coeff(k)**2 for k in range(0,7))
    return F(before-coeff(1)**2,6)+F((10*coeff(1)+coeff(-1))**2,606)
ages=list(range(-4,5))
hits=[old_read(j) for j in ages]
assert hits==sorted(hits)
assert hits[2:7]==[F(p,606) for p in (1,105,525,602,605)]
total=sum(p if n<0 else 1-p for p,n in zip(hits,ages))
assert total==F(32,101)<F(1,3)
print("Monotone on the launch but not all states:",total,"< 1/3.")
for n in [2,8,32,64]:
    idx=np.arange(-n,n)
    lag=np.abs(idx[:,None]-idx[None,:])
    G=np.choose(np.minimum(lag,3),[1,2/3,1/6,0])
    opt,cost=check_finite(G)
    print(f"Three coefficients, N={n:2d}, optimal unrestricted total {opt:.7f}, square-root cost {cost:.7f}")
    assert opt<float(total)+1e-10
for beta in [.5,.75]:
    for n in [8,32,64]:
        lag=np.subtract.outer(np.arange(2*n),np.arange(2*n))
        opt,cost=check_finite(np.sinc(beta*lag))
        print(f"Flat band {beta}, N={n:2d}, optimal unrestricted total {opt:.7f}, square-root cost {cost:.7f}")
# On a cyclic n-point grid, the exact chord energy is sum k(n-k)/n times mass.
for n in (7,16,31,128):
    z=np.exp(2j*pi*np.arange(n)/n)
    x=rng.standard_normal((n,3))+1j*rng.standard_normal((n,3))
    def energy(x):
        out=np.zeros((n,n))
        np.divide(np.linalg.norm(x[:,None,:]-x[None,:,:],axis=2)**2,
                  abs(z[:,None]-z[None,:])**2,out=out,where=~np.eye(n,dtype=bool))
        mass=(abs(np.fft.fft(x,axis=0)/n)**2).sum(axis=1)
        k=np.arange(n)
        np.testing.assert_allclose(out.mean(),np.dot(mass,k*(n-k)/n),rtol=2e-12)
        return out.mean()
    assert energy(x)>=energy(np.linalg.norm(x,axis=1)[:,None])
print("Cyclic chord identity and norm contraction at grid sizes 7, 16, 31, 128.")
