"""Compare a regulator-independent local tangent calculation to the mean model."""
import math
import numpy as np
from scipy.integrate import solve_ivp
from scipy.special import ndtr
J=np.kron(np.eye(2),np.array([[0.,1.],[-1.,0.]]))
g=.75
# Hamiltonian monomials in a,P,r,J_r order, at epsilon=1.
terms=[(-g/12,(-1,2,0,0)),(1/6,(-3,0,0,2)),(1.5,(1,0,2,0)),(1.5,(-3,0,-2,0))]
def hamilton(x,polynomial):
    value=0
    grad=np.zeros(4)
    H=np.zeros((4,4))
    for k,powers in polynomial:
        c=k*np.prod(x**np.array(powers))
        value+=c
        for i,n in enumerate(powers):
            if n==0:continue
            e=list(powers)
            e[i]-=1
            grad[i]+=k*n*np.prod(x**np.array(e))
            for j,m in enumerate(e):
                if m==0:continue
                d=e.copy()
                d[j]-=1
                H[i,j]+=k*n*m*np.prod(x**np.array(d))
    return value,grad,H
def rhs(t,y):
    x=y[:4]
    energy,grad,H=hamilton(x,terms)
    return np.r_[J@grad,(J@H@y[4:].reshape(4,4)).ravel()]
def integrated():
    y=np.r_[[1,-6/g,1,0],np.eye(4).ravel()]
    sol=solve_ivp(rhs,[0,8],y,method='DOP853',rtol=1e-12,atol=1e-13,dense_output=True)
    assert sol.success
    return sol.sol

def read(row,l=.01,w=.25,u=.5):
    x,A=row[:4],row[4:].reshape(4,4)
    assert np.max(abs(A.T@J@A-J))<1.e-8
    assert abs(hamilton(x,terms)[0]+1)<1.e-9
    a,p,r,j=x
    V=(r+l*j/3)**2+(l/r)**2
    grad=np.array([0,0,2*(r+l*j/3)-2*l*l/r**3,2*l*(r+l*j/3)/3])
    W=grad@A
    # Derivatives w.r.t. the sign parameter and all the initial canonical variables
    D=3*W[3]/V
    var=(W[0]*w)**2+(W[1]/(2*w))**2+W[2]**2/12+3*W[3]**2
    assert var+1e-9>=V*V*D*D/3
    c=1.
    prob=2*ndtr(c)-1
    f=c*math.exp(-c*c/2)/math.sqrt(2*math.pi)
    ang=prob*(1-prob)-2*f*f
    total=ang+6*f*f*var/V**2
    gap=abs(D)*u*math.sqrt(6)*f
    pm=ndtr(gap/math.sqrt(prob*(1-prob)))
    pq=ndtr(gap/math.sqrt(total))
    assert pq<=ndtr(math.sqrt(3)*u)+1e-8
    return V,D,var/V**2,ang,total,pm,pq
def mean(t,r):
    h,b,x,y,z,d,s=r
    return [-.375*(x+3*y+d),-b*h,2*(b*z-h*x),-6*h*y-2*b*z,b*(y-x)-4*h*z,-3*h*d,b]
def compare(z):
    r=math.sqrt(1+z*z)
    return solve_ivp(mean,[0,8],[math.sqrt(.75*r+.25),1,r,r,z,1,0],
                     method='DOP853',rtol=2e-13,atol=2e-14,dense_output=True).sol
def Vmean(r,l=.01):
    h,b,x,y,z,d,s=r
    return x/b**2+2*l*z/b**4+l*l*y/b**6
if __name__=='__main__':
    S=integrated()
    init=compare(0)
    delta=1e-5
    p,m=compare(delta),compare(-delta)
    print("time  V  slope  relative_variance  angle_noise  full_noise  product_success  reduced_success")
    for t in (0,1,2,3,4,5,6,7,8):
        values=read(S(t))
        print("%i"%t,*("%.6f"%v for v in values))
        assert abs(Vmean(init(t))-values[0])<1e-8
        assert abs((Vmean(p(t))-Vmean(m(t)))/(2*delta*values[0])-values[1])<1e-6
        assert abs(S(t)[0]*init(t)[1]-1)<1e-9
    print("geometry_width  reduced_success at 8")
    for w in (.05,.1,.25,.5,math.sqrt(.5),1.):
        print("%.7f %.6f"%(w,read(S(8),w=w)[-1]))
    from scipy.optimize import brentq
    cap=(1+math.sqrt(1-math.exp(-.75)))/2
    cross=brentq(lambda t: read(S(t))[5]-cap,7.35,7.4)
    print("sampled crossing in [7.35, 7.40]  %.8f"%cross)
    _,D,_,angle,_,_,_=read(S(8))
    a,p,r,j=S(8)[:4]
    l=.01
    v=(r+l*j/3)**2+(l/r)**2
    gr=np.array([0,0,2*(r+l*j/3)-2*l*l/r**3,2*l*(r+l*j/3)/3])
    A,B,C,E=gr@S(8)[4:].reshape(4,4)/v
    f=math.exp(-.5)/math.sqrt(2*math.pi)
    floor=angle+6*f*f*(C*C/12+3*E*E)
    print("upper bound for limiting count with independent geometry  %.8f"%ndtr(abs(D)*.5*math.sqrt(6)*f/math.sqrt(floor)))
