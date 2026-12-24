"""All eight amplitudes. No one-spin reduction required."""
import sympy as s
from itertools import product
x,y,z=s.symbols('x y z',real=True)
def swap(a,b):
    m=s.zeros(8)
    for n,bits in enumerate(product(range(2), repeat=3)):
        j=list(bits)
        j[a],j[b]=j[b],j[a]
        m[4*j[0]+2*j[1]+j[2],n]=1
    return m
def eq(M,N):
    assert (M-N).applyfunc(s.expand)==s.zeros(*M.shape)
I=s.eye(8)
A,B,C=swap(0,1),swap(1,2),swap(0,2)
def f(q,P):
    M=q*I-s.I*P
    eq(M.H*M,(1+q*q)*I)
    return M
a,b,c=f(x,A),f(y,B),f(z,C)
L,R=b*c*a,a*c*b
D=(1+x*x)*(1+y*y)*(1+z*z)
K=A*B-B*A
eq(L-R,(z-x-y)*K)
eq(K.H*K*K.H*K,3*K.H*K)
assert K.rank()==4
eq(L.H*L,D*I)
eq(R.H*R,D*I)
assert (L-R).subs(z,x+y).applyfunc(s.expand)==s.zeros(8)
print('PASS all 8x8 amplitudes and singular values of order defect (4 zero, 4 equal)')
def rate(U):
    return s.expand(s.trace((I-C)*U*(I-A)*U.H)/8)
l,r=rate(L),rate(R)
for W,v in [(l,x*y*z-x-y+2*z),(r,x*y*z+2*x+2*y-z)]:
    assert s.expand(4*W-v**2-(x*y-2*x*z+y*z-1)**2)==0
assert s.expand(4*(l-r)-3*(z-x-y)*(2*x*y*z+x+y+z))==0
print('PASS singlet probabilities and factorization')
for X,Y,Z in [(1,1,2),(1,1,-s.Rational(2,3)),(1,1,1),(0,0,1)]:
    S={x:X,y:Y,z:Z}
    d=(3*(x+y-z)**2/D).subs(S)
    print('x,y,z',X,Y,Z,'  L,R',(l/D).subs(S),(r/D).subs(S),'  norm squared',d)
    if Z>=0:
        assert d<=4*abs(((l-r)/D).subs(S))
    else:
        assert d>0 and (l-r).subs(S)==0
