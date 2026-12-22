"""Consistency checks of the reduced model, not a full evolution of a universe."""
from math import sqrt, asinh, exp, log
from scipy.special import betainc
from scipy.integrate import quad, solve_ivp
import numpy as np
if not __debug__:raise RuntimeError('Enable assertions.')
L=3
def step(x):
    return float(betainc(6,6,min(1,max(0,x))))
def launch(x):
    return 32*(1-step((x+1)/2))
def h(x):return step(x-2)*step(8-x)
def transverse(x):return step(x-3)*step(6-x)
def axial(x):return step(x-4)*step(7-x)
def potential(A,m,q,x):
    return A*launch(x)+sum((i+h(x)*j)**2 for i,j in zip(q,m))/(2*L)
def flight(A,m,q):
    V=lambda x:potential(A,m,q,x)
    # x=z^2 resolves the square-root singularity at launch.
    def density(z):return 8*z*sqrt(A/(V(0)-V(z*z)))
    tau=quad(density,0,3,points=[sqrt(j) for j in [1,2,3,7,8]],epsabs=1e-10)[0]
    assert 9<tau<12
    # Independent ray integration using Hamilton's equations.
    def deriv(t,y):
        x,k=y
        def speed(z):return 2772*(z*(1-z))**5 if 0<z<1 else 0.
        U=-16*speed((x+1)/2)
        H=speed(x-2)*step(8-x)-step(x-2)*speed(8-x)
        return [k/(32*A),-A*U-H*sum(j*(i+h(x)*j) for i,j in zip(q,m))/L]
    ray=solve_ivp(deriv,[0,tau],[0.,0.],method='DOP853',max_step=.04,rtol=1e-11,atol=1e-12)
    assert ray.success and abs(ray.y[0,-1]-9)<1e-7,ray.y[0,-1]
    E0=3*sqrt(3) if m else 4+sqrt(3)
    E=E0+16.5*A+sum(i*i for i in q)/(2*L)
    return tau,E,tau*sqrt(3*E)
def effective(alpha,E,lam):
    if lam==0:return alpha/sqrt(3*E)
    s=sqrt(E/lam)
    return (asinh(s)-asinh(s*exp(-alpha)))/sqrt(3*E)
def spin(A,m,q,scale):
    # Projected two-level equation with the scalar I part dropped.
    bias=(m[0]+q[0])/L if m else 0.
    speed=sqrt((potential(A,m,q,0)-potential(A,m,q,5))/(16*A))
    def rhs(x,v):
        X=transverse(x);Z=axial(x)*bias
        return 1j*scale/speed*np.array([Z*v[0]+X*v[1],X*v[0]-Z*v[1]])
    r=solve_ivp(rhs,[3,7],np.ones(2,dtype=complex)/sqrt(2),
                 method='DOP853',max_step=.01,rtol=1.e-10,atol=1.e-12)
    assert r.success and abs(np.linalg.norm(r.y[:,-1])-1)<1e-7
    return abs(r.y[0,-1])**2
print('Reduced triangle. L=3. No physical data.')
for A,m,q in [(1,[1,1],[0,0]),(3,[1,1],[0,0]),(3,[3,1],[0,0]),(3,[3,3],[.25,-.25]),(1,[],[])]:
    t,E,D=flight(A,m,q)
    for a in [0.1,1,5,40]:
        for lam in [0,1.e-22,0.1,1]:
            num=quad(lambda x:1/sqrt(3*(E+lam*exp(2*x))),0,a,epsabs=1e-10)[0]
            assert abs(num-effective(a,E,lam))<1.e-9
    # Inverse exact formula for zero vacuum density.
    assert abs(effective(D,E,0)-t)<1e-10
    probs=[spin(A,m,q,k) for k in (1,8,60)]
    if m:assert probs[-1]>.97
    else:assert all(abs(j-.5)<1e-7 for j in probs)
    print('A,m,q',A,m,q,'flight %.7f E %.7f D %.7f'%(t,E,D),'P(Z+) at T^(1/6)=1,8,60',*[round(i,7) for i in probs])
print('80 quadratures, 5 clock paths and 15 projected detector integrations checked.')
