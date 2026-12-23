"""Exact rational checks for the fixed-velocity reserve and the eight-stream split."""
from itertools import combinations
import sympy as s
if not __debug__: raise RuntimeError("enable assertions")
Q=s.Rational
axes=s.eye(3).columnspace()
speeds=[s.zeros(3,1)]
for speed in (Q(3,5),Q(24,25)):
    for x in axes:
        speeds.extend([speed*x,-speed*x])
for i,j in combinations(range(3),2):
    w=Q(24,25)*(Q(3,5)*axes[i]+Q(4,5)*axes[j])
    speeds.extend([w,-w])
def column(v):
    r=s.sqrt(1-v.dot(v))
    assert r.is_Rational and r>0
    return s.Matrix([1,*v,*(x*x for x in v),*(v[i]*v[j] for i,j in combinations(range(3),2)),r,*(r*x for x in v)])
A=s.Matrix.hstack(*map(column,speeds))
assert A.shape==(14,19) and A.rank()==14
B=A.T*(A*A.T).inv()
assert A*B==s.eye(14)
print("Velocity columns, rank",A.cols,A.rank())
c=[sum(abs(t) for t in B.row(i)[:10]) for i in range(19)]
for i in range(1,19,2):
    c[i]=c[i+1]=max(c[i:i+2])
print("Paired coefficient bounds")
print(*c)
C=sum(c)
print("Sum",C,float(C))
print("Threshold",float(C*Q(102,100)**5))
assert C*Q(102,100)**5<120
assert (A*s.Matrix(c))[1:4]==[0,0,0]
assert (A*s.Matrix(c))[11:14]==[0,0,0]
# Unit-energy normalized scalar, lifted into the stress columns.
t,x,y,z=s.symbols('t x y z',real=True)
v=s.Matrix([x,y,z])
rho=(t**2+v.dot(v))/2
S=v*v.T+s.eye(3)*(t**2-v.dot(v))/2
target=s.Matrix([rho,*(-t*v),*S.diagonal(),S[0,1],S[0,2],S[1,2],0,0,0,0])
assert (A*(B*target)-target).applyfunc(s.expand)==s.zeros(14,1)
print("All stress and number-current components matched symbolically.")
# Four-square identity for the complementary count-preserving split.
a=s.Symbol('a',positive=True)
b=s.Matrix(s.symbols('b:3'))
expr=a*(v-b*t/a).dot(v-b*t/a)+(a-b.dot(b)/a)*t*t
assert s.expand(expr-2*(a*rho-t*b.dot(v)))==0
print("Four-square identity verified.")
lam=Q(1,160000)
assert 40*lam==Q(1,4000)
assert Q(211,1000000)/36<lam
variance=(Q(24,10)**2/2+36*Q(566048,1000000)/8)/10**8
ztest=Q(366,100)
assert Q(854,10**6)**2>ztest**2*variance
exp_lower=sum((ztest**2/2)**i/s.factorial(i) for i in range(26))
assert 1/(exp_lower*ztest*Q(5,2))<Q(14,100000)
print("Gain 1/6, separate probe law: z > 3.66, limiting error below 0.00014.")
print("No claim of dynamical conversion or preservation of the test-field law under backreaction.")
