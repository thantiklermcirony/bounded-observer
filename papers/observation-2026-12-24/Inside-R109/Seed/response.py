"""Coordinate Taylor test. Derive the Christoffel symbols from the kinetic metric."""
import sympy as sy
from sympy import Matrix as Mat
phi,X,Y,a,C,omega,V,c,s,x=sy.symbols("phi X Y a C omega V c s x", real=True)
q=(phi,X,Y)
g=(sy.S.One,sy.exp(-a*phi),sy.exp(-a*phi+X**3/3))
def christ(i,j,k):
    return sy.factor(((i==k and g[i].diff(q[j]) or 0)
                     +(i==j and g[i].diff(q[k]) or 0)
                     -(j==k and g[j].diff(q[i]) or 0))/(2*g[i]))
table={(i,j,k):christ(i,j,k) for i in range(3) for j in range(3) for k in range(3)}
def along(expr,vec):
    return sum(expr.diff(q[i])*vec[i] for i in range(3))
def connection(u,v,direction=None):
    return Mat([sum((f if direction is None else along(f,direction))*u[j]*v[k]
                for (ii,j,k),f in table.items() if i==ii and f!=0) for i in range(3)])
def at0(u):return u.subs(x,0)
w=V*Mat([c,s*sy.cos(omega*x)/sy.sqrt(g[1]),s*sy.sin(omega*x)/sy.sqrt(g[2])])
acc=-w/C-connection(w,w)
jerk=w.diff(x,2)-acc/C+w/C**2-connection(w,w,w)-2*connection(w,acc)
v0,u0=at0(w),at0(acc)
p,b,d=[at0(f.diff(x)) for f in (w,acc,jerk)]
# Expand the metric at a target point. Hold v0 fixed when taking its Hessian.
g1=[along(f,v0) for f in g]
g2=[along(f,u0)+sum(f.diff(q[j],q[k])*v0[j]*v0[k] for j in range(3)
                    for k in range(3)) for f in g]
second=sum(g[i]*p[i]**2 for i in range(3))
third=sum(g[i]*p[i]*b[i]+g1[i]*p[i]**2 for i in range(3))
fourth=sum(g[i]*(b[i]**2/4+p[i]*d[i]/3)+g1[i]*p[i]*b[i]+g2[i]*p[i]**2/2 for i in range(3))
AA=V**2*omega**2*s**2
assert sy.simplify(second-AA)==0
assert sy.simplify(third+AA/C)==0
f=sy.factor(sy.expand(sy.simplify(fourth/AA)).subs(c**2,1-s**2))
K=-a**2/4+s**2*sy.exp(a*phi)*(-X-X**4/4)
assert sy.simplify(f-11/(12*C**2)+omega**2/3+V**2*K/3)==0
difference=sy.factor(AA*(f.subs(X,1)-f.subs(X,-1)))
assert sy.simplify(difference-sy.Rational(2,3)*omega**2*s**4*V**4*sy.exp(a*phi))==0
print("Second and third order agree")
print("Normalized fourth coefficient:",sy.expand(f))
print("Difference (+) minus (-), divided by kappa:",difference)
print("PASS")
