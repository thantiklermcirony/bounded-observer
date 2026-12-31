"""R482. Six moving arms, coefficient proof and direct independent numerical checks."""
from collections import Counter
from itertools import permutations, product
from functools import reduce
from math import prod
import numpy as np

I=tuple(range(6))
S=list(permutations(range(3)))
def sign(p):
    return (-1)**sum(
        p[i]>p[j] for i in range(3) for j in range(i+1,3))
def relabel(a,b):
    return a+tuple(i+3 for i in b)
U=[(1,4),(2,6),(3,5),(4,5),(5,6),(3,6)]
W=[(1,2),(5,6),(3,4),(1,4),(2,6),(2,4)]

def exact():
    z=Counter()
    for w,scale in [(U,1),(W,2)]:
        for a,b in product(S,repeat=2):
            g=relabel(a,b)
            for choices in product([0,1],repeat=6):
                p=list(I)
                for (i,j),side in zip(w,choices):
                    x,y=g[i-1],g[j-1]
                    if side:
                        p[x],p[y]=p[y],p[x]
                    else:
                        p=[y if t==x else x if t==y else t for t in p]
                z[tuple(p)]+=scale*sign(a)*sign(b)
    top={p:v for p,v in z.items() if v and all(i!=j for i,j in enumerate(p))}
    low={p:v for p,v in z.items() if v and any(i==j for i,j in enumerate(p))}
    assert all(sum(i==j for i,j in enumerate(p))==1 for p in low)
    assert top=={tuple((i-a)%3 for i in range(3))+tuple(3+(i-b)%3 for i in range(3)):
                 288*a*b for a,b in product([1,-1],repeat=2)}
    print('Nonzero coefficients',len(top),'full support and',len(low),'removed by centering')
    print('Weights',sorted(top.values()))

def adj(m):return m.conj().T
def random(d,rng):
    x=rng.normal(size=(d,d))+1j*rng.normal(size=(d,d))
    return np.linalg.qr(x)[0]
def scores(a,b):
    r=[x@adj(y) for x,y in zip(a,b)]
    x,y,z=[adj(r[i])@r[(i+1)%3] for i in range(3)]
    return np.array([np.trace(x@z@y).real,prod(np.trace(t) for t in [x,y,z]).real,
        sum(abs(np.trace(t))**2 for t in [x,y,z])])
def numeric(a,b):
    d=a[0].shape[0]
    n=d**6
    eye=np.eye(n)
    def perm(p):
        return np.arange(n).reshape((d,)*6).transpose(p).ravel()
    def swap(i,j):
        p=list(I)
        p[i-1],p[j-1]=p[j-1],p[i-1]
        return perm(p)
    def corr(w):
        # Compute backward effects by summing both projective signs with weight sign.
        m=eye
        for i,j in w:
            t=swap(i,j)
            m=(m[t]+m[:,t])/2
        return m
    v=reduce(np.kron,a+b)
    def send(m):
        return v@m@adj(v)
    x=eye
    for i in range(1,4):
        x=x[swap(i,i+3)]-x/d
    active=send(x)
    mixture=np.zeros_like(active)
    for i,j in product(S,repeat=2):
        t=perm(relabel(i,j))
        mixture+=sign(i)*sign(j)*active[t][:,t]/36
    p,q=[np.vdot(corr(w),mixture).real/n for w in [U,W]]
    h=np.vdot(corr([(1,2),(2,3),(4,5),(5,6)]),send(eye[perm([3,4,5,0,1,2])])).real/n
    s=0.
    for i,j in [(1,2),(1,3),(2,3)]:
        s+=np.vdot(corr([(i,j),(i+3,j+3)]),send(eye[swap(i,i+3)][swap(j,j+3)])).real/n
    return np.array([n*(h+2*(p+2*q)),n*(h-2*(p+2*q)),s*d**4])

def main():
    exact()
    rng=np.random.default_rng(482153)
    for d,n in [(2,16),(3,3)]:
        for j in range(n):
            a,b=[[random(d,rng) for i in range(3)] for k in range(2)]
            if j==0:b=a
            if j==1:b=[b[0]]*3
            if j==2:b=[np.eye(d)]*3
            expected=scores(a,b)
            if j==0:assert np.max(abs(expected-[d,d**3,3*d*d]))<1e-9
            left,right=[random(d,rng) for i in range(2)]
            starts=[random(d,rng) for i in range(3)]
            aa=[left@u@t for u,t in zip(a,starts)]
            bb=[right@u@t for u,t in zip(b,starts)]
            assert np.max(abs(expected-scores(aa,bb)))<1e-9
            assert np.max(abs(expected-numeric(aa,bb)))<1e-9
        print('D',d,'direct experiments',n,'including identical, collective and idle comparison arms')
    print('All relative K, T and S recovered after independent basis changes.')
if __name__=='__main__':main()
