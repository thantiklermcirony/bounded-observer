"""R121 winding freeze. Synthetic records only, Python and NumPy."""
from fractions import Fraction as Q
from math import comb, factorial, sqrt, pi, asinh, exp, log, hypot
from cmath import exp as cexp
import numpy as np

def certify():
    # Dimensionless q in [1.9,2.1], b/lambda=2, extra energy <= lambda^2.
    q0,q1=Q("1.9"),Q("2.1")
    z0,z1=1/(1+q1*q1),1/(1+q0*q0)
    assert z1<Q('.466')**2
    assert sum(Q(14,3)**i/factorial(i) for i in range(15))>100
    a=1-Q(1,100)-(q1**2+5)/(6*20**2)
    assert a>Q('.986')
    # Q0=20/lambda from the launch envelope and response.
    assert Q(110,7)+1+1<20
    for k,left,right in [('.8','.128','.144'),('.4','.181','.204')]:
        l,r=Q(left),Q(right)
        C2=3/(2*Q(k))
        assert l*l<C2*(a*q0/20)**2 and r*r>C2*(q1/20)**2
        err=((Q(20,100000)+Q('.466')*(r-l)/2)/((r+l)/2-Q('.16')))**2
        if k=='.8':
            assert err+Q(1,100000)<Q('.027')
        else:
            assert z0-err-Q(1,100000)>Q('.155')
        print('kappa %.1f  drift inside [%.3f, %.3f]  tail upper %.9f  retained lower %.9f'%
              (Q(k),l,r,err,z0-err))
    # Full quadratic scattering bound. 2*(exp(5*h/(4*C*D))-1) < 1e-5.
    j=5*Q(2,3)/(4*Q('.9')*2000000)
    assert 2*j/(1-j)<Q('.00001')
    def cdf(x):
        return sum(comb(200,i)*x**i*(1-x)**(200-i) for i in range(15))
    a,b=1-cdf(Q('.027')),cdf(Q('.155'))
    assert a<Q('.0004') and b<Q('.0004')
    print('Threshold 15 of 200, exact binomial tails %.10f and %.10f.'%(a,b))

def phase(x,L,a):
    # Phase primitive for E=x^2 and D*n=L. Stable at large L.
    return a*(x*np.arcsinh(x/L)-x*x/(np.hypot(x,L)+L))

