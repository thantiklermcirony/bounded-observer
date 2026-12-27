"""R244 compact drives. Exact polynomial tests and independent integrations."""
import numpy as np
import sympy as sy
from scipy.integrate import solve_ivp
x=sy.Symbol('x')
D=sy.Symbol('D')
g=sy.Symbol('g')
def P(expr):return sy.Poly(expr,x,domain=sy.QQ)
def A(p):
    return P(1+x)*(P(1+x**2)*p.diff()).diff()
def apply(p,gs):
    for c in gs:p=A(p)+p.mul_ground(c)
    return p
def exact(gs):
    u=P(x**9*(1-x)**9)
    J=apply(u,gs)
    assert not J.is_zero
    for i,c in enumerate(gs):
        q=apply(u,gs[:i]+gs[i+1:])
        assert apply(q,[c])==J and all(q.eval(v)==q.diff().eval(v)==0 for v in (0,1))
    for i in range(1,16):
        w=sy.Rational(i,16)
        Q,R=sy.div(sy.prod(D+c for c in gs),D+w,D)
        assert R==sy.prod(c-w for c in gs)
        t=P(0)
        for a in sy.Poly(Q,D).all_coeffs():t=A(t)+u.mul_ground(a)
        assert apply(t,[w])+u.mul_ground(R)==J
        assert all(t.eval(v)==t.diff().eval(v)==0 for v in (0,1))
    return J,u
gs=[sy.Rational(3,8),sy.Rational(1,2)]
for t in (gs,gs*2,gs+[sy.Rational(1,4)]):
    J,u=exact(t)
print("45 exact division and compact boundary tests. Repeated factors included.")
J,u=exact(gs)
# Factor polynomials before integration to reduce cancellation near x=1.
j,f=[sy.lambdify(x,sy.factor(y.as_expr()),"numpy") for y in (J,u)]
def flow(t,y,g):
    q,p,v,w=y
    return (p/(1+t*t),(j(t)-g*q)/(1+t),w/(1+t*t),(f(t)-g*v)/(1+t))
for h in np.linspace(.25,.625,25):
    s=solve_ivp(flow,[0,1],[0.]*4,args=(h,),method='DOP853',rtol=1e-12,atol=1e-16)
    assert s.success
    q,p,v,w=s.y[:,-1]
    assert max(abs(np.array([q,p])-(.375-h)*(.5-h)*np.array([v,w])))<1e-13
print("25 integrations with variable B and W confirmed the endpoint factor.")
# With scaled time x=t/d, B=1+t² and W=1/(1+t) check n=2.
phi=(4*x*(1-x))**6
bump=sy.lambdify(x,[sy.factor(phi.diff(x,n)) for n in (0,1,2)],'numpy')
xgrid=np.linspace(0,1,601)
F,D1,D2=bump(xgrid)
norm=np.trapezoid(D2**2,xgrid)
for d in [.2,.05,.0125]:
    t=d*xgrid
    B=1+t**2
    W=1/(1+t)
    base=(B*D2+2*d*t*D1)/W
    def source(x,y,h):
        v,p,z,w=y
        return [p/(1+(d*x)**2),(bump(x)[0]-d*d*h*v)/(1+d*x),
                w/(1+(d*x)**2),-d*d*(v+h*z)/(1+d*x)]
    slopes=[]
    for h in np.linspace(.25,.5,21):
        sol=solve_ivp(source,[0,1],[0.]*4,args=(h,),t_eval=xgrid,method='DOP853',rtol=1e-11,atol=1e-13)
        assert sol.success
        v,p,z,w=sol.y
        f=(.375-h)*(.5-h)
        q=base+d*d*(.875-h)*F+d**4*f*v
        grad=-d*d*F+d**4*((2*h-.875)*v+f*z)
        slopes.append(np.trapezoid(q*q+2*h*q*grad,xgrid)/norm)
    assert min(slopes)>.98
    print("d %.4f normalized derivative range for g integral q^2: %.7f to %.7f"%(d,min(slopes),max(slopes)))
assert max(slopes)<1.02
print("63 sensitivity checks on the shear source. Full coupled runs are separate.")
