"""Entire-window lower bounds and distribution-free upper bounds with exact rationals."""
from math import comb
from pathlib import Path
import json
import sympy as sp
from fractions import Fraction as Q
if not __debug__:
    raise RuntimeError('Enable assertions')

def grams(d,weights):
    # Even and odd polynomials on nonnegative absolute frequencies.
    M=sp.diag(*weights)
    def fit(k):
        if k>=d:
            return sp.eye(5)
        X=sp.Matrix([[j**l for l in range(k,d,2)] for j in range(5)])
        return sp.eye(5)-X*(X.T*M*X).inv()*X.T*M
    x=sp.Symbol('x')
    F=sp.Matrix([sp.chebyshevt(j,1-2*x) for j in range(5)])
    G=sp.Matrix([0]+[sp.chebyshevu(j-1,1-2*x) for j in range(1,5)])
    A,B=fit(0)*F,fit(1)*G
    out=[sp.Poly(A[j]**2+4*x*(1-x)*B[j]**2,x) for j in range(5)]
    return [[Q(t.nth(i)) for i in range(9)] for t in out]

def mean(w,Y):
    assert len(w)==len(Y)
    return [sum(a*q for a,q in zip(w,col)) for col in zip(*Y,strict=True)]
def evaluate(p,x):
    a=Q(0)
    for c in reversed(p):
        a=a*x+c
    return a
def bounds(p):
    # x=1/4+3y/4. Then convert power basis to degree eight Bernstein basis.
    a=[sum(p[j]*comb(j,i)*Q(3**i,4**j) for j in range(i,9)) for i in range(9)]
    return [sum(a[j]*Q(comb(i,j),comb(8,j)) for j in range(i+1)) for i in range(9)]
def floorProof(b,lower,depth=0):
    assert depth<55
    if min(b)>=lower:
        return 1
    assert b[0]>=lower and b[-1]>=lower
    left,right=[],[]
    while b:
        left.append(b[0])
        right.append(b[-1])
        b=[(a+c)/2 for a,c in zip(b,b[1:])]
    return floorProof(left,lower,depth+1)+floorProof(right[::-1],lower,depth+1)

def unit(w):
    assert all(type(a) is int and a>=0 for a in w) and sum(w)>0
    return [Q(a,sum(w)) for a in w]

def certify():
    data=json.loads(Path(__file__).with_name('witness.json').read_text(encoding='utf8'))
    assert len(data)==8
    print('Window [pi/3,5pi/3]. Nine permitted consecutive energies. Rational outward rounding.')
    print('Depth       lower               upper             queries  intervals')
    for d,row in enumerate(data,1):
        mu=unit(row['weights'])
        lam=unit(row['mix'])
        x=[Q(t,10**18) for t in row['queries']]
        assert len(mu)==5 and len(lam)==len(x) and all(Q(1,4)<=t<=1 for t in x)
        assert 2*sum(v>0 for v in mu)-int(mu[0]>0)>d
        C=grams(d,mu)
        # Every device is bounded by the same family of trial approximants.
        upper=max(mean(lam,[[evaluate(p,t) for p in C] for t in x]))
        assert 0<upper<=1
        A=mean(mu,C)
        den=10**14
        U=-((-upper*den)//1)
        L=U-2
        count=floorProof(bounds(A),Q(L,den))
        assert Q(L,den)<=upper<=Q(U,den)
        if d==1:
            assert Q(L,den)<Q(3280,3281)**2<=Q(U,den)
        if d==8:
            assert Q(L,den)<Q(1,65536)<=Q(U,den)
        print('%3d    0.%014d    0.%014d  %6d %9d'%(d,L,U,len(x),count))
    print('Every lower bound covers the whole interval. The gap is at most 2e-14 in each row.')
if __name__=='__main__':
    certify()
