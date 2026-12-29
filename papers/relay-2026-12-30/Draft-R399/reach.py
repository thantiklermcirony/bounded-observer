"""R399. Direct spin calculations and independently computed projection errors."""
import numpy as np
from math import comb, pi
from scipy.linalg import expm
from functools import reduce

I = np.eye(2)
X = np.array([[0.,1.],[1.,0.]])
Y = np.array([[0.,-1j],[1j,0.]])
Z = np.diag([1.,-1.])

def near(a, b, tol=3e-10):
    np.testing.assert_allclose(a, b, atol=tol, rtol=0)

def op(n, sites):
    return reduce(np.kron, [sites.get(i, I) for i in range(n)])

def recurrence(freq, weights):
    n = len(freq)
    prev = np.zeros(n)
    v = np.sqrt(weights)
    b = [0.]
    for _ in range(n-1):
        w = freq * v - b[-1]*prev
        near(v @ w, 0)
        b.append(np.linalg.norm(w))
        prev, v = v, w/b[-1]
    return np.array(b[1:])

def tail(freq, weights, d, t):
    col = np.exp(-1j*freq*t)*np.sqrt(weights)
    mat = np.vander(freq/dmax(freq), d, increasing=True)*np.sqrt(weights)[:,None]
    return np.linalg.norm(col - mat @ np.linalg.lstsq(mat,col,rcond=None)[0])**2

def dmax(a):
    return max(1., float(np.max(abs(a))))

def direct(freq, weights):
    n = len(freq)
    b = recurrence(freq, weights)
    H = sum(c*op(n,{i:Y,i+1:X})/2 for i,c in enumerate(b))
    S = op(n,{0:X})
    for t in (0., .36, 1.13, 2.49, pi):
        U = expm(-1j*t*H)
        A = U @ S @ U.conj().T
        near(np.trace(S@A)/len(A), weights @ np.cos(freq*t))
        # Tracing out site 1 removes the whole perturbation.
        near(A[:len(A)//2,:len(A)//2]+A[len(A)//2:,len(A)//2:],0.)
        for d in range(1,n):
            B = op(n,{d:Y})
            actual = np.linalg.norm(B@A-A@B)**2/(4*len(A))
            near(actual,tail(freq,weights,d,t))
        near(tail(freq,weights,n,t),0)
    return 5*(n-1)

def binomial(k, b):
    return np.arange(-k,k+1,2)*b, np.array([comb(k,i) for i in range(k+1)])/2**k

def main():
    rng = np.random.default_rng(399)
    total = 0
    for n in range(2,8):
        pos = rng.uniform(.01,.15,n//2) + np.arange(1,n//2+1)
        w = rng.uniform(.25,.8,n//2)
        freq = np.r_[-pos[::-1], np.zeros(n%2), pos]
        wt = np.r_[w[::-1], np.ones(n%2), w]
        total += direct(freq, wt/wt.sum())
    print(f"Uneven spectra, 2 to 7 atoms. {total} direct commutators hit the bound.")
    print("All 30 remote reduced perturbations vanish after tracing out site one.")
    checks = 0
    for k in range(1,13):
        freq,wt = binomial(k,1.)
        j = np.arange(1,k+1)
        near(recurrence(freq,wt),np.sqrt(j*(k+1-j)),tol=2e-9)
        for t in (.2,.7,1.4):
            for d in range(1,k+1):
                s = np.sin(t)**2
                expected = sum(comb(k,i)*s**i*(1-s)**(k-i) for i in range(d,k+1))
                near(tail(freq,wt,d,t),expected,2e-8)
                checks += 1
    print(f"{checks} binomial tails matched independent polynomial projections.")
    print("Squared ceiling k=4, t=pi/4:", " ".join(f"{tail(*binomial(4,1.),d,pi/4):.4f}" for d in range(1,6)))
    h,delta,nu,omega = .06,1e-10,1.,2.
    for extra in (0.,1e-5,.0004,.02):
        f = np.array([-2.,-1.,1.,2.])
        w = np.array([extra,1-extra,1-extra,extra])/2
        eps = np.sqrt(w@(f*f-nu**2)**2)
        for err1 in (-delta,delta):
            for err2 in (-delta,delta):
                C1,C2 = w@np.cos(h*f)+err1,w@np.cos(2*h*f)+err2
                cap = (6-8*C1+2*C2)/h**4-4*nu**2*(1-C1)/h**2+nu**4
                cap += delta*(10/h**4+4*nu**2/h**2)
                bound = np.sqrt(cap)+h**2*omega**4/12
                assert bound >= eps
                for t in (.2,1.,3.):
                    assert tail(f,w,2,t) <= (min(t*t/2,t/nu)*eps)**2 + 2e-12
    print("16 adverse two-delay error patterns bounded the residual. 48 time checks passed.")

if __name__ == "__main__":
    main()
