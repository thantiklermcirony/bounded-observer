"""Fit the optimal diagonal phases and certify objective brackets over the rationals.

Python 3.11 + NumPy. Defaults run the built-in checks. Example:
  python cayley.py --x 0 1 2 --p 1 1 1
Decimal inputs and fractions are read as exact rationals. Weights are normalized.
The numerical search is separate from the exact certificate. Failure of the
search or a pivot test is reported as such, never as evidence of optimality.
"""
import argparse
from fractions import Fraction as Q
import numpy as np


def cayley(x):
    diff = x[:,None]-x[None,:]
    return (1+1j*diff)/(1-1j*diff)


def fit(x,p):
    """Track the maximizer from the aligned spectrum. Every accepted step
    requires a dual check, since stationary phases alone can be misleading.
    """
    n = len(p)
    if n == 1:
        return np.ones(1,complex)
    free = np.arange(n) != np.argmax(p)
    v = np.sqrt(p)
    theta = np.zeros(n)
    scale = 0.
    jump = min(1.,0.4/max(1.,np.ptp(x)))
    attempts = 0
    while scale < 1.:
        attempts += 1
        if attempts>1800 or jump<1e-18:
            raise ArithmeticError("Phase continuation stalled")
        t = min(1.,scale+jump)
        Z = cayley(t*x)
        K = v[:,None]*Z*v[None,:]
        trial = theta.copy()
        for _ in range(40):
            a = np.exp(1j*trial)
            M = np.conj(a)[:,None]*Z*a[None,:]
            row = M@p
            grad = row.imag*v
            if np.max(np.abs(grad)) < 6e-16:
                break
            h = np.diag(row.real)-v[:,None]*M.real*v[None,:]
            try:
                direction = np.linalg.solve(h[free][:,free],grad[free])
            except np.linalg.LinAlgError:
                break
            trial[free] += direction/v[free]
        L = np.diag(row.real)-K
        if np.max(np.abs(grad)) < 6e-16 and np.linalg.eigvalsh(L)[0]>-3e-14:
            theta = np.angle(a)
            scale = t
            jump *= 1.45
        else:
            jump *= 0.4
    return np.exp(1j*theta)


# Gaussian rationals are represented by pairs. No binary floating point
# is used from unit_circle through exact_bracket, except for selecting
# the rational input parameters for each trial phase.
def unit_circle(t):
    return ((1-t*t)/(1+t*t),2*t/(1+t*t))


def rational_phase(z):
    sign = 1 if z.real>=0 else -1
    t = Q(float(sign*z.imag/(1+sign*z.real))).limit_denominator(2**34)
    a,b = unit_circle(t)
    return sign*a,sign*b


def mul(a,b):
    x,y = a
    s,t = b
    return x*s-y*t, x*t+y*s


def adj(a):
    return a[0],-a[1]


def positive_definite(M):
    # Test every pivot of the Hermitian Schur complements exactly.
    n = len(M)
    A = [list(row) for row in M]
    for k in range(n):
        d,imag = A[k][k]
        if imag or d<=0:
            return False
        for i in range(k+1,n):
            for j in range(k+1,i+1):
                x,y = mul(A[i][k],adj(A[j][k]))
                a,b = A[i][j]
                A[i][j] = a-x/d,b-y/d
    return True


def exact_bracket(x,p,phases):
    # Congruence by diag(1/sqrt(p)) leaves a rational Hermitian matrix.
    n = len(p)
    a = [rational_phase(z) for z in phases]
    if any(s*s+t*t!=1 for s,t in a):
        raise ArithmeticError("Invalid trial phase")
    Z = [[unit_circle(x[i]-x[j]) for j in range(n)] for i in range(n)]
    row = [sum(p[j]*mul(adj(a[i]),mul(Z[i][j],a[j]))[0] for j in range(n))
           for i in range(n)]
    lower = sum(pi*l for pi,l in zip(p,row))
    for shift in [Q(1,10**k) for k in (18,16,14,12)]:
        M = [[((row[i]+shift)/p[i]-1,Q(0)) if i==j else
              (-Z[i][j][0],-Z[i][j][1]) for j in range(n)] for i in range(n)]
        if positive_definite(M):
            return lower,lower+shift
    raise ArithmeticError("No rational bracket within 1e-12")

