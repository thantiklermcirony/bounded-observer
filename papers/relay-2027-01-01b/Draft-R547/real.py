"""Adaptive pair comparisons, independent amplitude checks and a prospective challenge."""
from fractions import Fraction as F
from itertools import product
from math import sqrt, log, isclose
from random import Random
import numpy as np

def exact_reconstruct(single, read):
    """Return pair table. The oracle only takes indices, with repetition allowed."""
    n = len(single)
    d = [0] * n
    for p in range(n):
        d[p] = single[p]**2 - read(p,p)
        if d[p] < 0:
            raise ValueError("negative pivot")
        if d[p] > 0:
            g = [0]*p + [d[p]]
            g += [single[p]*single[j] - read(p,j) for j in range(p+1,n)]
            return [[single[i]*single[j] - g[i]*g[j]/d[p] for j in range(n)] for i in range(n)]
    return [[a*b for b in single] for a in single]


def clip(x, radius=1.0):
    return min(radius, max(-radius,x))


def noisy_reconstruct(a, read, delta):
    """When each reading has error <= delta, every pair has error <= 14 delta."""
    m = len(a)
    assert m and delta > 0
    d = [v*v - read(i,i) for i,v in enumerate(a)]
    p = max(range(m),key=d.__getitem__)
    u = d[p] + 3*delta
    if u < 0:
        raise ValueError("outside stated errors")
    g = [clip(d[p] if i==p else x*a[p]-read(i,p),u) for i,x in enumerate(a)]
    return [[clip(x*y - (g[i]*g[j]/u if u else 0.0)) for j,y in enumerate(a)] for i,x in enumerate(a)]


def all_exact():
    vals = [F(-3,5), F(0), F(2,5)]
    cases = 0
    for n in range(1,8):
        a = [F(i % 3-1,2) for i in range(n)]
        for v in product(vals,repeat=n):
            queries=[]
            expected=[[a[i]*a[j]-v[i]*v[j] for j in range(n)] for i in range(n)]
            def read(i,j):
                queries.append((i,j))
                return expected[i][j]
            assert exact_reconstruct(a,read)==expected
            assert len(queries)==len(set(queries))==n
            cases+=1
    print("Exact signed examples", cases, "with one query per menu entry")


def devices():
    # Construct two-level unitary matrices with any specified normalized trace.
    def make(z):
        if z==0: return np.diag([1.,-1.])
        r=abs(z)
        return np.diag([z/r*(r+sign*1j*sqrt(max(0,1-r*r))) for sign in (-1,1)])
    def table(v):
        ops=[make(1j*x) for x in v]
        for A in ops:
            assert np.allclose(A.conj().T@A,np.eye(2))
            assert abs(np.trace(A).real)<1e-12
        def pair(A,B):
            op=np.kron(A,B)
            # |+> control, target maximally mixed, controlled operation, measure X.
            block=np.block([[np.eye(4),op.conj().T],[op, np.eye(4)]])/8
            X=np.kron(np.array([[0.,1.],[1.,0.]]),np.eye(4))
            assert np.linalg.eigvalsh(block).min()>-1e-12 and np.isclose(np.trace(block),1)
            return np.trace(X@block).real
        return np.array([[pair(A,B) for B in ops] for A in ops])
    n=5
    cases=0
    for i in range(n):
        for j in range(i,n):
            v=[0.0]*n
            v[i]=0.9
            w=v.copy()
            if i==j: w[i]=0
            else: v[j]=0.9; w[j]=-0.9
            t=table(v)-table(w)
            assert {(int(a),int(b)) for a,b in zip(*np.where(abs(t)>1e-10))}=={(i,j),(j,i)}
            cases+=1
    print("Single-entry ambiguities in two-level realizations", cases)
    mat=table([.9,.9,-.9])
    assert np.allclose(mat, [[-.81,-.81,.81],[-.81,-.81,.81],[.81,.81,-.81]])
    print("Controlled-operation model, AB / BB / BC / hidden AC",
          " ".join(f"{mat[i,j]:.2f}" for i,j in ((0,1),(1,1),(1,2),(0,2))))

def noisy():
    rng=Random(547)
    cases=0
    maxratio=0.
    for n in (2,3,7,12):
        for delta in (1e-7, 1e-4, 0.002, 0.02, 0.15):
            for k in range(50):
                a=[rng.uniform(-1,1) for _ in range(n)]
                scale=[0.0,1.0,sqrt(delta),2*sqrt(delta),0.35][k%5]
                v=[scale*sqrt(1-x*x)*rng.uniform(-1,1) for x in a]
                def observed(x):
                    return clip(x+rng.choice([-1,1])*delta)
                calls=[]
                def read(i,j):
                    calls.append(tuple(sorted([i,j])))
                    return observed(a[i]*a[j]-v[i]*v[j])
                estimate=noisy_reconstruct([observed(x) for x in a],read,delta)
                assert len(calls)==len(set(calls))==2*n-1
                for i in range(n):
                    for j in range(n):
                        err=abs(estimate[i][j]-(a[i]*a[j]-v[i]*v[j]))
                        maxratio=max(maxratio,err/delta)
                        assert err <= 14*delta + 1e-14
                cases+=1
    print("Perturbed tables",cases,"largest error divided by allowance",f"{maxratio:.3f}")


def forecast():
    # Illustrative frequencies. There are no laboratory records here.
    n=1200
    alpha=.05
    h=sqrt(2*log(2*7/alpha)/n)
    pos=(2*1086-n)/n
    low=pos-h-h*h
    high=pos+h+h*h
    assert low>0
    lower=low**2/high-h*h
    upper=min(1.,high**2/low+h*h)
    minimum_sample_mean=lower-h
    rejected_counts=[r for r in range(n+1) if (2*r-n)/n < minimum_sample_mean]
    print("Hypothetical trials per setting",n,"simultaneous radius",f"{h:.7f}")
    print("Reserved pair, projected interval",f"[{lower:.7f}, {upper:.7f}]")
    print("Flag for this training example at most",max(rejected_counts),"positive outcomes in",n)
    assert isclose(pos,.81) and lower<=pos<=upper

if __name__=="__main__":
    all_exact()
    devices()
    noisy()
    forecast()
