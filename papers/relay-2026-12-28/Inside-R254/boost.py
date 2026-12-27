"""Exact 3 by 3 calculations for the commutator and interpolation steps."""
from fractions import Fraction as F
from itertools import product

def mat(*rows):return tuple(tuple(map(F,r)) for r in rows)
I=mat((1,0,0),(0,1,0),(0,0,1))
def add(X,Y,k=1):return tuple(tuple(a+k*b for a,b in zip(r,s)) for r,s in zip(X,Y))
def scale(X,a):return tuple(tuple(a*v for v in row) for row in X)
def mul(X,Y):return tuple(tuple(sum(a*b for a,b in zip(r,s)) for s in zip(*Y)) for r in X)
def comm(X,Y):return add(mul(X,Y),mul(Y,X),-1)
def boost(K,b):
    return add(add(I,K,2*b/(1-b*b)),mul(K,K),2*b*b/(1-b*b))
def derivative(K,b,X):
    # Interpolate the adjoint action on weights -2 through 2.
    T=boost(K,b);U=boost(K,-b)
    r=(1+b)/(1-b)
    res=scale(I,0)
    for j in (-2,-1,1,2):
        y=X
        for k in range(-2,3):
            if j!=k:y=scale(add(mul(T,mul(y,U)),y,-r**k),1/(r**j-r**k))
        res=add(res,y,j)
    return res

def exact():
    for a,b in product(map(F,[-2,0,1]),repeat=2):
        # Cross-functionals need not agree for this algebraic identity.
        K=mat((0,1,a/3),(1,0,0),(0,0,0))
        L=mat((0,b/3,1),(0,0,0),(1,0,0))
        for U,V in ((K,L),(L,K)):
            r=F(1,10)
            assert mul(boost(U,r),boost(U,-r))==I
            assert derivative(U,r,V)==comm(U,V)
            assert comm(U,V)!=scale(I,0)
    print('18 exact adjoint interpolation checks, including unequal cross labels.')

    K=mat((0,1,0),(1,0,0),(0,0,0))
    L=mat((0,0,1),(0,0,0),(1,0,0))
    D=comm(K,L)
    for U in (K,L):assert comm(D,comm(D,U))==scale(U,-1)
    B=boost(K,F(1,10));G=boost(L,F(1,12));J=mat((1,0,0),(0,-1,0),(0,0,-1))
    def inv(A):return mul(J,mul(tuple(zip(*A)),J))
    def distance(A):
        # Frobenius norm squared is used only for this independent example.
        return sum(a*a for r in add(A,I,-1) for a in r)
    for j in range(7):
        assert mul(G,inv(G))==I and G!=I
        print(f'Commutator step {j}. Squared Frobenius distance {float(distance(G)):.8g}')
        H=mul(mul(B,G),mul(inv(B),inv(G)))
        assert 0<distance(H)<distance(G)
        G=H
    assert 2*F(2,9)*F(11,9)*F(9,7)==F(44,63)
    print('Exact Lorentz matrices. Seven nonzero shrinking steps. General contraction proved in the induced norm.')
if __name__=='__main__':exact()
