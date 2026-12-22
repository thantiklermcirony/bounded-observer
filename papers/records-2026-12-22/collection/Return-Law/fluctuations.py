"""Arithmetic, spectral sums and a finite-mode clock diagnostic for Fluctuations.md."""
import os
os.environ['OPENBLAS_NUM_THREADS']='1'
from fractions import Fraction as Q
from math import exp, log, sin, cos, sqrt, pi, factorial, erfc

def exp_low(x,n=45):
    return sum(x**i/factorial(i) for i in range(n+1))

def elementary():
    pl=Q(314,100)
    ph=Q(22,7)
    w=Q(1,5)
    r=Q(140,219)
    a=(1+r*r)/2
    assert r==7/(6+Q(495,100))
    assert a<Q(705,1000) and 32*(1-r)>Q(1154,100)
    assert Q(296,100)<1+pl-Q(3,4)
    assert Q(494,100)>1+ph+Q(3,4)
    assert Q(502,100)<2*(pl-Q(1,2))
    vp=w*(Q(5,2)+Q(25,4)*Q(1,5)**2)
    vq=(Q(2,5)+Q(2,25))/(4*w)
    assert vq+2*a*a*vp<Q(115,100)
    # Additional physical field plus pointer energy, reference subtraction fixed.
    tr=2*(Q(5,2)+Q(25,4)+Q(2,100))
    assert (2*a+Q(1,2))*tr<34
    # Bound all harmonics using short Taylor enclosures and Parseval.
    N=12
    b=Q(2,N+1)
    V=2/pl+b*(Q(15,2)-1/ph)
    for n in range(1,N+1):
        x=Q(2*n)
        c=sum((-1)**j*x**(2*j)/factorial(2*j) for j in range(51))
        lo=c-x**101/factorial(101)
        V+=2/pl*max(Q(),(1-lo)/n-b)
    assert V<Q(328,100)
    v=Q(115,100)+a*V
    z=Q(618,100)
    assert Q(1154,100)**2 > z*z*v
    tail=2/(Q(5,2)*z*exp_low(z*z/2))
    assert tail<Q(1,10**9)
    print('Meter sd^2 < 1.15. Added free-field and pointer energy < 34.')
    print('One-field increment variance < %.7f; two-site error < %.7g'%(float(V),float(tail)))
    # Persistent symmetry shift. k=1, t=4.95.
    low=1/(2*(5*ph/4+(6144+2*ph)/4))
    assert low>Q(18,1000)**2
    # Unit normal probability within 0.05/(4.95*.018) bounded by peak times width.
    assert 2*Q(5,100)/(Q(495,100)*Q(18,1000)*Q(5,2))<Q(45,100)
    print('k=1 absolute-clock sd > .018. Linear probability within .05 at 4.95 < .45.')
    A=Q(257,10**4)
    # 1.6 < log 5 < 1.61, sqrt(5)<2.237. Integral = (4-log5)/4 + A(sqrt5-1) + A^2(5log5-4)/2 + A(6-2sqrt5)
    assert 5<exp_low(Q(161,100)) and 5>exp_low(Q(8,5))+2*Q(8,5)**46/factorial(46)
    assert Q(2236,1000)**2<5<Q(2237,1000)**2
    I=(4-Q(8,5))/4 + A*(5-Q(2236,1000)) + A*A*(5*Q(161,100)-4)/2
    E=exp_low(I)+2*I**46/factorial(46)
    C2=E**2*((1+4*A)**2+16)/2
    assert C2<Q(58,10)**2
    dt2=5*Q(15,2)*C2/10**8
    assert dt2<Q(36,10**4)**2
    z=Q(8)
    assert Q(3,100)>z*Q(36,10**4)
    assert 2/(Q(5,2)*z*exp_low(z*z/2,90))<Q(14,10**16)
    assert 6144*(6144+32768*ph**2)<45100**2
    assert 151**2>(45100+ph)/2
    assert C2/(10**8*pl)<Q(33,10**5)**2
    K=10**10
    assert 4*151/(2*K*pl)+Q(33,10**5)/100<Q(34,10**7)
    assert ((3072/pl+Q(1,2))*4+10**8*Q(161,100)/2)/(2*K)<Q(403,100000)
    print('k=1e8 clock impulse norm factor < 5.8; linear timing sd < .0036.')
    print('K=1e10, k=1e8 mean log change < .00403; first-order sd < .0000034.')

