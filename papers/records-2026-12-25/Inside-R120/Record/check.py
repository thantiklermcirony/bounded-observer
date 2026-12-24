"""Finite packets, exact rational test-size checks, and the transferred record.
No external data. Python 3.12 + NumPy. Run with assertions enabled.
"""
from fractions import Fraction as Q
from math import comb, isqrt, pi, sqrt
import numpy as np

def sqrtbounds(z):
    unit=10**18
    n=isqrt(z.numerator*unit**2//z.denominator)
    return Q(n,unit),Q(n+1,unit)

def finite():
    def velo(t):
        return sqrtbounds(t*t/(4+t*t))
    print("Conservative bounds from rational enclosures, |x| = 400")
    for p,d in [(Q(1,2),Q(1,10)),(Q(2),Q(2,5))]:
        low,high=p-d,p+d
        z,Z=1/(1+high**2),1/(1+low**2)
        vl,vh=velo(low),velo(high)
        m=(vl[0]+vh[0])/2
        rad=(vh[1]-vl[0])/2
        budget=(Q(22,7)/(2*d)+1)/sqrtbounds(z)[0]+1
        e=((budget+400*rad)/(400*m))**2
        assert e<1
        early,late=Z*e,z*(1-e)
        qerr=(budget/512)**2
        err=((budget+100*vh[1])**2/(4*512*100)+Q(1,200)+qerr)/(1-qerr)
        if p<1:
            assert early<Q('.14') and late>Q('.61') and err<Q('.019')
            assert vh[1]+err<Q('.31')
        else:
            assert early<Q('.007') and Z<Q('.281') and err<Q('.046')
            assert vl[0]-err>Q('.57')
        print("p = %.1f  early <= %.7f  late >= %.7f  any <= %.7f  speed error <= %.7f" %
              (p,early,late,Z,err))
    def binom(t,indices):
        return sum(comb(100,i)*t**i*(1-t)**(100-i) for i in indices)
    a=binom(Q('.61'),range(45))
    b=binom(Q('.281'),range(45,101))
    assert a<Q('.00043') and b<Q('.00024')
    print("Binomial error ceilings %.10f and %.10f (45 of 100)" % (a,b))

    assert Q(1,2)+Q('.22')/Q(22,7)>=Q('.57')
    assert Q(1,2)-Q('.438')/Q(22,7)<Q('.361')
    lo,hi=Q('.57'),Q('.361')
    er0=sum(comb(200,j)*lo**j*(1-lo)**(200-j) for j in range(93))
    er1=sum(comb(200,j)*hi**j*(1-hi)**(200-j) for j in range(93,201))
    assert er0<Q('.00114') and er1<Q('.00161')
    print("Angle-bin error ceilings %.10f and %.10f (93 of 200)" % (er0,er1))

def pulse(p0,d,xvals,n=65536,chirp=0.,delay=0.,R=0.):
    # Uniform step dp, Fourier-dual grid dr truncated at pi/dp.
    # H^1 compact envelope. Direct reflectionless scattering modes in x.
    dp=1/2048
    dr=2*pi/(n*dp)
    p=(np.arange(n)-n//2)*dp
    r=(np.arange(n)-n//2)*dr
    f=np.where(np.abs(p-p0)<d,np.cos(pi*(p-p0)/(2*d))/sqrt(d),0.)
    f=f/np.linalg.norm(f)/sqrt(dp)
    omega=np.hypot(p,2.)
    f=f*np.exp(1j*(chirp*(p-p0)**2+delay*omega))
    g=-1j*f/(p-1j)
    vt=p/omega
    z=np.vdot(g,g).real*dp
    speed=np.vdot(g,vt*g).real*dp/z
    speed2=np.vdot(g,vt**2*g).real*dp/z
    def fourier(h):
        return np.fft.fftshift(np.fft.ifft(np.fft.ifftshift(h)))*n*dp/sqrt(2*pi)
    q=0.5*(1+np.tanh(r-R))
    w=4*q*q*(1-q)
    assert abs(dr*w.sum()-1)<2e-12
    assert abs(dr*(r-R)@w-.5)<5e-11
    result={}
    obs={}
    for x in xvals:
        e=np.exp(-1j*omega*x)
        free=fourier(f*e)
        chi=fourier(g*e)
        # Compute the scattered branch independently before taking the difference.
        scat=fourier(p*f*e/(p-1j))+1j*np.tanh(r-R)*fourier(f*e/(p-1j))
        flag=.5*(free-scat)
        blank=.5*(free+scat)
        assert np.linalg.norm(q*chi-flag)*sqrt(dr)<3e-13
        assert abs(dr*np.vdot(chi,chi).real-z)<1e-12
        assert abs(dr*(np.vdot(flag,flag)+np.vdot(blank,blank)).real-1)<2e-8
        m=dr*np.abs(chi)**2
        obs[x]=float(dr*np.vdot(flag,flag).real)
        # X-dependent moment of the switch-center distribution.
        first=(m@r)/z-.5
        second=m@(r*r-r)/z+pi**2/12
        result[x]=first,second
    if {-100,0,100}.issubset(result):
        speed_num=(result[100][0]-result[-100][0])/200
        second_num=(result[100][1]+result[-100][1]-2*result[0][1])/20000
        assert abs(speed_num-speed)<2e-7 and abs(second_num-speed2)<2e-7
    return np.array([z,speed,speed2]+[obs[x] for x in xvals])

def packets():
    print("Plane-wave synthesis. Columns are flag plateau, mean speed, speed squared, early, center, late")
    for p0,d in ((.5,.1),(2.,.4)):
        xx=[-400,0,400,-100,100]
        a=pulse(p0,d,xx)
        b=pulse(p0,d,xx,n=131072)
        assert np.max(np.abs(a-b))<5e-8
        assert 0<a[3]<a[4]<a[5]<=a[0]+1e-12
        if p0<1: assert a[3]<.14 and a[5]>.61
        else: assert a[3]<.007 and a[5]<.281
        print("p = %.1f "%p0+" ".join("%.8f"%u for u in a[:6]))
        c=pulse(p0,d,xx,chirp=32.)
        assert np.max(np.abs(c[:3]-a[:3]))<1e-10
        assert abs(c[4]-a[4])>1e-5
        dly=pulse(p0,d,[400],delay=800.)
        assert abs(dly[-1]-a[3])<1e-11
    print("Two grids, full packet norms, phase shifts, center moments and finite-window failure passed.")

def inversion():
    qs=np.linspace(.25,2.75,4097)
    dp=(qs[-1]-qs[0])/(len(qs)-1)
    omega=lambda p:np.hypot(p,2.)
    v=lambda p:p/omega(p)
    t=lambda p:-1j/(p-1j)
    envelope=lambda p:np.where((p>.25)&(p<2.75),np.sin((p-.25)*pi/2.5)**4,0.)
    norm=np.sqrt(dp*np.sum(envelope(qs)**2))
    def profiles(p):
        return np.array([envelope(p)*np.exp(1j*p**2)/norm,
                         envelope(p)*np.exp(-2j*p)/norm])
    prob=np.array([.64,.36])
    def kernel(p,q):
        return prob@(profiles(p)*np.conj(profiles(q)))
    gweight=t(qs)*np.conj(t(qs))*kernel(qs,qs)
    plateau=dp*gweight.sum().real
    b2=(1-plateau)/(dp*(gweight*v(qs)**2/(1-v(qs)**2)).sum().real)
    assert abs(b2-4)<2e-13
    support=2.5
    b=support/((2.75/2)-(.25/2))
    assert abs(b-2)<1e-14
    x=np.arange(-1000,1001,2)
    for s in (.35,.7,1.05):
        y=s/2
        factor=(1+1j*y)*pi*y/np.sinh(pi*y)
        # Evaluate the transfer multiplier by direct integration too.
        u=np.linspace(-24,24,8193)
        h=.5*(1+np.tanh(u))
        direct=(u[1]-u[0])*np.sum(4*h*h*(1-h)*np.exp(1j*s*u))
        assert abs(direct-factor)<2e-13
        xi=omega(qs+s)-omega(qs)
        spec=kernel(qs+s,qs)*t(qs+s)*np.conj(t(qs))
        samples=[]
        for ix in range(0,len(x),64):
            samples.extend(factor*dp*(np.exp(-1j*x[ix:ix+64,None]*xi)@spec))
        samples=np.array(samples)
        # Reverse the map (s,xi) to (p,q), including its Jacobian.
        targets=np.linspace(.67,2.25-s,9)
        y0=omega(targets+s)-omega(targets)
        q=.5*(y0*np.sqrt(1+4*b2/(s*s-y0**2))-s)
        assert np.max(abs(q-targets))<3e-14
        recon=(np.exp(1j*y0[:,None]*x)@samples)*(x[1]-x[0])/(2*pi)
        recon*=(v(q+s)-v(q))/(factor*t(q+s)*np.conj(t(q)))
        assert np.max(abs(recon-kernel(q+s,q)))<5e-6
    print("Mixed state. Three transfer multipliers and 27 off-diagonal reconstructions passed.")
    # In a formal linear-dispersion comparison, opposite quadratic chirps coincide.
    p=qs
    env=envelope(qs)
    chirp=3*(qs-1.5)**2
    g1,g2=env*np.exp(1j*chirp),env*np.exp(-1j*chirp)
    assert np.linalg.norm(g1-g2)>1
    for u in range(-20,21):
        e=np.exp(1j*p*u)
        assert abs(abs(dp*(g1@e))-abs(dp*(g2@e)))<1e-12
    print("Linear comparator. Distinct incident phases yielded identical translated intensities.")

if __name__=='__main__':
    finite()
    packets()
    inversion()
