"""Incoming null signals, stationary normal receivers and local raw ruler data.
Test probes. Simultaneous launch is specified by the common clock value."""
import numpy as np
from scipy.interpolate import CubicSpline
from scipy.optimize import brentq
from math import sqrt,exp,log
from flow import integrate

def measure(p,q,hom,D=.25,eps=.001):
    # Launch x and y label scales at the remote stations are raw inverse spatial
    # gradient norms. Launch z labels give a distance via central inverse stretch.
    U,H,_,y,*_=integrate(p,q,homothety=hom,stop=.75)
    left,right=-D*U,D*U
    measured_D=(right-left)/(2*U)
    def rate(a):
        xm=sqrt(U)*exp(a*left)
        xp=sqrt(U)*exp(a*right)
        return log(xp/xm)/(2*measured_D)
    mu,nu=rate(p),rate(q)
    # Photons sent from both stations travel along the same axis oppositely.
    # Solve the light integral using the evolved A on a logarithmic time grid.
    N=np.linspace(0,.75,y.shape[1])
    assert 0<2*H*D<1
    lower=(sqrt(1+2*H*D)-1)/H
    upper=((1-2*H*D)**(-.5)-1)/H
    chi=CubicSpline(N,np.exp(-y[0])/H).antiderivative()
    arrival=brentq(lambda a:chi(a)-chi(0)-D,0,.75)
    delay=np.expm1(arrival)/H
    assert lower<delay<upper
    # The fit uses only raw ruler gradients at the central site.
    R=y[:3]+N
    vol=-R.sum(axis=0)
    pair=R[1]-R[2]
    def fit(n):
        assert N[n-1]<arrival
        s=vol[n-1]
        return 2*np.polynomial.polynomial.polyfit(vol[:n]/s,pair[:n],6)[2]/s**2
    a,b=fit(31),fit(16)
    # Price of the rate from launch density and the remote messages.
    density=(1+U**2+2/U+1/(mu+nu)**2)/2
    Hsq=density/3+(mu+nu)**2/4+(mu-nu)**2/12
    pred=(mu**2-nu**2)/(9*Hsq)
    assert abs(pred-a)<1.e-6 and abs(pred-b)<1.e-7
    assert abs(Hsq-H**2)<1.e-12
    # Independent station errors in the two measured scale ratios.
    err=log((1+eps)/(1-eps))/(2*D)
    for r,k in [(mu,p),(nu,q)]:
        for i in (-1,1):
            for j in (-1,1):
                inferred=r+log((1+eps*i)/(1+eps*j))/(2*D)
                assert abs(inferred-k*U)<err+1.e-12
    print('%4.2f %5.2f  %7.4f  %8.5f %8.5f %8.5f    %10.7f  %10.7f  %.2g'%(
           p,q,U,lower,delay,upper,pred,b,abs(pred-b)))
    return b

if __name__=='__main__':
    print('Launch at T=0, D=.25 in proper units. Clock, source, label density equal one.')
    print(' p      q     U        earliest  arrival   latest       remote      local      error')
    for hom in [True,False]:
        res=[measure(p,q,hom) for p,q in [(.5,.5),(.75,.25),(.25,.75),(1.,0.),(1.5,-.5)]]
        assert abs(res[0])<1.e-8 and abs(res[1]+res[2])<1.e-8
    print('Worst rate error for station relative scale errors 0.001, exact distance',
          '%.8f'%(2*log(1.001/.999)))

    # Exact launch-level control. Same total density and spatial returns.
    from fractions import Fraction as F
    mu,nu,e2=F(3,4),F(1,4),F(1,2)
    H2=(F(5,2)+e2/2+mu**2+nu**2+mu*nu)/3
    scalar=(mu**2-nu**2)/(9*H2)
    electric=(mu**2-nu**2-e2)/(9*H2)
    assert H2==F(19,16) and scalar==F(8,171) and electric==0
    print('Alternative launch sources at H^2 =',H2,'scalar signal',scalar,'electric signal',electric)