def direct():
    grid,weights=np.polynomial.legendre.leggauss(48)
    for L in [.2,1.,10.,1e5]:
        for e in [2,4,9,25]:
            w=sqrt(e)
            z=(grid+1)/2
            # z=exp(-hu). The primitive already includes the factor 1/h.
            direct=.5*weights@(e/(np.hypot(w*z,L)+L))
            assert abs(direct-phase(w,L,1))<2e-11
    print('16 loaded phase integrals match the closed primitive.')
    for k in (.8,.4):
        for h in [7,10,15,100]:
            N=131072
            q=2+(np.arange(N)-N//2)*4/N
            y=(np.arange(N)-N//2)*2*pi/4
            s=abs(q-2)<.1
            f=np.cos(pi*(q[s]-2)/.2)
            g=(-1j/(q[s]-1j))*f/np.linalg.norm(f)
            mask=(.5+.5*np.tanh(y-.16*100000))**2
            w=np.sqrt(q[s]**2+4)
            phi=phase(w,20,1)-phase(w,20*exp(2*h/3),1)
            u=np.zeros(N,complex)
            u[s]=g*np.exp(-1j*100000*sqrt(1.5/k)*phi)
            field=np.fft.fftshift(np.fft.ifft(np.fft.ifftshift(u),norm='ortho'))
            prob=mask@abs(field)**2
            if k==.8:assert prob<.027
            else:assert prob>.155
            if h in [7,100]:print('Loaded packet kappa %.1f, u %3d, actual flag %.9f'%(k,h,prob))

def scan(n,N=65536,k=.8):
    # lambda=b/2=D=30. Hidden energies fixed within packets but correlated
    # with their visible momenta. q=p/lambda, y=lambda R. Unknown chirps.
    q=(np.arange(N)-N//2)*32/N
    dy=2*pi/32
    y=(np.arange(N)-N//2)*dy
    profile=np.zeros(N)
    widths=[(.35,.25,0.,-.9,.55),(1.9,.5,1.3,2.,.45)]
    for center,d,e,chirp,mass in widths:
        idx=np.abs(q-center)<d
        z=q[idx]
        f=(np.cos(pi*(z-center)/(2*d))**4)*np.exp(1j*chirp*z*z)
        f=f*np.sqrt(mass)/np.linalg.norm(f)
        g=(-1j/(z-1j))*f
        F=np.zeros(N,complex)
        F[idx]=g*np.exp(-30j*phase(np.sqrt(z*z+4+e),n,sqrt(1.5/k)))
        profile+=abs(np.fft.fftshift(np.fft.ifft(np.fft.ifftshift(F),norm='ortho')))**2
    # Raw P(R): step plus an exponentially localized correction. Evaluate
    # over [-500,500] and check against a direct angular integral.
    h=lambda t:(.5+.5*np.tanh(t))**2
    local=np.arange(-200,201)*dy
    surv=np.cumsum(profile[::-1])[::-1]
    table=surv+np.convolve(profile,h(-local)-(local<=0),mode='same')
    for j in range(-1100,1101,100):
        i=j+N//2
        assert abs(table[i]-profile@h(y-y[i]))<1e-12
    mask=abs(y)<500
    return y[mask]/30,table[mask]

def from_records(data):
    R,P=data
    assert max(np.diff(P))<1e-11
    return P[0]-P[-1],(-np.diff(P))@((R[1:]+R[:-1])*.5)**2

def inversion():
    print('Terminal scans with correlated spectators. Input kappa 0.8.')
    print('n, 2n, 3n     z             second coefficient     fitted kappa')
    P={n:from_records(scan(n)) for n in sorted({i*n for n in (8,16,32,64,128,256) for i in (1,2,3)})}
    for n in (8,16,32,64,128,256):
        z=P[n][0]
        B=n*n*(3*P[n][1]-12*P[2*n][1]+9*P[3*n][1])
        fit=1.5*(1-z)/B
        print('%3d       %.9f         %.9f       %.9f'%(n,z,B,fit))
    assert abs(fit-.8)<.0014
    n=256
    _,a=from_records(scan(n,32768))
    _,b=from_records(scan(2*n,32768))
    _,c=from_records(scan(3*n,32768))
    assert abs(fit-1.5*(1-z)/(n*n*(3*a-12*b+9*c)))<1e-8
    print('Final fitted value changed by less than 1e-8 on a half-size Fourier grid.')


def weights(m):
    # Coefficient of t^2 in Lagrange interpolation on x=1/j.
    X=[Q(1,j) for j in range(1,m+1)]
    c=[]
    for x in X:
        poly=[Q(1)]
        for y in X:
            if y==x:continue
            poly=[(a-b*y)/(x-y) for a,b in zip([0]+poly,poly+[0])]
        c.append(poly[2])
    for k in range(m):
        assert sum(a*x**k for a,x in zip(c,X))==int(k==2)
    return np.array(list(map(float,c)))

def high():
    for n in [16,32,64]:
        vals=[from_records(scan(n*j)) for j in range(1,7)]
        z=vals[0][0]
        v=np.array([t for _,t in vals])
        a=weights(len(v))
        fit=1.5*(1-z)/(n**2*(a@v))
        print('Six-load base %d  estimate %.5f  absolute coefficient sum %.2f'%(n,fit,n*n*sum(abs(a))))
        assert abs(fit-.8)<4e-5

def rotation(L,E,k=1,c=1.):
    # Compare Liouville-frame transfer coefficients at a finite outer cutoff.
    # The full analytic argument instead uses the integrable tail.
    a=1.5*c
    k0=1+E/L**2
    shear=.5/(a*L*k0**1.5)
    u,v=1+.5j*shear,-.5j*shear
    def deriv(w,u,v):
        z=E/(L*w)**2
        theta=a*(hypot(L*w,sqrt(E))-hypot(L,sqrt(E))
                 +sqrt(E)*(asinh(sqrt(E)/L)-asinh(sqrt(E)/(L*w))))
        p=cexp(-2j*theta)
        du=-.5j*(u+v*p.conjugate())*(.25-z)/(a*L*w*w*(1+z)**2.5)
        return du,-du*p
    steps=k*L*80
    h=7/steps
    for j in range(steps):
        w=1+j*h
        A,B=deriv(w,u,v)
        D,F=deriv(w+h/2,u+h*A/2,v+h*B/2)
        G,H=deriv(w+h/2,u+h*D/2,v+h*F/2)
        I,J=deriv(w+h,u+h*G,v+h*H)
        u+=h*(A+2*D+2*G+I)/6
        v+=h*(B+2*F+2*H+J)/6
    assert abs(abs(u)**2-abs(v)**2-1)<1e-9
    return 1/u.conjugate()
def transfer():
    print('Quadratic transfer after phase removal. Finite outer cutoff w=8.')
    for L in [10,20,40,80]:
        t=rotation(L,8)
        t0=rotation(L,0)
        assert abs(t-rotation(L,8,2))<1e-8
        assert abs(t-1)<exp(.5/L)-1
        print('nD=%d  absolute change %.9f  scaled intermode change %.6f'%(L,abs(t-1),L**3*abs(t-t0)))
def shape():
    # Identifiability check for the coefficient chart. No analytic continuation
    # or inverse Fourier recovery from noisy data is attempted.
    rng=np.random.default_rng(12151)
    for _ in range(120):
        A,D,b=rng.uniform(.7,2.3,3)
        p=rng.uniform(1.6,4.,100)
        q=rng.uniform(.1,1.2,100)
        s=p-q
        wp,wq=np.hypot(p,b),np.hypot(q,b)
        xi=A*(wp-wq)
        r=xi/s
        coeff=xi*D**2/(4*wp*wq)
        y=xi/(4*coeff)
        X=np.array([y*r*r,s*s,s*s*r*r,s*s*r**4,np.ones_like(r)]).T
        row=np.linalg.lstsq(X,y,rcond=None)[0]
        rec=np.array([1/sqrt(row[0]),1/sqrt(4*row[1]),sqrt(row[4]/(4*row[1]))])
        assert max(abs(rec-[A,D,b]))<1e-9
    print('120 two-frequency coefficient charts identify the three scales.')

if __name__=='__main__':
    certify()
    direct()
    inversion()
    high()
    transfer()
    shape()
