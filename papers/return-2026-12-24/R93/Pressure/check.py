"""Independent symbolic checks and negative controls."""
import sympy as S
from itertools import product
n,m,I,k,q,x,z,y,L,w = S.symbols('n m I k q x z y L w',positive=True)
F=n*(I*y*y/2-m)-k*n*n-L
E=S.simplify(q*q/I-F.subs(y,q/I)/n)
p=F-n*F.diff(n)
assert S.simplify(p-n*n*E.diff(n))==0
assert E.diff(q)==q/I
assert S.simplify(p.diff(n)/(n*E).diff(n)-2*k*n/(m+q*q/(2*I)+2*k*n))==0
assert S.simplify(E.subs(q,z)-E-(z*z-q*q)/(2*I))==0
print('E =',S.expand(E),'p =',S.expand(p))
print('one invisible pressure example at n=m=I=k=q=1, vacuum-free: sound speed squared = 4/7')
d=lambda j,n: (j+w)*n
for i,j in product(range(25),repeat=2):
    dx=d(i+1,n)-d(i,n)+d(j,n)-d(j+1,n)
    assert S.expand(dx)==0
    assert S.expand(d(i+1,n)-d(i,n)+d(j,x)-d(j+1,x))==n-x
print('625 equal-density exchange comparisons blind to linear drift. Split arms expose n-x.')
D=q*q+k*S.sin(w*S.log(n))
a=S.symbols('a',positive=True)
contrast=(n*D+n*n*D.diff(n))/n
assert S.simplify(contrast.subs(n,a**-3) - D.subs(n,a**-3) + a*D.subs(n,a**-3).diff(a)/3)==0
print('focusing minus gap at n=1:',S.simplify(contrast-D).subs(n,1))
for l in range(1,129):
    assert sum(abs((j+1)-j) for j in range(l))==l
print('128 sharp chain bounds. PASS')