def audit(x,p):
    x = [Q(str(u)) for u in x]
    p = [Q(str(u)) for u in p]
    if not x or len(x)!=len(p) or min(p)<=0:
        raise ValueError("Use one strictly positive weight for every level")
    p = [u/sum(p) for u in p]
    x = [u-x[0] for u in x]
    xf,pf = np.array(x,float),np.array(p,float)
    n = len(x)
    a = fit(xf,pf)
    lo,hi = exact_bracket(x,p,a)

    # Independent numerical checks in normalized and original variables.
    v = np.sqrt(pf)
    Z = cayley(xf)
    K = v[:,None]*Z*v[None,:]
    row = a.conj()*(Z@(pf*a))
    L = np.diag(row.real)-K
    H = np.outer(v*a,(v*a).conj())
    obj = np.sum(pf[:,None]*pf[None,:]*Z.conj()*np.outer(a,a.conj()))
    C = np.diag(xf)
    P = np.outer(v,v)
    np.testing.assert_allclose(C@K-K@C,1j*(P-K)-(C@P-P@C),
                               rtol=5e-12,atol=1e-13*(1+np.ptp(xf)))
    np.testing.assert_allclose([np.trace(K@H),obj,row.real@pf],
                               float(lo),rtol=0,atol=3e-13)
    np.testing.assert_allclose(L@H,0.,rtol=0,atol=3e-13)
    vals = np.linalg.eigvalsh(L)
    if abs(vals[0])>3e-13 or np.max(np.abs(row.imag))>3e-12:
        raise ArithmeticError("Unresolved optimum")
    if n>1:
        smallest = min(sum(pi for xi,pi in zip(x,p) if xi==u) for u in set(x))
        bound = 2*float(smallest)/(1+np.hypot(1,np.ptp(xf)))
        if vals[1]<bound-3e-13:
            raise ArithmeticError("Gap estimate failed")
        ratio = vals[1]/bound
    else:
        ratio = 1.
    for i in range(n):
        for j in range(i):
            if x[i]==x[j]:
                np.testing.assert_allclose(a[i],a[j],rtol=0,atol=5e-12)
    return lo,hi,ratio,a


def channels(x,p,rng):
    """Independent Kraus checks of the fidelity bound, including leakage."""
    lo,hi,_,a = audit(x,p)
    p = np.array(p,float)
    p /= p.sum()
    x = np.array(x,float)
    n = len(p)
    z = cayley(x)
    m = min(sum(p[x==u]) for u in set(x))
    b = 2*m/(1+np.hypot(1,np.ptp(x)))
    for i in range(24):
        V = rng.normal(size=(3*n,n))+1j*rng.normal(size=(3*n,n))
        W = np.linalg.qr(V)[0].reshape(3,n,n)
        eps = [1.,.3,.01,.0001][i%4]
        W = np.concatenate([np.sqrt(eps)*W,
                            np.sqrt(1-eps)*np.diag(a)[None,:,:]])
        np.testing.assert_allclose(np.einsum("bji,bjk->ik",W.conj(),W),np.eye(n),
                                   atol=1e-12,rtol=0)
        F = sum(abs(np.sum(p*a.conj()*np.diag(B)))**2 for B in W)
        c = np.einsum("bii,bjj->ij",W,W.conj())
        score = np.sum(p[:,None]*p[None,:]*z.conj()*c).real
        if score+b*(1-F)>float(hi)+1e-12:
            raise ArithmeticError("Kraus input violates quantitative bound")
    return 24


def examples():
    cases = [
        ("singleton", [3],[2]),
        ("all equal", [3,3,3,3],[1,3,2,5]),
        ("two values", [-3,4,4,-3],[2,1,5,9]),
        ("three levels", [0,1,2],[1,1,1]),
        ("repeated", [2,2,-1,5,-1,5],[7,9,12,3,10,6]),
        ("uneven", ["1/3",3,"-1/7",9,19],[1,40,2,5,12]),
        ("wide", [0,5000,13000,40000],[1,1,1,1]),
        ("very wide", [0,10**6,2*10**6,3*10**6,4*10**6],[1]*5),
        ("mixed scales", [0,"1/10000",2,2,1000,300000],[3,5,6,2,7,1]),
    ]
    print("Exact rational primal and dual brackets. Values rounded for display.")
    print("Case              n          optimum    exact width   gap/bound")
    for name,x,p in cases:
        lo,hi,ratio,a = audit(x,p)
        if len(set(x))<=2 and not lo<=1<=hi:
            raise ArithmeticError("Perfect match missing")
        if len(set(x))>=3 and not hi<1:
            raise ArithmeticError("Expected a strict loss")
        suffix = "%.5g"%ratio if len(x)>1 else "-"
        print("%-16s %2d   %.12f   %.0e       %s"%
              (name,len(x),float(lo),float(hi-lo),suffix))
        if name=="three levels":
            phase = np.angle(a[2]/a[1])
            print("  Relative angles about the middle level: +/- %.11f radians"%phase)
    rng = np.random.default_rng(503)
    tested = sum(channels(x,p,rng) for _,x,p in cases if all(isinstance(t,int) for t in x))
    print(tested,"general channel checks, including the grouped-weight stability bound.")
    count = 0
    for n in range(2,9):
        for extent in [1,5,100,10000]:
            x = rng.integers(-extent,extent+1,n)
            p = rng.integers(1,51,n)
            lo,hi,_,_ = audit(x,p)
            if hi-lo>Q(1,10**14):
                raise ArithmeticError("Bracket too wide")
            count += 1
    print(count,"additional rational cases passed at bracket width <= 1e-14.")


if __name__=="__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--x",nargs="+")
    parser.add_argument("--p",nargs="+")
    args = parser.parse_args()
    if args.x is None and args.p is None:
        examples()
    elif args.x is None or args.p is None:
        parser.error("Supply both --x and --p")
    else:
        lo,hi,ratio,a = audit(args.x,args.p)
        print("Primal lower bound:",lo)
        print("Dual upper bound:",hi)
        print("Width:",hi-lo)
        print("Rational phases (real part, imaginary part):")
        for z in a:
            print(*rational_phase(z))
        if len(a)>1:
            print("Numerical dual gap divided by theoretical lower bound:",ratio)