def direct():
    # Actual switched linear meter using box timing ramps.
    import numpy as np
    r=140/219
    a=(1+r*r)/2
    n=np.arange(1,4097,dtype=float)
    w=.2
    b=n*w/(2*pi)
    # Transfer function of uniform smearing of the two impulse edges.
    h=np.sinc(.01*n/pi)
    ms=32*(1-r)
    print('Spatial probe 1 and 2: displacement, field variance, meter variance, individual error estimates')
    for c in (pi-.1,pi-.4):
        f=np.sqrt(2/pi)*np.cos(n*c)*(np.sinc(b)+.5*np.sinc(b+1)+.5*np.sinc(b-1))
        vf=a*(2/pi+np.sum(f**2*(1-np.cos(2*n))*h*h/n))
        assert abs(1/pi+f@f-7.5)<1e-6 and vf<2.32
        vp=.6
        for d in (pi-.1,pi-.4):
            # G kernel integrated against squared ramp derivative and final f.
            # Causal response for oscillator n>0 is -sin(2n)*h_n^2/n plus two self edges.
            l=.02
            I=2*(n*l-np.sin(n*l))/(l*l*n**3) - np.sin(2*n)*h*h/n
            # n=0, two ramp triangles give l/3.
            z=(np.arange(1000)+.5)/1000
            y=d+w*(z-.5)
            eta=(l/3-2)/pi+(np.sqrt(2/pi)*f*I)@np.cos(n[:,None]*y)
            assert np.max(eta)<-.8+1e-5 and np.min(eta)>-1.00001
            j=np.arange(64)
            eig=.01/(1.+j*j)**2
            eig[0]=2.5
            eig[2]=6.25
            vec=np.sqrt(2*w)*np.mean(np.cos(pi*j[:,None]*z)*eta,axis=1)
            vec[0]/=sqrt(2)
            vp+=a*a*float(eig@(vec*vec))
        assert vp<1.15
        print('%.6f %.6f %.6f %.4g'%(ms,vf,vp,.5*erfc(ms/sqrt(2*(vf+vp)))))

def tangent(N,k,t=4.95):
    import numpy as np
    from scipy.integrate import solve_ivp
    m=4*N
    pi=np.pi
    x=(np.arange(m)+.5)*pi/m
    n=np.arange(N)
    B=np.sqrt(2/m)*np.cos(x[:,None]*n)
    B[:,0]=m**-.5
    D=-np.sqrt(2/m)*np.sin(x[:,None]*n)*n
    w=.2
    b=n*w/(2*pi)
    c=np.sqrt(2/pi)*np.cos(n*(pi-.1))*(np.sinc(b)+.5*np.sinc(b+1)+.5*np.sinc(b-1))
    c[0]=1/np.sqrt(pi)
    def g(s):
        z=np.abs((s+pi)%(2*pi)-pi)
        return 128*(1+np.cos(4*pi*np.minimum(.25,z)))
    def rhs(t,z):
        h,d,e,H,p,q=z.reshape((6,N))
        l=(k*t)**-.5
        a,b=g(x+t-1),g(x-t+1)
        T=l*(a+b)/2
        S=l*(a-b)/2
        Y=B@h
        dt=p+B.T@(T*Y)
        et=q+l*h
        ht=-(n*n+.25/t**2)*h-l*et+B.T@(.5*(T*T-S*S+l*l)*Y-T*(B@dt)+S*(D@d))
        pt=-n*n*d+D.T@(S*Y)
        qt=-n*n*e
        return np.concatenate((H,dt,et,ht,pt,qt))
    z=np.zeros((6,N))
    z[3]=c/np.sqrt(k*t)
    sol=solve_ivp(rhs,(t,1),z.ravel(),method='DOP853',rtol=1.e-7,atol=1.e-10)
    if not sol.success:raise ValueError(sol.message)
    h,d,e,H,p,q=sol.y[:,-1].reshape((6,N))
    o=np.maximum(n,1)
    sd=np.sqrt(.5*np.sum(o*(h*h+d*d+e*e)+(H*H+p*p+q*q)/o))
    F=np.sqrt(pi)*np.sqrt(k)*(H[0]-.5*h[0])+.5*((B@d)@g(x)*np.sqrt(pi/m)+np.sqrt(pi)*e[0])
    return sd,F,sol.nfev

if __name__=="__main__":
    elementary()
    print('Stationary pointer flux test. Norm lower from adjacent positive modes')
    for N in (16,64,256,1024):
        vals=[]
        for n in range(3,N):
            r=Q(1+n*n,1+(n+1)**2)
            bracket=(n+1)/r-n*r
            assert bracket>=1
            vals.append(bracket**2)
        print('N=%d last bracket %.6f lower sd %.6f'%(N,float(bracket),pi/(4*.2)*sqrt(float(sum(vals)))))
    direct()
    print('Clock diagnostic. k N sd(h) symmetry derivative (target 1)')
    for k in [1,1000,10**8]:
        for n in [16,32,64]:
            sd,a,_=tangent(n,k)
            print('%9i %2i %.5g %.5g'%(k,n,sd,a))
            if k==1:
                assert sd>.018
            if k==10**8:
                assert sd*4.95<.0036 and abs(a-1)<1.e-5
    print('k=1 diagnostic fails convergence. The rigorous lower bound does not require this sum.')
