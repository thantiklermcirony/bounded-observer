"""Smooth closed sign pulses. Normalize L=r0=1 and absorb 4*pi*G into c^2.
S4 denotes 4*G*hbar times coherent relative entropy, not accessible bits."""
from math import exp,sqrt
import numpy as np
from scipy.integrate import solve_ivp, quad
from scipy.optimize import root

def bump(x):
    return x*exp(1.-1./(1.-x*x)) if abs(x)<1 else 0.
N=quad(lambda x:bump(x)**2,-1,1,epsabs=1e-13)[0]

def flight(z,w,F,v=0.,rtol=2.e-11):
    assert 0<z-w<z+w<1 and F>0
    def rate(x,y):
        s=z+w*x
        r,p,J,U,V=y
        flux=F*bump(x)**2/N
        return (w*p,-flux/r,2*s*(1-s)*flux,s*s*flux/r,flux)
    y0=[1+v*(z-w),v,0.,0.,0.]
    out=solve_ivp(rate,(-1.,1.),y0,method='DOP853',rtol=rtol,atol=rtol*.003,max_step=.05)
    assert out.success
    r,p,J,U,total=out.y[:,-1]
    r+=p*(1-z-w)
    B=v-p
    D=1+v-r
    assert r>0 and abs(total-F)<2e-9
    s=1-D/B
    upper=2*D*s*(1+v*s)
    var=U-B*s*s
    assert min(var,upper-J)>-2.e-10
    if v==0:assert J+2*var<=upper+2e-9
    return np.array([D,B,J,upper,(1+v)**2-r**2,var])

def tune(D,B,w,v=0.):
    # Solve for fluence and centroid at fixed optical endpoints.
    s=1-D/B
    def eq(x):return flight(*[x[0],w,x[1],v])[:2]-[D,B]
    a=root(eq,[s,B*(1+v*s)],tol=1.e-11)
    assert a.success
    y=flight(a.x[0],w,a.x[1],v,rtol=2e-12)
    assert max(abs(y[:2]-[D,B]))<1.e-9
    return y,a.x

def main():
    print('r0=L=1. D, B, v, pulse halfwidth, centre, S4, sharp upper bound, tangent area cost')
    for D,B,v in [(.4,1.,0.),(.4,2.,0.),(.4,4.,0.),(.4,1.2,.4),(.25,1.,-.4)]:
        last=-1.
        for w in [.06,.02,.005,.001]:
            y,x=tune(D,B,w,v)
            print('%4.2f %4.2f % .2f %.4f  %.7f  %.8f  %.8f  %.8f'%(D,B,v,w,x[0],*y[2:5]))
            assert last<y[2]<y[3]
            last=y[2]
        if v==0:
            assert abs(y[4]-y[3]-D*D*(2/B-1))<1e-9
            assert (y[2]>y[4])==(B>2)
        assert y[3]-y[2]<.003
    print('Endpoint threshold for v=0 checked. Only the relative entropy comparator is tested.')
if __name__=='__main__':main()
