"""Check mixed cones, the finite retarded kernel and reflected pulse."""
import numpy as np
import sympy as sy
from math import sqrt,cosh,sinh,exp,factorial
from tilt import bounds
from fractions import Fraction as F

rng=np.random.default_rng(74187)
def dens(m):return np.linalg.inv(m)*sqrt(-np.linalg.det(m))
def same(a,b):assert np.allclose(a,b,rtol=4e-10,atol=4e-10),(a,b)
for n in range(600):
    X=rng.normal(size=(2,2))
    S=X@X.T+np.eye(2)*.4
    A=sqrt(np.linalg.det(S))
    g=np.array([[0,.5],[.5,0]])
    W=rng.normal(size=(2,2))*.09
    while np.linalg.norm(W.T@S@W)>.32:W*=.75
    M=np.linalg.inv(S)-W@np.linalg.inv(g)@W.T
    gamma=g-W.T@S@W
    L=A*sqrt(np.linalg.det(M))
    same(L,sqrt(np.linalg.det(gamma)/np.linalg.det(g)))
    alpha=rng.uniform(.03,.97)
    b=L/A
    h=alpha+(1-alpha)*b
    gu=np.linalg.inv(g)
    direct=A*sqrt(-np.linalg.det(g))*(h*gu+(h-alpha)*gu@W.T@np.linalg.inv(M)@W@gu)
    x,y=alpha*A,1-alpha
    K=x*dens(g)+y*dens(gamma)
    same(K,direct)
    p,z,q=(W.T@S@W)[[0,0,1],[0,1,1]]
    c=(1-2*z)/L
    same(c,.5*np.trace(g@dens(gamma)/sqrt(-np.linalg.det(g))))
    same(-np.linalg.det(K),(x+y)**2+2*x*y*(c-1))
    same(c-1,4*p*q/(L*(1-2*z+L)))
    B=rng.normal(size=(2,2))
    while abs(np.linalg.det(B))<.3:B=rng.normal(size=(2,2))
    transformed=x*dens(B.T@g@B)+y*dens(B.T@gamma@B)
    same(np.linalg.det(transformed),np.linalg.det(K))
print("600 oblique frames, positive transverse shapes and base coordinate changes passed.")

# Retarded integral on a rectangle, integrated from the lower left.
def kernel(N,du,dv,fun):
    grid=np.linspace(0.,1.,N+1)
    product=fun(grid[:,None]*du,grid[None,:]*dv)*np.ones((N+1,N+1))
    w=np.ones_like(product)
    def primitive(x,axis):
        s=np.cumsum(x,axis=axis)-x*.5
        return s-np.take(x,[0],axis=axis)*.5
    for i in range(18):
        w=1+du*dv/N**2*primitive(primitive(w*product,0),1)
    return w[-1,-1]
for k in [-.7,.1,.8]:
    exact=sum(k**j/factorial(j)**2 for j in range(30))
    errors=[abs(kernel(n,1,1,lambda u,v:k)-exact) for n in [32,64,128,256]]
    assert all(a/b>3.98 for a,b in zip(errors,errors[1:]))
    print('Constant potential %+.1f, final kernel error %.2e'%(k,errors[-1]))

# Propagate in acoustic time across the center of each source window.
def pulse(g):
    # In coordinates (t,A,Q,D) integrate d/dtau using RK4.
    def coeff(a,q,d):
        k=(2*d+1/a)/q-q/(2*a)
        dt=d*k
        kt=(2*dt-q/a**2)/q-(2*d+1/a)*2*d/q**2-d/a+q*q/(2*a*a)
        b=(1+a)/2
        c=b+8*g*d
        ct=q/2+8*g*dt
        ctt=d+8*g*(dt*k+d*kt)
        P=b*c
        Pt=q/2*c+b*ct
        Ptt=d*c+q*ct+b*ctt
        r=np.sqrt(c/b)
        pot=(Ptt/(4*P)-3*Pt**2/(16*P**2)-Pt*(ct/c-q/(2*b))/(8*P))/r**2
        return P**.25,pot,r,dt
    def rhs(s):
        t,a,q,d=s
        _,_,r,dt=coeff(a,q,d)
        return np.array([1.,q,2*d,dt])/r
    state=np.array([0.,1.,2.,1.])
    rows=[state.copy()]
    n=256
    step=sqrt(1+8*g)*.001/n
    for _ in range(n):
        k1=step*rhs(state)
        k2=step*rhs(state+k1/2)
        k3=step*rhs(state+k2/2)
        k4=step*rhs(state+k3)
        state=state+(k1+2*k2+2*k3+k4)/6
        rows.append(state.copy())
    t,a,q,d=np.array(rows).T
    Z,U,r,_=coeff(a,q,d)
    idx=np.arange(n+1)
    i,j=n//8,n*7//8
    assert 0<t[i]<.00025 and .00075<t[j]<.001
    width=step*(j-i)
    R=kernel(128,width,width,lambda u,v:np.interp(i+(u+v)/(2*step),idx,U)/4)
    G=R/(2*Z[i]*Z[j])
    enclosing=bounds(F(1,1000),F(g))
    assert float(enclosing.l)<G<float(enclosing.r)
    print('Tilt g=%.3f. Point-pair response %.10f, interior correction %.3e'%(g,G,R-1))
for g in [.5,.375]:pulse(g)

# Closed polynomial check of the retarded reflection in Pulse section 3.
u=sy.symbols('u')
f=u*(1-u*u)**6
P=sy.diff((1-u*u)**6,u)**2
integ=lambda p:sy.integrate(p,(u,-1,1))
first=integ(P*sy.diff(f,u))
assert first!=0 and integ(sy.diff(P,u)*f)==-first
for alpha in [sy.Rational(1,2),sy.Rational(3,7),sy.Rational(1,9)]:
    d=(1-alpha)/2
    e=(1-alpha)/4
    left=alpha*(1-alpha)*integ(sy.diff(P,u)*f)/4
    assert -2*first*left==4*(e-d*d)*first*first/2
print("Canonical reflection and direct retarded response agree exactly on polynomial packets.")
