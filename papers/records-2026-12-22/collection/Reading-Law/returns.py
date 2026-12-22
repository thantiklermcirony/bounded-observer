"""Synthetic finite parallel transports computed in coordinates, then inverted.
No expansion or clock acceleration enters the inversion. Angles use radians."""
from itertools import product
from math import exp, expm1, sqrt, log, asin, sin, pi
import numpy as np
from scipy.integrate import solve_ivp

L, W, bound = 0.4, 0.4, 1.5
assert W*bound*expm1(2*L*bound)<pi/2

def rotation(i, a):
    R=np.eye(3)
    R[0,0]=R[i,i]=np.cos(a)
    R[i,0]=np.sin(a)
    R[0,i]=-np.sin(a)
    return R

def loop(mu,nu,i,height):
    """Transport in coordinates ds²=dz²+exp(2mu z)dx²+exp(2nu z)dy²."""
    east=np.eye(3)[i]*W
    up=np.array([height,0.,0.])
    point=np.zeros(3)
    frame=np.eye(3)
    for step in (up,east,-up,-east):
        def ode(a,y):
            z=point[0]+a*step[0]
            C=np.zeros((3,3))
            for j,r in enumerate((mu,nu),1):
                C[0,j]=-r*exp(2*r*z)*step[j]
                C[j,0]=r*step[j]
                C[j,j]=r*step[0]
            return (-C@y.reshape(3,3)).ravel()
        sol=solve_ivp(ode,(0,1),frame.ravel(),method='DOP853',atol=1e-14,rtol=2e-13)
        assert sol.success
        frame=sol.y[:,-1].reshape(3,3)
        point+=step
    np.testing.assert_allclose(frame.T@frame,np.eye(3),atol=2e-12)
    k=mu if i==1 else nu
    np.testing.assert_allclose(frame,rotation(i,-W*k*expm1(k*height)),atol=2e-12)
    return tuple(float(np.trace(rotation(i,a)@frame)) for a in (pi/2,-pi/2))

def interval(data,err):
    def angle(x,y):
        s=(x-y)/4
        return asin(max(0.,s-err/2)),asin(min(1.,s+err/2))
    (a,b),(c,d)=[angle(*pair) for pair in data]
    upper=min(bound,sqrt(b*exp(bound*L)/(W*L)))
    lo,hi=-upper,upper
    if a>0:
        if c>b:lo=max(lo,log(c/b-1)/L)
        hi=min(hi,log(d/a-1)/L)
    assert lo<=hi
    return (lo,hi)

def price(x,y):
    low=max(0.,x[0]-y[1],y[0]-x[1])
    high=max(abs(x[0]-y[1]),abs(x[1]-y[0]))
    return low**2/12,high**2/12

def verify(mu,nu,eps):
    assert mu+nu>0
    signals=[[loop(mu,nu,i,h) for h in (L,2*L)] for i in (1,2)]
    assert max(abs(a) for data in signals for pair in data for a in pair)<=3.00001
    def invert(signs):
        inp=iter(signs)
        return [interval([[a+eps*next(inp) for a in pair] for pair in data],eps+5e-12)
                for data in signals]
    x,y=invert([0]*8)
    for signs in product((-1,1),repeat=8):
        A,B=invert(signs)
        assert A[0]<=mu<=A[1] and B[0]<=nu<=B[1]
        lo,hi=price(A,B)
        assert lo<=(mu-nu)**2/12<=hi
    # recover H^2 from curvature and density; compare to evolving model's launch constraint
    def exact(data):
        a,b=[asin((v-u)/4) for v,u in data]
        return 0. if abs(a)<1e-11 else log(b/a-1)/L
    m,n=map(exact,signals)
    rho=2+0.5/(mu+nu)**2
    pred=rho/3+(m+n)**2/4+(m-n)**2/12
    launch=(rho+(mu**2+nu**2+mu*nu))/3
    assert abs(launch-pred)<1e-10
    print('%6.3f %6.3f  [% .5f,% .5f] [% .5f,% .5f]  [%9.6f,%9.6f]  %9.6f %9.6f' %
          (mu,nu,*x,*y,*price(x,y),pred,(mu-nu)**2/2))
    return price(x,y)

if __name__=='__main__':
    print('Synthetic slice returns, a=w=s=u=1. W=L=0.4, absolute rate bound 1.5.')
    for eps in (1e-4,1e-3):
        print('Per-trace error',eps,'  intervals at central traces')
        print(' mu     nu        mu interval        nu interval       excess H^2 interval  H^2     excess D')
        for pair in ((.5,.5),(.51,.49),(.75,.25),(1.,0.),(1.5,-.5)):
            lo,hi=verify(*pair,eps)
            if pair==(.5,.5):assert lo==0
            if pair==(.75,.25) and eps==1e-4:assert lo>0
    print('All intervals contain the true excess for 256 sign corners per run.')
    r=.5
    for m in (1.,.5,.25,.125):
        theta=W*m*r*expm1(r*L*m)
        print('scale %5.3f, plain trace loss %.8g, quarter-turn contrast %.8g' %
              (m,4*sin(theta/2)**2,4*sin(theta)))
