"""Classical expansion time, gradients and limiting coherence. See Signal.md."""
import math
import numpy as np
from scipy.integrate import solve_ivp
from scipy.optimize import brentq, minimize_scalar

def rhs(a,y):
    r,j,E,T=y[:4]
    pot=1.5*(a*r*r+1/(r*r*a**3))+j*j/(6*a**3)+E
    rate=2*math.sqrt(a/pot)
    grad=np.array([3*a*r-3/(r**3*a**3),j/(3*a**3),1.])
    dr,dj,dE=rate*grad
    dy=[dj,-dr,0,rate]
    if len(y)==4:return dy
    hess=np.diag([3*a+9/(r**4*a**3),1/(3*a**3),0])
    M=rate*(hess-np.outer(grad,grad)/(2*pot))
    A=y[4:].reshape(3,3).copy()
    A[2]=[0,0,1]
    return np.r_[dy,(M[[1,0,2]]@A*np.array([[1],[-1],[1]])).ravel()]

def solve(af=12,z=0.,E=1.,A=1.,tangent=False):
    r=(1+z*z)**.25*A
    ini=[r,3*z/r,E,0.]
    if tangent:ini=np.r_[ini,np.eye(3)[:2].ravel(),0.,0.,0.]
    sol=solve_ivp(rhs,(1,af),ini,method='DOP853',rtol=3.e-13,atol=2.e-14,dense_output=True)
    assert sol.success
    return sol.sol

def read(y):
    # input rows r,j,E,T, then rows dr,dj,dT on initial (r,j,E)
    A,B,C=y[4:].reshape(3,3)
    assert abs(A[0]*B[1]-A[1]*B[0]-1)<1e-8
    return y[3],C[0],3*C[1],C[0]*C[0]/12+3*C[1]*C[1]

def predictions(t,lam,u=.5):
    T,b,R,V=t
    visibility=math.exp(-2*lam*lam*V)
    gain=abs(math.sin(2*lam*u*R))
    return .5*(1+gain),.5*(1+visibility*gain),visibility

def best(t,u=.5):
    B=2*abs(u*t[2])
    V=t[3]
    l=brentq(lambda l:B*math.cos(B*l)-4*V*l*math.sin(B*l),0,math.pi/(2*B))
    return l,predictions(t,l,u)[1]

if __name__=="__main__":
    f=solve(6,tangent=True)
    h=1.e-5
    rp,rm=solve(6,A=1+h),solve(6,A=1-h)
    jp,jm=solve(6,z=h),solve(6,z=-h)
    print("scale  time   dT/dr   dT/dz   variance   best-lambda   best-limit")
    for a in [1.5,2,2.5,3,4,5,6]:
        T=read(f(a))
        assert abs(T[1]-(rp(a)[3]-rm(a)[3])/(2*h))<1.e-6
        assert abs(T[2]-(jp(a)[3]-jm(a)[3])/(2*h))<1.e-6
        assert T[3]>=T[2]**2/3-1.e-12
        print("%3.1f"%a,*("%.8f"%x for x in (*T,*best(T))))
    t=read(f(3))
    cap=.5+.5*math.sqrt(1-math.exp(-.75))
    cross=math.asin(2*cap-1)/abs(t[2])
    print("mean-rule input crossing and first formal perfect phase %.8f %.8f"%(cross,math.pi/(2*abs(t[2]))))
    for l in [0, .5, 1., 1.5, 2., 2.5, 3.]:
        print("phase %.1f"%l,*("%.8f"%v for v in predictions(t,l)))
