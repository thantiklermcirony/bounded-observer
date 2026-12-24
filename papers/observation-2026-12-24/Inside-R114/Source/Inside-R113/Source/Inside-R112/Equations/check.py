"""R112 Equations. Symbolic identities and exact rational bounds, no integration."""
from fractions import Fraction as Q
from math import comb
from itertools import combinations
import sympy as s

if not __debug__:
    raise RuntimeError("Enable assertions")


def zero(e):
    assert s.cancel(e) == 0, e


# Orthonormal fields. z=1/a, Y stands for the proper-time derivative.
P,z,Y,F,K,W,q,eta,r,kap = s.symbols('P z Y F K W q eta r kap')
ha,hb,hc = s.symbols('ha hb hc')
theta = ha+hb+hc
C = s.Rational(1,5)
D = eta*z*z*W
d = D*P*P
lag = ((1+D)*P**2+F*(Y**2+K-W-q**2*z**2)-C*z**2)/2
rho = ((1+D)*P**2+F*(Y**2+K+W+q**2*z**2)+C*z**2)/2+r
press = [lag+(C+F*q**2)*z**2-d, lag+F*W-d, lag]
zero(P*lag.diff(P)+Y*lag.diff(Y)+2*K*lag.diff(K)-lag+r-rho)
zero(lag-z*lag.diff(z)-press[0])
zero(lag-2*W*lag.diff(W)-press[1])
for p,src in zip(press,[(C+F*q**2)*z**2,F*W,d]):
    zero(p+(rho-sum(press))/2-src-r/2)
zero((rho+sum(press))/2-(P**2+F*(K+Y**2)+r/2))

# A single arbitrary pair and its spatial and temporal derivatives.
t,k,x,v,B = s.symbols('t k x v B')
unit = s.Matrix([s.cos(k*t),s.sin(k*t)])
rot = s.Matrix([-s.sin(k*t),s.cos(k*t)])
assert s.trigsimp(unit.dot(unit))==s.trigsimp(rot.dot(rot))==1
zero(unit.dot(rot))
assert unit.diff(t,2)==-k**2*unit
pair = lag.subs({K:v**2,W:(k*x/B)**2})
vd = (P-theta)*v-(1-eta*z**2*P**2/F)*k**2*x/B**2
zero(pair.diff(v,v)*vd+(theta-P)*pair.diff(v)-pair.diff(x))
zero(lag.diff(P)-(1+D)*P)
zero(-F*lag.diff(F)+F*(Y**2+K-W-q**2*z**2)/2)
print("Lapse, pressure, trace reversal, pair flux and scalar equations passed")

# M denotes sum k^2 u udot / b^2. Verify exchange terms in the full energy.
M = s.Symbol('M')
dW = 2*M-2*hb*W
dK = 2*(P-theta)*K-2*(1-eta*z**2*P**2/F)*M
dD = eta*z**2*(dW-2*ha*W)
dP = -theta*P-(dD*P+F*(Y**2+K-W-q**2*z**2)/2)/(1+D)
rates = {W:dW,K:dK,P:dP,F:-P*F,z:-ha*z,Y:(P-theta)*Y,r:-theta*r}
drho = sum(rho.diff(var)*val for var,val in rates.items())
H = [ha,hb,hc]
zero(drho+sum(i*(rho+p) for i,p in zip(H,press)))
constraint = ha*hb+hb*hc+hc*ha-kap*rho
dh = [kap*(p+(rho-sum(press))/2)-theta*i for i,p in zip(H,press)]
zero(sum((theta-i)*j for i,j in zip(H,dh))-kap*drho+2*theta*constraint)

# Direct Christoffel contraction for diagonal Bianchi I.
time = s.Symbol('time')
scale = [s.Function(name)(time) for name in ('a','b','c')]
metric = s.diag(-1,*[a**2 for a in scale])
I = range(4)
def deriv(f,i):
    return f.diff(time) if i==0 else s.S.Zero
def G(i,j,k):
    return (deriv(metric[i,k],j)+deriv(metric[i,j],k)
            -deriv(metric[j,k],i))/(2*metric[i,i])
