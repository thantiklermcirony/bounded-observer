"""Scalar incidence waves. Exact rational control and full amplitude checks."""
from itertools import combinations
from fractions import Fraction as F
from collections import Counter
from math import pi,sqrt
import numpy as np
if not __debug__:raise RuntimeError("Enable assertions.")
def check(x,y):assert np.max(abs(np.asarray(x)-y))<2e-12
def kind(n,S,edges):
    degree=Counter(i for k in S for i in edges[k])
    if max(degree.values())==n-1 and len(S)==n-1:return 'star'
    if len(degree)==n-1 and len(S)==(n-1)*(n-2)//2:return 'clique'
    return 'path'
def edges_of(n):return list(combinations(range(n),2))
def incident(n):return np.array([np.eye(n,dtype=int)[i]-np.eye(n,dtype=int)[j] for i,j in edges_of(n)])
def network(n):
    B=incident(n)
    m=len(B)
    H=np.block([[np.zeros((n,n)),B.T],[B,np.zeros((m,m))]])
    U=np.eye(n+m)-1j*np.sin(pi/3)*H/sqrt(n)-(1-np.cos(pi/3))*(H@H)/n
    J=np.eye(n+m)-2*(H@H)/n
    check(np.linalg.matrix_power(U,3),J)
    check(J@J,np.eye(n+m))
    return U,J

def full(S,h,e,phi=0.,gamma=pi/4):
    U,J=network(4)
    U*=np.exp(1j*phi)
    N=len(U)
    E=4+e
    D=np.ones(N)
    D[h]=-1
    for j in S:D[4+j]=-1
    M=np.eye(N)
    M[E,E]=np.cos(gamma)
    M[h,h]=-np.cos(gamma)
    M[h,E]=M[E,h]=np.sin(gamma)
    check(M@M,np.eye(N))
    t=0
    def cycle(x):
        nonlocal t
        x=M@x
        for i in range(1,10):
            x=U@x
            t+=1
            if i in (3,6):x*=D[:,None]
        return M@x
    x=np.zeros((N,2),complex)
    x[E,0]=1
    x=cycle(x)
    p=abs(x[E,0])**2
    x[E]=x[E,::-1].copy()
    x=cycle(x)
    assert t==18
    ready=sum(abs(x[E])**2)
    check(ready,p*p+(1-p)**2)
    check(sum(abs(x[:,1])**2),p)
    return p,ready
def exact(S):
    # Integer numerator with fixed denominator two for J.
    B=incident(4)
    K=2*np.eye(6,dtype=int)-B@B.T
    R=np.eye(6,dtype=int)
    for e in S:R[e,e]=-1
    A=K@R@K@R@K
    C=K[np.ix_(S,S)]
    assert np.array_equal(A[np.ix_(S,S)],4*C@C@C-12*C)
    assert np.array_equal(A@A,64*np.eye(6,dtype=int))
    return A

if __name__=='__main__':
    E=edges_of(4)
    counts=Counter()
    trials=0
    for S in combinations(range(6),3):
        label=kind(4,S,E)
        counts[label]+=1
        A=exact(S)
        expected={'star':-1,'clique':1,'path':0}[label]
        for e in S:
            assert A[e,e]==8*expected
            for h in range(4):
                for phi in (0.,.83):
                    p,r=full(S,h,e,phi)
                    check(p,((1+expected)/2)**2)
                    check(r,1 if expected else .625)
                    trials+=1
    print('Every marking. Star, triangle and path:',counts['star'],counts['clique'],counts['path'])
    print('Exact marked-bond echoes -1, +1, 0. Coupled probabilities 0, 1, 1/4.')
    print(trials,'direct 18-tick runs with pointer. Ready 1, 1, 5/8 respectively.')
    for shift in (-.1,-.01,.01,.1):
        for S in ((0,1,2),(0,1,3)):
            p,r=full(S,0,0,.714,pi/4+shift)
            check(p,np.sin(2*shift)**2 if S[-1]==2 else 1)
    print('Four mixer angle errors on each promise. Star leak sin^2(2 delta), triangle unchanged.')
    for n in range(3,16):
        E=edges_of(n)
        U,J=network(n)
        m=len(E)
        for choice in (tuple(k for k,edge in enumerate(E) if 0 in edge),
                       tuple(k for k,edge in enumerate(E) if 0 not in edge)):
            S=[0]+[n+i for i in choice]
            C=J[np.ix_(S,S)]
            R=np.eye(n+m)
            for j in S:R[j,j]=-1
            A=J.copy()
            b=np.eye(len(S));d=C.copy()
            for k in range(1,16):
                if k%2:check(A[np.ix_(S,S)],d)
                if k%2==0:A=A@R@J@R@J
                b,d=d,2*C@d-b
    print('26 complete-network cases. Compressed echoes checked through 15 half periods.')
    exact_hits=[]
    for n in range(3,101):
        u=1-F(2,n)
        a,b=F(1),u
        for k in range(1,42):
            if k%2 and b==-1:exact_hits.append((n,k))
            a,b=b,2*u*b-a
    assert exact_hits==[(4,k) for k in range(3,42,6)]
    print('Rational check n=3..100 through 41 half periods. Only n=4 with length 3 mod 6.')
