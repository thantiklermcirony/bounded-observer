"""Two different nearest-neighbour chains, one exactly identical measured state."""
from fractions import Fraction as F
def dot(a,b):
    return sum(x*y for x,y in zip(a,b,strict=True))
def multiply(K,x):
    return tuple(dot(row,x) for row in K)
def gap_ratio(K):
    # tr(K)^2/det(K) is 2+rho+1/rho for the ratio rho >= 1.
    a,b=K[0]
    _,c=K[1]
    det=a*c-b**2
    assert K[1][0]==b and a>0 and det>0 and b!=0
    return (a+c)**2/det

K1=((F(2),-1),(-1,F(3,2)))
K2=((F(5,2),-2),(-2,F(7,2)))
d=(F(1),F(0))
x=(F(1,2),F(1,4))
g=F(1)
s=g*dot(x,d)
for K in (K1,K2):
    assert multiply(K,x)==tuple(g*di-s*xi for di,xi in zip(d,x,strict=True))
    print('Same ground energy',-s,'trace squared over determinant',gap_ratio(K))
P=1/(1+dot(x,x))
Q=P*dot(x,d)**2
assert (P,Q,1-P-Q)==(F(16,21),F(4,21),F(1,21))
assert gap_ratio(K1)!=gap_ratio(K2)
print('Source, direct port, remainder:',P,Q,1-P-Q)
# A second exact setting g=2 separates energies. If the new records agreed,
# both models would have the same s because the two couplings are the same.
# The resolvent scalar at that common s must agree. Its numerator difference
# after clearing denominators is proportional to (2s-1)^2.
def response_pair(K,t):
    (a,b),(_,c)=K
    return t+c,(a+t)*(c+t)-b*b
for t in map(F,[0,1,2,3]):
    a,b=response_pair(K1,t)
    c,d0=response_pair(K2,t)
    assert a*d0-c*b==(2*t-1)**2/8
print('Resolvent numerator difference equals (2t-1)^2/8, hence a single touching point.')
