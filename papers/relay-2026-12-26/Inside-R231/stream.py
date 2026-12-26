"""Exact time-like streaming matrices for a conserved stress.
The entries are tensor derivatives, not monomial coefficients.
"""
from fractions import Fraction as Q
from itertools import combinations_with_replacement as sym, product, permutations
from math import comb, lcm
I=range(4)
J=range(1,4)
pairs=list(sym(I,2))
velocities=[
 (2,-1,1,0), (2,0,-1,1), (2,0,0,-1), (2,-1,0,0),
 (2,-1,1,-1), (2,-1,-1,0), (2,-1,-1,1), (2,1,0,1),
 (2,1,1,1), (2,0,1,0), (2,1,0,0), (2,1,1,-1), (2,0,-1,0), (2,-1,-1,-1)]
def idx(m):
    return [(a,b,k) for a,b in pairs for k in sym(I,m)]
def free(row):
    a,b,k=row
    return a!=0 or 0 not in k
def elt(u,bb,row):
    a,b,k=row
    # unnormalised symmetrisation of transported spatial covectors
    return u[a]*u[b]*sum(prodseq((u[0]*int(i==j)-u[j]*int(i==0))
                                   for i,j in zip(k,p)) for p in permutations(bb))
def prodseq(xs):
    y=1
    for x in xs:y*=x
    return y
def basis(m):
    return [(u,bb) for u in velocities for bb in sym(J,m)]
def array(m):
    return [[elt(u,bb,row) for u,bb in basis(m)] for row in idx(m) if free(row)]
def div(c,m):
    def term(i,b,k):return c[min(i,b),max(i,b),tuple(sorted((i,)+k))]
    return [sum(term(i,b,k) for i in I) for b in I for k in sym(I,m-1)] if m else []
def check(m):
    rows=idx(m)
    for u,bb in basis(m):
        assert u[0]>0 and u[0]**2>sum(k*k for k in u[1:])
        assert not any(div({row:elt(u,bb,row) for row in rows},m))
    raw=array(m)
    n=len(raw)
    assert n==10*comb(m+3,3)-4*comb(m+2,3)
    a=[list(map(Q,r))+[Q(i==j) for j in range(n)] for i,r in enumerate(raw)]
    piv=[]
    d=Q(1)
    for j in range(len(raw[0])):
        i=len(piv)
        k=next((l for l in range(i,n) if a[l][j]),None)
        if k is None:continue
        piv.append(j)
        if i!=k:
            d=-d
            a[i],a[k]=a[k],a[i]
        v=a[i][j]
        d*=v
        a[i]=[x/v for x in a[i]]
        for l in range(n):
            if l!=i and a[l][j]:a[l]=[x-a[l][j]*y for x,y in zip(a[l],a[i])]
        if len(piv)==n:break
    assert len(piv)==n
    R=[r[-n:] for r in a]
    den=lcm(*(v.denominator for r in R for v in r))
    B=[[int(v*den) for v in r] for r in R]
    A=[[r[i] for i in piv] for r in raw]
    assert all(sum(A[i][k]*B[k][j] for k in range(n))==int(i==j)*den
               for i,j in product(range(n),repeat=2))
    return A,B,den,d,piv

if __name__=='__main__':
    for m in range(3):
        A,B,den,d,p=check(m)
        print('Order',m,'Full/free/available',len(idx(m)),len(A),len(basis(m)))
        print('Selected indices',*p)
        print('Determinant',d,'right inverse denominator',den)
    assert len(A)==84 and len(basis(2))==84
    print('At order two 13 streams with fixed velocities have at most',13*6,'columns.')
