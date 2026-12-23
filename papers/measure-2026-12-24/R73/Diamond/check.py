"""Symbolic checks for the two independent consistency laws and their counterexamples."""
import sympy as p
from flint import arb as A,ctx
ctx.prec=160
q,c,g,k,r,X,Y,H,J,u,v,a,b,w,z,m,t=p.symbols('q c g k r X Y H J u v a b w z m t',real=True)
def exact(expr):
    assert p.factor(p.cancel(expr))==0
def chord(q,c,g,t):
    return 2*(1-c*g)/q-2*t
# Independent coefficients of S wedge L and S wedge R.
P,Q,R,T,l=p.symbols('P Q R T l')
exact((r*P+l*R)*T-(r*Q+l*T)*R-r*(P*T-Q*R))
# Verify path equality for projected chord law.
x1,x2=chord(q,c,g,t),chord(q,c,g,-t)
y1,y2=chord(q,b,g,-r*t),chord(q,b,g,r*t)
exact(r*(x1-x2)-(y2-y1))
# Two angles tilted about a common midpoint give opposite odd parts.
exact(r*((X+2*t)-(X-2*t))-((Y+2*r*t)-(Y-2*r*t)))
# Difference of weighted ordered costs with an extra quadratic term.
F=lambda y:y+m*y**2
exact((F(X+2*t)-F(X-2*t))-4*t*(1+2*m*X))
# A second distance law if only the two paths are checked.
S=lambda y:y-q*y**2/4
D=chord(q,b,g,-k*t)
E=chord(q,b,g,k*t)
exact(r*(S(x1)-S(x2))-(S(E)-S(D))-4*t*g*(k*b-r*c))
# The rotation current with the corresponding edge derivative loses the
# W wedge V coefficient when q and the dot product are nonzero.
exact(r*((1-q*x1/2)-(1-q*x2/2))-k*((1-q*D/2)-(1-q*E/2))-2*q*t*(r+k**2))
print('Cross ratio, chord balance, alternate balance and transverse current obstruction passed.')
# Exact failure of the inference at constant area. beta=1 suffices, all q.
for cost in (F,S):
    exact(((cost(x1)-cost(x2))-(cost(E)-cost(D))).subs({k:1,b:c}))
print('At fixed area the unweighted symmetry current permits other edge costs.')
# A flat nonlinear counterexample when only the route test is imposed.
# k(1 + 2m (k^2 W^2 + V^2)) is strictly increasing for k>=0.
rho=p.Rational(3,4)
M=2
V2=p.Rational(1,100)
W2=p.Rational(1,50)
def mismatch(l):
    return l*(1+2*M*(l**2*W2+V2))-rho*(1+2*M*(W2+V2))
assert mismatch(rho)<0 and mismatch(1)>0
assert mismatch(p.Rational(771,1000))<0<mismatch(p.Rational(773,1000))
print('Path-only solution has k between 0.771 and 0.773 with r=0.75.')
# Choose the alternative squared-sine cost in both signs of curvature.
for sign in [1,-1,-2]:
    d=A(1)/25
    s=(1-sign*d).sqrt()
    alpha=A(3)/4
    root=2*alpha**2*s**2/(1+(1-4*sign*d*alpha**2*s**2).sqrt())
    K=root.sqrt()
    assert abs(K*(1-sign*d*K**2).sqrt()-alpha*s)<A('1e-40')
    assert abs(K-alpha)>A('.005')
    print('q=%2d alternate contraction %.8f, constant current requires 0.75000000'%(sign,float(K)))
print('Local counterexamples passed.')
