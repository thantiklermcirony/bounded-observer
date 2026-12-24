"""Tests for fixed exchanges at changing occupations. All quantities are synthetic."""
from math import pi,sqrt,sin,cos
import numpy as np

def phase_trial(n,tau,amp):
    # Three total-energy sector blocks. The outer sectors have only one input direction.
    y=0
    for s in (1,-1):
        out=0
        for k in (n-1,n,n+1):
            v=np.array([.5*(k in (n-1,n)),.5*s*(k-1 in (n-1,n))])
            angle=tau*amp(k) if k else 0
            R=np.array([[cos(angle),sin(angle)],[-sin(angle),cos(angle)]])
            out+=(R@v)[0 if s>0 else 1]**2
        y+=out/2
    assert abs(y-(.5+.25*sin(2*tau*amp(n))))<1e-12
    return y
def chain():
    print('Fifty energy placements at fixed pulse area pi/4.')
    for n in range(1,51):
        a=phase_trial(n,pi/4,sqrt)
        b=phase_trial(n,pi/4,lambda k:1.)
        if n in (1,4,9,16):print(' upper level %2d    raw %.8f    normalized %.8f'%(n,a,b))
    # A real polynomial in oscillator number implements selected normalized shifts.
    levels=np.arange(1,12,dtype=float)
    poly=np.polynomial.Polynomial.fit(levels,1/np.sqrt(levels),len(levels)-1)
    assert max(abs(poly(levels)*np.sqrt(levels)-1))<1e-10
    print('Polynomial interpolation matched eleven positive ladder edges.')

def recurrence():
    # Analytically solvable blocks with both diagonal polynomial shifts and
    # exchange dependence. Phases are integer polynomials at leading orders.
    # h1(n)=(n+1/2) Z + sqrt(n) X; h2(n)=(n+1) sqrt(n) Y.
    X=np.array([[0.,1.],[1.,0.]])
    Y=np.array([[0.,-1j],[1j,0.]])
    Z=np.diag([1.,-1.])
    def pulse(angle,axis):
        return np.eye(2)*np.cos(angle)-1j*axis*np.sin(angle)
    print('Two noncommuting pulses. Max parity commutator on sectors ell^2+k for 0<=k<=6.')
    last=10.
    for l in [48,96,192,384,768,1536,3072]:
        maxima=[]
        for k in range(7):
            n=l*l+k
            l1=sqrt((n+.5)**2+n)
            # area pi/3. Remove only the scalar l^2 multiple of 2 pi.
            a1=pi/3*(l1-l*l)
            A1=((n+.5)*Z+sqrt(n)*X)/l1
            # area pi/4. ell multiple of 48 eliminates cubic and linear phases.
            # Compute the remaining phase without catastrophic cancellation.
            # sqrt(ell^2+k)=ell+t; ell*t=k/2-t^2/2.
            t=k/(sqrt(n)+l)
            rem=(k+1)*t-l*t*t/2
            a2=pi/4*rem
            U=pulse(a2,Y)@pulse(a1,A1)
            V=pulse(-a2,Y)@pulse(a1,Z@A1@Z)
            assert np.linalg.norm(Z@U@Z-V)<1.e-13
            assert np.linalg.norm(U.conj().T@U-np.eye(2))<1.e-12
            maxima.append(np.linalg.norm(U@Z-Z@U,ord=2))
        peak=max(maxima)
        print('%5d   %.8f'%(l,peak))
        assert peak<last and peak*l<45.
        last=peak
    print('49 signed-branch recurrences verified. The general theorem is analytic.')
if __name__=='__main__':
    chain()
    recurrence()