def ric(i,j):
    return sum(deriv(G(k,i,j),k)-deriv(G(k,i,k),j)+
               sum(G(k,k,l)*G(l,i,j)-G(k,j,l)*G(l,i,k) for l in I) for k in I)
rates = [a.diff(time)/a for a in scale]
zero(ric(0,0)+sum(v.diff(time)+v**2 for v in rates))
for i,v in enumerate(rates,1):
    zero(ric(i,i)/metric[i,i]-v.diff(time)-v*sum(rates))
for i,j in combinations(I,2):
    zero(ric(i,j))
print("All Ricci components, energy conservation and constraint propagation passed")

# Principal forms: evaluate the second variation of each alternating minor.
# Rotate the internal X basis to two orthogonal directions carrying velocity
# v0 and gradient w0. A third direction has zero background derivatives.
v0,w0 = s.symbols('v0 w0')
p,j,u,g,o = [s.symbols(ch+'0:4') for ch in ('p','j','u','g','o')]
base = [(P,0,0,0),(0,z,0,0),(v0,0,0,0),(0,0,w0,0),(0,0,0,0)]
delta = [p,j,u,g,o]
def norm2(dv):
    out = 0
    for ix in (2,3,4):
        for cols in combinations(range(4),3):
            def minor(changed):
                return s.Matrix([[(dv if i in changed else base)[i][c]
                                  for c in cols] for i in (0,1,ix)]).det()
            lin = sum(minor([i]) for i in (0,1,ix))
            quad = sum(minor(b) for b in combinations((0,1,ix),2))
            out += (1 if 0 in cols else -1)*(lin**2+2*minor([])*quad)
    return s.expand(out)
zero(norm2([(a[0],0,0,0) for a in delta])-z**2*w0**2*p[0]**2)
sp = norm2([(0,*a[1:]) for a in delta])
expect = (P**2*w0**2*(j[1]**2+j[3]**2)-z**2*w0**2*p[3]**2+
          z**2*sum((P*u[i]-v0*p[i])**2+P**2*(g[i]**2+o[i]**2) for i in (2,3))+
          2*P**2*z*w0*(2*j[1]*g[2]-j[2]*g[1]))
zero(sp-expect)
alpha,beta,gamma = s.symbols('alpha beta gamma',positive=True)
def block(x,y,c):
    return s.Matrix([[1-x,c],[c,1-y]]).det()
zero(block(gamma,alpha,s.sqrt(gamma*alpha))-(1-gamma-alpha))
zero(block(beta,alpha,-2*s.sqrt(beta*alpha))-(1-alpha-beta-3*alpha*beta))
zero(block(0,0,s.sqrt(beta*alpha))-(1-alpha*beta))
print("Direct 3-form Hessians and spatial two-by-two block determinants passed")

# Specified cosine launch and global background bounds.
weights = [Q((2 if i else 1)*comb(12,6+i),4096) for i in range(7)]
assert sum(weights)==1 and min(weights)>0
for n in range(-6,7):
    assert weights[abs(n)]/(2 if n else 1)==Q(comb(12,6+n),4096)
nu,mu = Q(1,10),Q(1,1000)
p2 = Q(1,36)-(nu**2+mu)/3
assert p2>0
ha0,h0 = (Q(1,6)+Q(9,20)+Q(1,64))/2,Q(1,12)
th0 = ha0+2*h0
rho0 = (p2+(nu**2+Q(1,192))/3+Q(1,20))/2+mu/6
assert 2*ha0*h0+h0**2==Q(3,2)*rho0
assert rho0==Q(229,5760) and th0==Q(309,640)
assert 2*rho0<Q(283,1000)**2
assert Q(283,1000)*Q(3,5)<Q(1,4)
bound = 5*12*rho0*th0**2/Q(3,2)
assert bound<Q(371,1000)
def test(x,y):
    return x+y+3*x*y
lo,hi = test(3*bound/4,bound),test(bound,9*bound/16)
assert max(lo,hi)<Q(97,100)
print("Initial K =",nu**2,"P^2 =",p2,"rho =",rho0,"theta =",th0)
print("Global coefficient bound %.9f, raw determinant loss <= %.9f (rounded)"%
      (float(bound),float(max(lo,hi))))
print("PASS")
