"""R452 synthetic checks. Unit duration. No inputs or saved state."""
import os
for name in ("MKL_NUM_THREADS","OPENBLAS_NUM_THREADS","OMP_NUM_THREADS"):
    os.environ[name] = "1"
import numpy as np
from math import exp, log1p, pi


def check(ok):
    if not ok:
        raise ArithmeticError("Supply check failed")


def ell(x):
    return -np.log1p(-x)


def profile(h, p):
    return -h*log1p(-p/h)


def floor(p, c):
    low, high = p, 1.
    check(c >= ell(p)/pi)
    for _ in range(50):
        h = (low+high)/2
        if profile(h,p)+ell(p) > 2*pi*c:
            low = h
        else:
            high = h
    return high


def trials():
    # Exact evolution by batch diagonalization on a finite set of offsets.
    rng = np.random.default_rng(452)
    W, L = 14., 2.
    offsets = np.linspace(-W,W-L,1025)
    cases = 0
    for d in (2,3,4):
        for m in (1,2,3):
            # Basis is ready first, then one orthogonal departing sector per
            # mode. Here m counts departing sectors, independent of the source.
            n = d*(1+m)
            R = np.linspace(0,9,d)
            lab = np.r_[0.,np.linspace(0,L,m)]
            energies = np.repeat(lab,d)+np.tile(R,1+m)
            start = np.eye(n)[:,:d]
            projection = np.diag(np.repeat(np.r_[0.,np.ones(m)],d))
            for g in (.05,.41,1.3):
                v = rng.normal(size=(n,n))+1j*rng.normal(size=(n,n))
                v += v.T.conj()
                v *= g/np.linalg.norm(v,2)
                coupling = np.linalg.norm(v[d:,:d],2)
                H = v[None,:,:]+np.diag(energies)+offsets[:,None,None]*projection
                x, U = np.linalg.eigh(H)
                Y = U @ (np.exp(-1j*x)[:,:,None]*(U.conj().transpose(0,2,1) @ start))
                probs = (abs(Y[:,d:,:])**2).sum(axis=1)
                check(np.max(abs((abs(Y)**2).sum(axis=1)-1)) < 1e-11)
                gap = energies[d:][None,:,None]+offsets[:,None,None]-R
                check(np.max((abs(gap*Y[:,d:,:])**2).sum(axis=1)) <= 4*g*g+1e-11)
                check(np.all(probs < 1))
                # Sampled trapezoids on this finite interval cannot certify
                # the all-real-line integral or approximate its tail.
                integrals = np.trapezoid(ell(probs),offsets,axis=0)
                check(np.max(integrals) < 2*pi*coupling**2+1e-10)
                w = rng.random(d)
                w /= sum(w)
                mixed = probs @ w
                check(np.all(ell(mixed) <= ell(probs) @ w + 1e-12))
                r = 4*g
                for sign in (1,-1):
                    distance = offsets if sign==1 else -offsets-L
                    allowance = R if sign==1 else R[-1]-R
                    h = (allowance[None,:]>=distance[:,None]-r) @ w
                    check(np.all(mixed <= h+(1-h)*.25+1e-11))
                cases += len(offsets)*d
    print(cases,"energy-conditioned probabilities. Norm, tail and finite-integral checks passed.")


def single():
    print("Two levels. Finite symmetric interval. Integral divided by 2 pi v^2.")
    a = np.linspace(0.,4000.,160001)
    for v in (.3,.8,1.4):
        y = np.sqrt(v*v+(a/2)**2)
        P = (v*np.sin(y)/y)**2
        ratio = np.trapezoid(ell(P),a)/(pi*v*v)
        check(.999 < ratio < 1.)
        print(f"v = {v:.1f}    {ratio:.7f}")


def joint():
    p = 1-exp(-1)-.02
    print("Mean one, error 0.02. Required response %.7f, minimum v^2/W coefficient %.7f." %
          (p,ell(p)/pi))
    print("v^2/W   lower limit on mean energy/W with unlimited headroom")
    for c in (.305,.35,.4,.6,1.):
        ans = floor(p,c)
        check(abs(profile(ans,p)+ell(p)-2*pi*c)<1e-10)
        print(f"{c:.3f}   {ans:.7f}")
    # Test the conditional convexity step for general portions, independent
    # of dynamics. The first group has probability at most u.
    rng = np.random.default_rng(13)
    for _ in range(2000):
        eta = rng.uniform(.1,.9)
        u = rng.uniform(.01,eta*.9)
        pr = (eta-u)/(1-u)
        h = rng.uniform(pr+.001,1.)
        a = rng.uniform(max(0,(eta-h)/(1-h)),u)
        b = rng.uniform((eta-(1-h)*a)/h,1.)
        check((1-h)*ell(a)+h*ell(b)+1e-11 >= ell(u)+profile(h,pr))
    print("2000 conditional convexity checks passed. No physical measurements.")


if __name__ == "__main__":
    trials()
    single()
    joint()
