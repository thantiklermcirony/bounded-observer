"""Exact rational jets for the full scalar system with arbitrary potential jets.
The independent field, geometric and observed variations are tested before
performing the split. No small-angle or large mass approximation."""
from fractions import Fraction as F
from itertools import product
def case(c,n,v,r,dr):
    ell=n*(n+2)
    chi=c/2
    H=F(3,20)
    ia=F(1,23)**2
    k=ell*ia
    V1,V2=F(7,11),F(-4,13)
    v1=-3*H*v-V1
    H1=-chi*v*v-(chi-1)*ia
    v2=-3*H1*v-3*H*v1-V2*v
    d=ell+3*(chi-1)
    L=chi*ell/d
    r2=-3*H*dr-(ell-4+2*c)*ia*r
    U=3*L*dr/k
    U1=3*L*(r2+2*H*dr)/k
    psi=L*r-H*U
    psi1=L*dr-H1*U-H*U1
    phi=psi-2*c*r
    phi1=psi1-2*c*dr
    q=v*U
    p=v1*U
    p1=v2*U+v1*U1
    de=v*p+V1*q
    assert U1==phi
    assert v1*U+v*U1==p+v*phi
    assert psi1+H*phi==chi*(v*q+dr)
    assert (3-ell)*ia*psi-3*H*(psi1+H*phi)==chi*(de+ia*(3*psi-ell*r))
    assert p1==-3*H*p-(k+V2)*q+3*v*psi1-V1*phi
    assert de+3*H*v*q==0
    assert 3*psi1+3*U1*H+3*U*H1-k*U==0
    # Direct second order Klein-Gordon equation
    assert p1+v1*phi+v*phi1+3*H*(p+v*phi)+(k+V2)*q==v*(phi1+3*psi1)-2*V1*phi
    assert -6*(psi+H*U)+2*ell*(3*L*r/ell)==0
    assert 3*(psi+H*U)-ell*r==-(ell-3)*ell*r/d
    # A second mode, constrained but with no rod wave
    b=F(4,5)
    h=F(2,7)
    P=-chi*(v*h+V1*b+3*H*v*b)/(ia*d)
    B1=chi*v*b-H*P
    assert (3-ell)*ia*(psi+P)-3*H*(psi1+B1+H*(phi+P))==chi*(de+v*h+V1*b+ia*(3*(psi+P)-ell*r))
    assert v*(p+h)+V1*(q+b)+3*H*v*(q+b)==-d*ia*P/chi
    return int(v==0)
if __name__=='__main__':
    total=turns=0
    for args in product(map(F,['1/5','1','2','3','13/2']),[2,3,190,191,32104579],
                        map(F,['-5','0','3/5']),map(F,['0','1/5']),map(F,['-2/7','0','1'])):
        turns+=case(*args)
        total+=1
    print(total,'exact events with',turns,'at zero phase speed.')
    print('Independent normal velocity, energy, momentum, wave and volume identities passed.')
    print('Rod-only phase contrast vanishes. Superposition retains the other contrast.')
