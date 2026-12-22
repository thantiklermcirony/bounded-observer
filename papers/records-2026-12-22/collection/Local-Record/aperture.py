"""Short-window comparison. The limiting decision is proved in Resolution.md."""
from math import sin,pi,sqrt,log,erf,exp
import numpy as np
from scipy.integrate import solve_ivp
def success(c):
    return .5*(1+erf(1/sqrt(1+c)))
def row(c):
    return [c,success(c),success(2*c)]
def box(w,x):
    # For the numerical illustration use a box of width w. At an endpoint
    # the centre of the box is w/2 despite the expansion around x=0.
    N=int(1/w)
    R=16*N
    k=piD2=diff=0.
    for n0 in range(1,R+1,50000):
        n=np.arange(n0,min(n0+50000,R+1),dtype=float)
        f=np.cos(n*max(x,w/2))*np.sinc(n*w/(2*pi))
        v=np.where(n<=N,np.cos(n*x),0.)
        piD2+=np.sum(2*v*v/n)
        k+=np.sum(2*f*f/n)
        diff+=np.sum(2*(f-v)**2/n)
    # The remaining contribution of either tail is at most
    # sum 8/(n^3*w^2) <= 4/(R*w)^2.
    tail=4/(R*w)**2
    assert tail<=.015626 and diff+tail<12.
    assert abs(piD2-(2 if x==0 else 1)*log(1/w))<3
    return piD2,k,diff
def cost(B,alpha):
    w=B**(-alpha)
    # position coordinate variance 1/4, f_unit = 1 - cos(2 pi x), L2 squared = 3/2
    kick=3*pi/(4*w*B**2)
    # displacement d=2, absolute probability contrast .5, W=1
    lower=pi*.5**2/(8*w*(B**2+w*w))
    return w,kick,lower
def test():
    print('c   interior   endpoint')
    for c in [0,.01,.25,1,4,25,100,10000]:
        print('%g %.8f %.8f'%tuple(row(c)))
    assert .921<success(0)<.922 and .841<success(1)<.842
    print('centre, log width, pi D^2, finite box sum, squared replacement cost times pi')
    for x in [pi/3,0]:
        for i in [4,7,10,13,16]:
            w=2.**(-i)
            print('%.4f %.6f %.7f %.7f %.7f'%(x,-log(w),*box(w,x)))
    print('Box frequency tail <= 0.015626. Fixed-width illustrations only.')
    # Critical middle region. Even and odd directions in a tiny support
    # become indistinguishable from a constant correction in displacement norm.
    for N in [512,4096,32768]:
        n=np.arange(1,N+1,dtype=float)
        x=.8
        b=np.cos(n*x)
        d=sqrt(np.sum(2*b*b/n)/pi)
        dx=np.linspace(-1,1,21)/N
        delta=2/(pi*d)*np.sum(b[:,None]*(np.cos(n[:,None]*(x+dx))-b[:,None])/n[:,None],axis=0)
        assert np.max(abs(delta))*d<2/pi
        print('N=%5d D=%.6f maximum inner shift variation=%.6f'%(N,d,np.max(abs(delta))))
    # Check the tail propagator for the t-weighted equation in a rotating frame.
    for n in [1,3,11,51]:
        for T in [1,5,19]:
            def rhs(t,y):
                a=n*(t-T)
                r=np.array([[np.cos(a),np.sin(a)],[-np.sin(a),np.cos(a)]])
                m=np.array([[0.,0.],[-.25/(n*t*t),0.]])
                return (r.T@m@r@y.reshape(2,2)).ravel()
            out=solve_ivp(rhs,(T,T+4.),np.eye(2).ravel(),method='DOP853',rtol=1.e-10,atol=1.e-12)
            y=out.y[:,-1].reshape(2,2)
            assert out.success and np.linalg.norm(y-np.eye(2),2)<exp(1/(4*n*T))-1
            assert abs(np.linalg.det(y)-1)<1e-8
    print('12 area-weighted oscillator checks passed.')
    print('Power  w   example energy   necessary disturbance for contrast 0.5 on path d=2')
    for a in [1,1.5,2,2.5,3]:
        print('%.2f %.6g %.8g %.8g'%(a,*cost(100,a)))
    for a in [j/100 for j in range(50,351)]:
        r1=cost(100,a)
        r2=cost(1000,a)
        assert abs(r2[1]/r1[1]-10**(a-2))<1e-10
        assert r1[1]>r1[2] and r2[1]>r2[2]
        assert abs(r1[1]/r1[2]-24*(1+(r1[0]/100)**2))<1e-10
    print('301 growth exponents passed.')
if __name__=='__main__':test()
