"""Verify the observer's mean, exponential moment and stopping bounds.
No floating-point computation and no third-party packages are needed.
"""
import json
from fractions import Fraction as F
from itertools import product
from pathlib import Path
import sys

N=32
R=range(N)
Q=10**10

def operator(delta):
    # 1000 times the realification of K - delta/2 times the identity.
    links=[(0,1,1),(0,2,1),(1,3,1),(2,3,-1)]
    M=[[0]*N for _ in R]
    for j,(a,b) in enumerate(product((-3,3),(-1,2))):
        for i,x in enumerate((0,-a,-b,-a-b)):
            p=4*j+i
            M[p+16][p]=1000*x
        for u,v,w in links:
            M[4*j+u+16][4*j+v]=M[4*j+v+16][4*j+u]=1000*w
    s=(1,-1,-1,1)
    for u,v in product(range(16),repeat=2):
        M[u][16+v]=-M[16+u][v]
        x=(-500*s[u//4]*s[v//4] if u%4==v%4 else 0)
        if u==v:
            assert (500*delta).denominator==1
            x-=int(500*delta)
        M[u][v]=M[16+u][16+v]=x
    return M

def positive(A):
    assert all(A[i][j]==A[j][i] for i,j in product(R,repeat=2))
    # Fraction-free symmetric elimination. Pivots are leading minors.
    B=[r[:] for r in A]
    prev=1
    for k in R:
        d=B[k][k]
        assert d>0
        for i in range(k+1,N):
            for j in range(k+1,N):
                v=d*B[i][j]-B[i][k]*B[k][j]
                B[i][j],rem=divmod(v,prev)
                assert rem==0
        prev=d

def bounds(witness,delta):
    A,B=witness
    assert all(len(V)==16 and all(len(row)==16 for row in V) and
               all(type(v) is int for row in V for v in row) for V in (A,B))
    X=[a+[-b for b in bs] for a,bs in zip(A,B)]+[b+a for a,b in zip(A,B)]
    positive(X)
    M=operator(delta)
    Y=[[sum(X[i][k]*M[k][j] for k in R) for j in R] for i in R]
    e=F(max(sum(abs(Y[i][j]+Y[j][i]+int(i==j)*1000*Q) for j in R)
            for i in R),1000*Q)
    assert e < F(1,10**7)
    # The initial real vector has four entries equal to 1/2.
    a=F(sum(X[i][j] for i in range(0,16,4) for j in range(0,16,4)),4*Q)
    return a/(1+e),a/(1-e)

def run(path):
    data=json.loads(path.read_text(encoding='ascii'))
    m,M=bounds(data['mean'],F(0))
    assert F(303411,100000)<m<=M<F(3034111,1000000)
    print('Mean Q waiting time in scaled units lies in (3.034110,3.034111).')
    _,T=bounds(data['tail'],F(-1,5))
    assert 1+T/5<F(2243,1000)
    print('Exponential moment E exp(T_Q/5) is below 2.243.')
    eta=F(3,500)
    t,T=bounds(data['slow'],eta)
    assert F(17963,10**6)<eta*t<=eta*T<F(17964,10**6)
    print('One-stage rate 0.006. Q miss lies in (0.017963,0.017964).')
    print('One-stage equal-prior success exceeds 0.991018.')
    miss=F(2243,1000)*F(5,6)**30
    assert miss<F(946,100000)
    print('Thirty stages at unit rate. Q miss below 0.00946.')
    print('Thirty-stage equal-prior success exceeds 0.99527.')
    assert F(2243,1000)*F(5,6)**100 < F(271,10**10)
    print('One hundred stages at unit rate. Q miss below 0.0000000271.')

if __name__=='__main__':
    if not __debug__:raise RuntimeError('Enable assertions')
    run(Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).with_name('witness.json'))
