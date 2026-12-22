"""Rational certificate, then numerical diagnostics of the local sign receiver."""
from fractions import Fraction as Q
from math import pi, sqrt, sin, cos, exp, sinh, factorial
import numpy as np
from scipy.integrate import solve_ivp, quad

G=16000
d=Q(3,50)
lo=Q(3141592653589793,10**15)
hi=lo+Q(1,10**15)
def angle(x):
    a=sum((-1)**n*x**(2*n+1)/(2*n+1) for n in range(16))
    return a,a+x**33/33
def certify():
    # Machin's identity with alternating remainders
    p,P=angle(Q(1,5))
    q,B=angle(Q(1,239))
    assert lo<16*p-4*B<16*P-4*q<hi
    j=[lo/2,Q(1)]
    k=[hi/2,Q(1)]
    for n in range(2,7):
        j.append(j[n-2]*(n-1)/n)
        k.append(k[n-2]*(n-1)/n)
    bl=j[3]/k[2]
    bh=k[3]/j[2]
    a=[(j[2]-k[3])/2,j[4]-bh*k[3]]
    m=[(k[4]-j[5])/2,bh**2*k[4]-2*bl*j[5]+k[6]]
    h=[(25*k[5]-15*j[4]-24*j[3]+16*k[2])/2,
       4*(4*bh**2*(k[2]-j[4])-12*bl*(j[3]-k[5])+9*(k[4]-j[6]))]
    F=[Q(36,10),Q(54,10)]
    L=[Q(16),Q(33)]
    # Uniform odd-order remainder and quantum noise factor
    x=2*d
    assert 4*(1+hi)*d<1
    R=x**3/6/(1-x**2/20)
    x=4*d
    fac=1+x+x*x/2/(1-x/3)
    assert Q(25066,10000)**2<2*lo and Q(14143,10000)**2>2
    for n,(a0,m0,h0,f,l,mu,r,s,e) in enumerate(zip(a,m,h,F,L,[582,263],[41,62],
                                                  [Q(82,10),Q(143,10)],[Q(21,100),Q(75,100)],strict=True),1):
        assert 0<a0 and 0<m0 and 0<h0
        assert hi*m0/2<a0*a0*f*f and hi*h0/2<a0*a0*l*l
        assert Q(25066,10000)*G*d/(4*n)*(1-Q(n*n,32))>mu
        assert 6*(R*G*f)**2<r**2
        assert 1+(1+fac)/2*max(n*f*f,f*l)<s*s
        assert r+Q(14143,10000)*Q(13,2)*s<e*mu
        eta=Q(3,10000)
        assert eta**2*(n*n+1)*6*G*G*(hi*d/4+R)**2<Q(13,10)**2
        assert eta**2*(1+fac)/2*max(n*n,2)<Q(1,1000)**2
        assert r+Q(13,10)+Q(14143,10000)*Q(13,2)*(s+Q(1,1000))<e*mu
        assert r+Q(14143,10000)*(Q(13,2)*s+1)<e*mu
        print('n=%d. Norm < %.3f, derivative norm < %.3f, signal > %d, remainder < %d, sd < %.1f, fraction < %.2f'%(
            n,float(f),float(l),mu,r,float(s),float(e)))
    assert 1-2*Q(21,100)**2>Q(75,100)
    z=Q(13,2)
    lower=sum((z*z/2)**i/factorial(i) for i in range(65))
    assert 8/(Q(25066,10000)*z*lower)<Q(33,10**11)
    assert F[0]**2+4*F[1]**2+L[0]**2+L[1]**2<4*369
    assert Q(315,256)*2*(1-Q(4,3)+Q(6,5)-Q(4,7)+Q(1,9))==1
    assert Q(315,256)*32*(Q(1,3)-Q(2,5)+Q(1,7))==3
    print('Periodic bounded read noise: all-visit margins verified, cost per reading < 4428.')
    print('Spatial profile and derivative tolerances 0.0003 verified for gradient and velocity readout.')
    print('Uniform error < 3.3e-10, launch energy %d, final instrument adds < 369.'%(3*G*G))

def diagnostics():
    # Integrate original Hamilton equations independently of the interaction picture.
    N=40
    ns=np.arange(1,N+1)
    n2=ns**2
    def fun(t,y):
        X,q,p,P=y.reshape(4,N)
        k=float(d)*sin(t)**4
        return np.stack((p-k*P,P-k*(p-k*P),-n2*(X+k*(q+k*X)),-n2*(q+k*X))).ravel()
    y0=np.zeros((4,N))
    y0[2]=1.
    ans=solve_ivp(fun,(0,pi),y0.ravel(),method='DOP853',rtol=1.e-12,atol=1.e-13)
    assert ans.success
    X,q,p,P=ans.y[:,-1].reshape(4,N)
    gain=(ns*q+1j*P)*(-1.)**ns
    target=np.zeros(N)
    target[:2]=float(d)*pi/4,-float(d)*pi/8
    err=np.abs(gain-target)
    assert max(err)<sinh(2*float(d))-2*float(d)
    print('Original equations, modes 1-%d. Leading gains %.8f, %.8f, max remainder %.8f.'%(
        N,gain[0].real,gain[1].real,max(err)))
    beta=8/(3*pi)
    def dual(j,x):
        u=-cos(2*x)
        scale=(pi/4-2/3)/2 if j==1 else 3*pi/16-2*beta/3
        return sqrt(pi/2)*u*u*(cos(x) if j==1 else beta-u)/scale
    def proj(j,n):
        return quad(lambda x:dual(j,x)*sqrt(2/pi)*cos(n*x),pi/4,3*pi/4,epsabs=1e-12)[0]
    g=np.array([quad(lambda x:4*G*(1+cos(4*pi*x))*sqrt(2/pi)*cos(n*x),0,.25)[0] for n in ns])
    f=np.array([[proj(j,n) for n in ns] for j in (1,2)])
    assert np.max(abs(f[:,:2]-np.eye(2)))<1e-12
    assert max(abs(quad(lambda x:dual(j,x),pi/4,3*pi/4)[0]) for j in (1,2))<1e-12
    phases=np.linspace(0,2*pi,1025)
    waves=(gain*g)[:,None]*np.exp(-1j*ns[:,None]*phases)
    signals=(np.array([[1],[2]])*f)@(waves.real/ns[:,None])+1j*f@waves.imag
    ideal=target[:2,None]*g[:2,None]*np.exp(-1j*ns[:2,None]*phases)
    score=-(signals[0]**2*signals[1].conj()).real
    assert min(score)>0
    print('1025 sampled phases, deterministic score positive for the positive launch.')
    print('Largest sampled fractional mean errors, truncated spectrum: %.8f, %.8f.'%tuple(
        np.max(abs(signals/ideal-1),axis=1)))
    print('Aperture pi/4 to 3*pi/4. Critical half-duration %.8f.'%(pi/4))
    # Vacuum bound for an illustrative pure zero displacement and f outside the causal hull.
    # At r=0, f=8(1+cos(8*x)) on [0,pi/8]. Norm squared = 12*pi.
    for h in [100,1000,10000]:
        edge=sqrt(12*pi/2)/(2*h)
        print('Pure position difference 1, h=%5d, local vacuum success <= %.8f.'%(h,.5+edge))
if __name__=='__main__':
    certify()
    diagnostics()
