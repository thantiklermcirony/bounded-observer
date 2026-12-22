"""Joint readout of dust and redshifting energy. See Transfer.md."""
import math
import numpy as np
from scipy.integrate import solve_ivp
from scipy.special import ndtr
from scipy.optimize import minimize
from response import solve
def gradient(a,R=.5,y0=(1.,0.)):
    # columns for initial r,J, rows for r,J,T,S
    def rhs(t,v):
        r,j,T,S=v[:4]
        pot=1.5*(t*r*r+1/(r*r*t**3))+j*j/(6*t**3)+1-R+R/t
        rate=2*math.sqrt(t/pot)
        grad=np.array([3*t*r-3/(r**3*t**3),j/(3*t**3)])
        hess=np.diag([3*t+9/(r**4*t**3),1/(3*t**3)])
        M=rate*(hess-np.outer(grad,grad)/(2*pot))
        N=-rate*grad/(2*pot)
        rows=np.vstack([M[1],-M[0],N,N/t])@v[4:8].reshape(2,2)
        return np.r_[rate*grad[1],-rate*grad[0],rate,rate/t,rows.ravel()]
    sol=solve_ivp(rhs,(1,a),np.r_[*y0,0.,0.,np.eye(2).ravel(),np.zeros(4)],
                  rtol=2.e-13,atol=2.e-14,method="DOP853",dense_output=True)
    assert sol.success
    return sol.sol

def matrix(y):
    # rescale x=sqrt(6) xi, p=pi/sqrt(6) such that vacuum var=1/2 both
    return y[-4:].reshape(2,2)@np.diag([1/math.sqrt(6),math.sqrt(6)])
def target(u=.5):
    return (1+math.sqrt(1-math.exp(-3*u*u)))/2
def guess(z,mass=None,u=.5):
    # z rows (q,p), D=exp(i(p X-q P)).
    q,p=z.T
    if mass is None:mass=np.ones(len(q))/len(q)
    dq=q[:,None]-q
    dp=p[:,None]-p
    angle=(q*p[:,None]-p*q[:,None])*.5
    delta=np.sqrt(mass[:,None]*mass)*np.exp(-.25*(dq**2+dp**2)+1j*angle)
    gap=-2j*np.sin(dq*math.sqrt(1.5)*u)*delta
    return .5+np.sum(abs(np.linalg.eigvalsh(gap)))/4

def grid(n,h):
    x=(np.arange(n)-(n-1)/2)*h
    return np.c_[np.repeat(x,n),np.tile(x,n)]

def ten():
    q=np.repeat(np.arange(5)-2,2)*1.25
    p=np.tile([-.625,.625],5)
    m=np.repeat([5.,8.,9.,8.,5.],2)**2
    return np.c_[q,p],m/m.sum()

if __name__=="__main__":
    f=gradient(6)
    print("a   normalized rows T,S    determinant    largest absolute required coefficient")
    grid10,w=ten()
    for a in [1.02,1.05,1.2,1.5,2,3,4,5,6]:
        G=matrix(f(a))
        controls=np.c_[-grid10[:,1],grid10[:,0]]@np.linalg.inv(G)
        assert np.max(abs(controls@G-np.c_[-grid10[:,1],grid10[:,0]]))<1.e-8
        print("%.2f"%a,*("%.9g"%v for v in (*G.ravel(),np.linalg.det(G),abs(controls).max())))
    for j in (0,1):
        d=np.eye(2)[j]*1.e-5
        g=(gradient(6,y0=np.array([1.,0])+d)(6)-gradient(6,y0=np.array([1.,0])-d)(6))/(2.e-5)
        assert max(abs(g[2:4]-f(6)[8:].reshape(2,2)[:,j]))<1.e-6
    print("ten levels %.9f one-response %.9f whole input %.9f"%(guess(grid10,w),ndtr(.5*math.sqrt(3)),target()))
    for m,n,h,k,hx,hy in [(6,3,1.30,1.30,1.43,1.63),(9,7,1.30,1.34,1.15,1.45),
                            (14,12,1.26,1.30,.87,1.18),(20,16,1.23,1.27,.68,1.04)]:
        x=np.repeat(np.arange(m)-(m-1)/2,n)
        y=np.tile(np.arange(n)-(n-1)/2,m)
        v=np.exp(-hx*x*x/m-hy*y*y/n)
        value=guess(np.c_[h*x,k*y],v/v.sum())
        assert value<target()
        print("levels %3d  %.9f"%(m*n,value))
