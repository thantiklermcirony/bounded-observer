"""Late rain label memory. Smooth and abrupt profiles, independent quadrature."""
import os
for key in ('OPENBLAS_NUM_THREADS','MKL_NUM_THREADS','OMP_NUM_THREADS'):os.environ[key]='1'
import numpy as np
from scipy.integrate import solve_ivp,quad
from scipy.optimize import brentq

def factor(mu):
    if mu==1:return 1.
    return 1.5*quad(lambda x:np.sqrt(mu*x/(1+(mu-1)*x)),0,1,
                    epsabs=1.e-13,epsrel=1.e-13)[0]

def finite(B,s,step):
    t=3*s*step/(4*B)
    assert 0<t<1
    inward=2*B*(-np.expm1(2/3*np.log1p(-t)))
    outward=2*B*np.expm1(2/3*np.log1p(t))
    return (inward*outward)**1.5/(4*step**2*np.log(inward/outward))

nodes,weights=np.polynomial.legendre.leggauss(96)

def arrival(z,A,B,duration,kind):
    # Return the time after the first crossing. The start-time derivative
    # itself is added in slope(). z can be complex for a complex-step test.
    c=np.sqrt(2*A)
    p0=1/(1+c*z)
    def rhs(u,state):
        y,p,adv,H=state
        if kind==1:
            h=u*u*(3-2*u)
            dh=6*u*(1-u)
        else:
            h=u**3*(10-15*u+6*u*u)
            dh=30*u**2*(1-u)**2
        m=A+(B-A)*h
        f=1-2*m*z*z/y
        return [duration*z*z*(f-p**-2)/2,-duration*m*p*z**4/y**2,
                duration/p,(A-B)*dh*p/y]
    if duration:
        v=solve_ivp(rhs,(0,1),np.array([1,p0,0,0],dtype=complex),
                    rtol=1.e-12,atol=1.e-14,method='DOP853',max_step=.05)
        assert v.success
        y,p,adv,H=v.y[:,-1]
    else:y,p,adv,H=1,p0,0,(A-B)*p0
    # H=(E-1)/z², obtained by energy transport. Check via normalization.
    assert abs(1+H*z*z-((1-2*B*z*z/y)*p+1/p)/2)<1.e-11
    l=z*np.sqrt(2*B)
    u=np.sqrt(y)
    x=l+(u-l)*(nodes+1)/2
    F=(u-l)*np.dot(weights,x*x/np.sqrt(2*B+(2*H+z*z*H*H)*x*x))
    return adv+F/z**3

def slope(z,A,B,duration,kind):
    c=np.sqrt(2*A)
    eps=1.e-16
    return -c*z-c*z**4*(1+c*z)/2*arrival(z+1j*eps,A,B,duration,kind).imag/eps

def main():
    print('Profiles: abrupt, cubic over 40, quintic over 120 units of advanced time.')
    for A,B in [(6.,4.),(3.,4.),(4.,4.),(12.,4.)]:
        s=factor(A/B)
        mu=brentq(lambda m:factor(m)-s,.05,50.)
        assert abs(mu*B-A)<1.e-9
        print('Old %.2f new %.2f. Slope %.10f. Inferred old %.9f.'%(A,B,s,mu*B))
        print('Local spatial %.8f, step one %.8f, temporal %.8f.'%(B*s*s,finite(B,s,1.),B*s**3))
        assert abs(finite(B,s,.0001)-B*s*s)<1.e-7
        print('     R     abrupt       cubic      quintic      largest |error|/z²')
        for R in [100.,400.,1600.,6400.,25600.,102400.]:
            if R==100 and A==12:
                print('   100   excluded: long transition outlasts the usable trajectory')
                continue
            z=R**-.5
            row=np.array([slope(z,A,B,d,k) for d,k in [(0,0),(40,1),(120,2)]])
            error=max(abs(row-s-2*np.sqrt(2*A)*(s-1)*z))
            print('%6d'%R+''.join(' %11.8f'%x for x in row)+' %16.6g'%(error*R))
            if R>=1600:assert error*R<100
            if A==B:assert max(abs(row-1))<1.e-10
        assert max(abs(row-s))<.01
        # Extrapolate ONLY the two late cubic readings, eliminating the linear term.
        last=2*row[1]-slope(25600**-.5,A,B,40,1)
        old=B*brentq(lambda m:factor(m)-last,.05,50.)
        print('Two late cubic readings give old mass %.6f'%old)
        assert abs(old/A-1)<.002
    print('The end masses use extrapolated slopes and calibrated labels, not one late event.')
if __name__=='__main__':main()
