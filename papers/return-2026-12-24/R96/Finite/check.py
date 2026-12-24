"""Loose finite bound, derivative and degree checks."""
from sympy import symbols, diff, cancel, Poly
def cutoff(K):
    r=2*K;n=3*r;d=8*r+2
    C=sum(j*(d+2*j) for j in range(1,n+1))+n*(d+2*n)+d+n+2*n*r
    return (n+1)*(C+1)-1+2*(r+1)
print('K  L  general settings  one common mass')
for k in (1,2,3,4,10,100):
    print(k,cutoff(k),8*k,6*k+2)
p,q,v,s=symbols('p q v s')
X=p*p-v*v;Y=q*q-v*v;g=p*q-v*v*s
D=g*g-X*Y
P,Q=0,1
for j,b in enumerate([p,p,q,q]):
    a=diff(g,b)-g*diff(X*Y,b)/(2*X*Y)
    P,Q=(cancel(D*diff(P,b)-j*P*diff(D,b)+Q*a),
         cancel(D*diff(Q,b)-(2*j+1)*Q*diff(D,b)/2))
    assert max(Poly(P,s).degree(),Poly(Q,s).degree())<=2*(j+1)
print('PASS symbolic two-denominator derivative numerator degrees')
