"""Reconstruction, rank, coordinate change, rest and discrete clock checks."""
from itertools import combinations
from fractions import Fraction as F
import numpy as np

rng = np.random.default_rng(192)
def check(a, b=0):
    assert np.max(np.abs(a-b)) < 1e-8

def fit(U,L):
    Q,T = np.linalg.qr(U)
    Z = L@T.T
    A = Q.T@Z
    R = Z-Q@A
    S = np.linalg.inv(T)@((A+A.T)/2)@np.linalg.inv(T).T
    D = U@L.T-L@U.T
    d = np.linalg.norm((L-U@S)@U.T)
    check(d*d,np.linalg.norm(R)**2+np.linalg.norm(A-A.T)**2/4)
    check(np.linalg.norm(D)**2,2*np.linalg.norm(R)**2+np.linalg.norm(A-A.T)**2)
    return S,d

for d in range(1,7):
    n = d+6
    for _ in range(40):
        p = np.vstack([np.zeros(d),np.eye(d),rng.normal(size=(5,d))])
        U = np.column_stack([p,np.ones(n)])
        G = rng.normal(size=(d,d))
        G += G.T.copy()
        b = rng.normal(size=d)
        a = rng.normal()
        v = p@G+b
        e = a+p@b+np.sum((p@G)*p,axis=1)/2
        L = np.column_stack([v,2*e-np.sum(v*p,axis=1)])
        S,delta = fit(U,L)
        check(delta)
        check(S[:-1,:-1],G)
        check(S[:-1,-1],b)
        check(S[-1,-1],2*a)
        rows = []
        for i,j in combinations(range(n),2):
            if i>d:
                continue
            row = np.zeros_like(U)
            row[i,:], row[j,:] = U[j], -U[i]
            rows.append(row.ravel())
        rank = (d+1)*n-(d+1)*(d+2)//2
        assert len(rows)==np.linalg.matrix_rank(rows)==rank
        check(np.array(rows)@L.ravel())
        L += rng.normal(size=L.shape)
        _,d0 = fit(U,L)
        T = np.eye(d+1)
        T[:d,:d] += .12*rng.normal(size=(d,d))
        T[-1,:d] = rng.normal(size=d)
        _,d1 = fit(U@T,L@np.linalg.inv(T).T)
        check(d0,d1)
        # Arbitrary nonorthogonal phase coordinates and a stable shell.
        H = np.diag([1.]+[-1.]*d)
        W = np.linalg.inv(T)@H@np.linalg.inv(T).T
        modes = np.column_stack([np.sqrt(1+np.sum(p*p,axis=1)),p])@T
        currents = modes@W
        check(np.sum(modes*currents,axis=1),np.ones(n))
        check((modes@currents[0]),np.sqrt(1+np.sum(p*p,axis=1)))
        paired = modes@currents.T
        check(paired-paired.T)
        assert np.count_nonzero(np.linalg.eigvalsh(W)>0)==1
print("240 tables in dimensions 1-6. Anchor rank, symmetric recovery, noisy residuals,")
print("affine coordinate changes and stable one-time shells passed.")
for a in range(-5,6):
    for b in range(-5,6):
        for c in range(1,9):
            for q in range(1,21):
                k = F(q-b,c)
                e = a+b*k+c*k*k/2
                z = F(a)-F(b*b,2*c)
                assert 2*(e-z)/c==(k+F(b,c))**2 and k+F(b,c)>0
print("19360 exact oriented clock inversions checked.")
# Axis checks alone miss the positive eigenvalue of a transverse form.
bad = np.array([[-1.,2.],[2.,-1.]])
assert np.all(np.diag(bad)<0) and np.array([1,1])@bad@np.array([1,1])>0
assert F(1)*3-F(1+3,2)**2==-1
print("Two-time and signed-density failure controls passed.")
