"""Checks for the midpoint construction and independent floating power replay."""
from itertools import product
import numpy as np
from numpy.linalg import solve,eigh
from power import F,design

rng=np.random.default_rng(3791)
for batch in range(180):
    a=2+batch%5
    z=batch%3
    d=a+z
    pi=rng.uniform(.01,2,d)
    pi/=sum(pi)
    # Unmarked flux matrix and a reversal pair of marked flux matrices.
    r=rng.uniform(0,8,(d,d))
    q=(r+r.T)/pi[:,None]
    q-=np.diag(q.sum(1))
    k=rng.uniform(.01,2,(a,a))
    m=np.array([k,k.T])/pi[None,:a,None]
    rates=m.sum((0,2))
    mu=pi[:a]*rates
    mu/=sum(mu)
    J=m/rates[None,:,None]
    qa=q[:a,:a]
    if z:
        qa=qa+q[:a,a:]@solve(-q[a:,a:],q[a:,:a])
    L=qa/rates[:,None]
    root=np.sqrt(mu)
    w,v=eigh(np.eye(a)-L*root[:,None]/root[None,:])
    G=((v/np.sqrt(w))@v.T)*root[None,:]/root[:,None]
    H=solve(np.diag(np.r_[rates,np.zeros(z)])-q,np.eye(d)[:,:a]*rates)[:a]
    assert G.min()>-1.e-10
    assert np.max(np.abs(G.sum(1)-1))<1.e-10
    assert np.max(np.abs(G@G-H))<1.e-10
    T=G@J@G
    assert np.max(np.abs(mu[:,None]*T[0]-(mu[:,None]*T[1]).T))<1.e-10
    for word in product(range(2),repeat=4):
        pre=mid=mu
        for b in word:
            pre=pre@J[b]@H
            mid=mid@T[b]
        assert abs(sum(pre)-sum(mid))<1.e-10
print("180 reference devices including 120 with zero-rate states.")
print("2880 four-mark probabilities, split kernels and paired adjoints matched.")


def independent(n,s,t):
    # Build all 16 states without the sentinel. Use a fair first step.
    states=list(product(range(4),range(2),range(2)))
    M=np.zeros((16,16))
    v=np.zeros(16)
    for k,(x,h,i) in enumerate(states):
        q=(.7048,.2952)[h]
        for b,(y,f,j) in enumerate(states):
            if f!=i or (x-y)%2==0:
                continue
            step=.9 if (y-x)%4==1 else .1
            prob=step*(.9 if y//2==j else .1)
            M[k,b]=prob*np.exp(t*(s-int(j!=i)+2*(j-q)**2))
            if h==0:
                v[b]+=.25*(.9 if i==x//2 else .1)*prob*np.exp(t*(s-int(j!=i)+.5))
    return sum(v@np.linalg.matrix_power(M,n-1))


for n in (4000,8000):
    b=independent(n,.05,1/12)
    exact=design(n,F(1,20),F(1,12))[1]
    assert b<float(exact)<b*1.001
    print("n=%d independent ring exponential moment %.10g"%(n,b))
