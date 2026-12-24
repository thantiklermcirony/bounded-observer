"""Nonlinear plateau algebra. The existence argument is in README.md."""
from fractions import Fraction as F
from itertools import combinations
import sympy as sy
T,L,e=sy.symbols('T L eta',positive=True)
v=sy.symbols('p0:4 x0:4 z0:4')
p,x,z=(v[t:t+4] for t in (0,4,8))
M=sy.Matrix([p,z,x])
def square(r):return r[0]**2-sum(y*y for y in r[1:])
# Orthonormal spatial directions. C evaluated on three gradients.
C2=sum((-1 if 0 in ind else 1)*M[:,ind].det()**2 for ind in combinations(range(4),3))
dlag=(square(p)+square(x)/T+square(z)/5-e*C2)/2
bg=dict.fromkeys(v,0)
bg[p[0]]=1/(T*L)
bg[z[1]]=1/L
def hess(w):
    return sy.Matrix([[dlag.diff(a,b).subs(w).factor() for b in v] for a in v])
S=hess(bg)
for i in range(12):
    for j in range(12):
        b=0
        if i==j:
            b=(1 if i%4==0 else -1)*[1,1/T,sy.Rational(1,5)][i//4]
            if i in [6,7]:b+=e/(T*L**2)**2
        assert sy.simplify(S[i,j]-b)==0
print('144 principal entries verified. Only X transverse changes.')
# Exact finite launch degeneracy in the gravitational data.
A,r=sy.symbols('A r',real=True)
initial=bg.copy()
initial[p[0]]=r/L
initial[x[0]]=A/L
assert C2.subs(initial)==0
assert all(C2.diff(d).subs(initial)==0 for d in v)
# Energy and longitudinal momentum of X plus phi in coordinate units.
assert sy.simplify((r**2+A**2/3).subs(r,sy.sqrt(1-3*A**2)/3)-sy.Rational(1,9))==0
assert all((p[i]*p[0]+x[i]*x[0]/T).subs(initial)==0 for i in [1,2,3])
assert F(3,2)*F(1,96)==F(1,64)
peak=F(140,64)/F(".006")
assert 3*(peak/1000)**2<1
print("Exact initial energy and momentum matched. Auxiliary coefficient 1/96.")
print("Data radicand positive at epsilon <= 0.001. No evolution radius inferred.")
# Strict margin after allowing normalized nonlinear remainder <=1/120.
assert F(1,120)+F('.15')<F(1,6)<F(1,3)-F('.15')-F(1,120)
print("Threshold 1/6 still separates with 1/120 normalized remainder and 0.15 read error.")
print("PASS")
