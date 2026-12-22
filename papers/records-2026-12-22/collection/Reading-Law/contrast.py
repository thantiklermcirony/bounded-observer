"""Cross-check spatial returns against time series with different clock forces."""
from math import sin,cos,log,sqrt,asin
from scipy.integrate import solve_ivp
import numpy as np
from returns import loop,L

def infer(mu,nu,i):
    def angle(h):
        a,b=loop(mu,nu,i,h)
        return asin((a-b)/4)
    a,b=angle(L),angle(2*L)
    return 0. if a<1.e-12 else log(b/a-1)/L

def record(p,q,V0,slope,stop):
    # All launches have a=u=w=g=J=1. Potential V0+slope*sin(T).
    P=p+q
    assert V0>=abs(slope) and P>0
    H=sqrt((p*p+p*q+q*q+2+0.5/P**2+V0)/3)
    def ode(t,y):
        u,l,m,hx,hy,hz,v,c,T=y
        b=l*m/P
        V=V0+slope*sin(T)
        th=hx+hy+hz
        return (-u*hx, l*(p*v-hy), m*(q*v-hz),
                V+(1+p*p+q*q)*u*u-b*b/2-th*hx,
                V+p*P*u*u+l*l+b*b/2-th*hy,
                V+q*P*u*u+m*m+b*b/2-th*hz,
                P*(u*u-b*b)-p*l*l-q*m*m-th*v,
                -th*c-slope*cos(T),c)
    out=solve_ivp(ode,(0,stop),(1.,1.,1.,H,H,H,0.,1.,0.),
                  t_eval=np.linspace(0,stop,21),rtol=5.e-14,atol=1.e-15,method='DOP853')
    assert out.success
    u,l,m,x,y,z,v,c,T=out.y
    b=l*m/P
    ham=x*y+x*z+y*z-(p*p+p*q+q*q)*u*u-(c*c+v*v+u*u+l*l+m*m+b*b)/2-V0-slope*np.sin(T)
    mom=P*x-p*y-q*z-v
    assert max(abs(ham))<2e-11 and max(abs(mom))<2e-11
    S=np.log(u*l*m)
    A=np.log(m/l)
    def second(a,b):
        # second derivative of b with respect to a at the first record
        assert min(abs(np.diff(a)))>1.e-7
        r=a[-1]-a[0]
        coeff=np.polynomial.polynomial.polyfit((a-a[0])/r,b,6)
        return 2*coeff[2]/(r*r)
    return H,-second(T,S),second(S,A)

def check(p,q,V0,slope):
    a,b=infer(p,q,1),infer(p,q,2)
    t=1/(a+b)**2
    rho=2+t/2+V0
    Hp=sqrt(rho/3+(a+b)**2/4+(a-b)**2/12)
    signal=(a*a-b*b)*(1+t)/(9*Hp**2)
    D=6*Hp**2-1-t/2+V0+(a+b)**2*t+3*Hp*slope
    H,raw,ratio=record(p,q,V0,slope,.020)
    H2,raw2,ratio2=record(p,q,V0,slope,.010)
    assert abs(H-Hp)<1e-10 and abs(H2-H)<1.e-13
    assert abs(raw-D)<1e-5 and abs(raw2-D)<1e-6
    assert abs(ratio-signal)<1e-6 and abs(ratio2-signal)<1e-7
    print('%6.2f %6.2f %4.1f %6.2f  %8.5f  %10.6f  %11.7f %11.7f   %.2g   %.2g' %
          (p,q,V0,slope,H,raw2,signal,ratio2,abs(ratio-signal),abs(ratio2-signal)))
    return raw2,ratio2

if __name__=='__main__':
    print('Synthetic tests. Same initial ruler density, clock rate, coupling and stretches.')
    print(' p     q     V0    slope        H      raw D     ratio pred   from record  errors .02 and .01')
    for pair in ((.5,.5),(.75,.25),(1.,0.),(1.5,-.5),(.25,.75),(.8,-.1)):
        check(*pair,0.,0.)
    results=[check(.75,.25,.4,s) for s in (-.4,0.,.4)]
    assert np.ptp(np.array(results)[:,1])<1e-7 and np.ptp(np.array(results)[:,0])>2
    print('Clock-force control passed. Scores use one-sided numerical fits, no noise added.')
