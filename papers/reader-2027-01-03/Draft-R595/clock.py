"""Autonomous clock, sparse transmission, and the cost of a timed mark.
Python 3.11, numpy and scipy. No network, hardware or provider calls.
"""
import os
for name in ("OPENBLAS_NUM_THREADS","MKL_NUM_THREADS","OMP_NUM_THREADS"):
    os.environ[name]="1"
from fractions import Fraction as F
from math import comb, factorial as fact, isqrt, sqrt, cos, sin, pi, acos, log, atan
from itertools import product
import numpy as np
from scipy import sparse as sp
from scipy.sparse.linalg import expm_multiply
from scipy.optimize import brentq

def up(x):
    # Upper square root on a rational grid, including when x is a square.
    L=10**55
    assert x>=0
    v=isqrt((x*L*L)//1)
    q=F(v+1,L)
    assert q*q>=x
    return q

def estimate(d,r,eta):
    # Rigorous norm bound using 3.14159 < pi < 3.14160.
    pl=F(314159,100000)
    pu=F(314160,100000)
    m=2*r
    X=500001*d
    M=32*m+3*X+4000
    B=F(2,32**m)+F(1,10**140)
    assert 2*F(11,12)**4000<F(1,10**140)
    norm=pl*F(comb(4*r,2*r),4**(2*r))
    C=up(1/(2*pl*norm))
    V=F(2**(4*r)*fact(2*r-1)*fact(2*r),fact(4*r))/norm
    a=pu*F(fact(2*r),fact(r)*2**r)
    b=2**(r+1)*fact(r)*up(F(1,2*r+1))
    scale=C*F(1,(r-1)*d**(r-1))
    U,W=a*scale,(a+b)*scale
    dist=up(F(2))*(W/2+B)+up(2*W**2+U**2)+up(F(3*d,2)*V)*eta+up(F(2))*X*B
    return M,dist,(dist+W/2+B)**2

def qsl(x):
    a=(sin(x)-x*cos(x))/(1-cos(x))
    b=x*sin(x)/(1-cos(x))-1
    p=-b/(1-b)
    z=1-p+p*np.exp(1j*x)
    return a,b,p,z

def limit(e):
    r=2*sqrt(e*(1-e))
    start=brentq(lambda x:qsl(x)[1],2,3)
    x=brentq(lambda x:abs(qsl(x)[-1])-r,start,pi)
    a,b,p,z=qsl(x)
    assert abs(abs(z)-r)<1e-12
    m=a-r*sqrt(a*a+b*b)
    assert abs(m-p*x)<1e-11
    return m

def analytic():
    # Beams with all six input labels. Only their free port overlap enters here.
    eta=F(8,10**6)
    assert 6*(F(314160,100000)/(4*F(2499995,10000000))*F(1,10**6))**2<eta**2
    print("Gate 1e-6 ending 1/4. One query anywhere from 1/4 to 1/2.")
    print("d   r   detector levels  failure (perfect port)  failure (moving pair)")
    for d,r in [(12,7),(16,9),(20,11),(24,13),(28,15),(30,16),(32,17)]:
        M,dist,f=estimate(d,r,eta)
        clear=estimate(d,r,F(0))[2]
        print("%2d %2d   %10d       %.7e             %.7e"%(d,r,7*M+6,float(clear),float(f)))
        if d==12:assert f<F(1,200)
        if d==16:assert f<F(1,10000)
        if d==30:
            assert f<F(41,10**10) and clear<F(1,10**10)
            assert dist<F(63,10**6)
            print("At d=30, state-vector bound %.8e, mean clock energy/hbar %d"%(float(dist),2*d*10**6))
    print("Sharp energy and contact lower bounds in units hbar/window")
    for e in [1e-2,1e-4,4.1e-9]:
        print("failure %.3g energy %.9f contact %.9f"%(e,limit(e),acos(2*sqrt(e*(1-e)))))
    for x in np.linspace(2.34,pi,101):
        a,b,p,z=qsl(x)
        assert 0<=p<=.5+1e-12
        assert abs(x*p-(a-abs(z)*np.hypot(a,b)))<1e-12
        for y in np.linspace(0,2*pi,1001):
            assert y-a*(1-cos(y))-b*sin(y)>-1e-12
    print("101 sharp two-level witnesses, 101101 supporting-line controls")

    print("The whole-plateau logarithmic bound, hbar/window, window 1e-6, horizon 1/2")
    for e in [1e-2,1e-4,4.1e-9,1e-12]:
        c=2*sqrt(e*(1-e))
        lower=2/pi*(1-2e-6)*log(1/c)
        for y in [1e-2,1e-3,1e-4]:
            finite=2/pi*(atan(y)-atan(2e-6*y))*log(1/c)/y
            assert 0 < finite < lower and lower-finite < lower*y*y/2
        print("failure %.4g bound %.9f"%(e,lower))
    # Repeated signal channel. eta <= 2 exp(-r), bounded by 2*(3/8)^r.
    print("Repeated-port concentration bounds")
    for r in [8,12,16,24,32]:
        levels,dist,fail=estimate(2*r,r,2*F(3,8)**r)
        assert fail<F(1,10**(r//2-1))
        print("r %d levels %d failure %.5g"%(r,levels,float(fail)))
    print("Dust upper limits on numerical hbar at unit density and strip width 5e-7")
    vol=(2*pi)**2*5e-7
    lower=2/pi*(1-2e-6)*log(1/(2*sqrt(4.1e-9*(1-4.1e-9))))
    print("closed budget %.8e, d=30 clock alone %.8e"%(vol*1e-6/lower,vol*1e-6/60))

def sample():
    # Independent scaled full dynamics. The two populated species occupy two sites.
    # One target and a different decoy label. All other output arms decouple.
    # M=1168 is finite here. Large-clock guarantees above come from the proof.
    t=10.;d=12;r=7;g=d
    X=round(2*g*t)
    M=32*2*r+3*X
    n=M+2*(M+1)
    states=list(product(range(2),repeat=3))
    A=np.diag([int(y==u and y!=w) for y,u,w in states])
    B=np.diag([int(y==w and y!=u) for y,u,w in states])
    assert np.max(A@B)==0
    I=np.eye(2); flip=I-I[:,::-1]; eye=sp.eye(n,format='csr')
    # Support, target, decoy each tunnel autonomously.
    h=pi/(2*t)
    H0=h*(2*np.kron(flip,np.eye(4))+np.kron(I,np.kron(flip,I))+np.kron(np.eye(4),flip))
    def near(count):
        return sp.diags([-g,-g],[-1,1],shape=(count,count),format='csr')
    Hc=sp.block_diag([near(M),near(M+1),near(M+1)],format='csr')
    def edge(i):
        return sp.csr_matrix(([-g,-g],([i,M-1],[M-1,i])),shape=(n,n))
    H=sp.kron(Hc,np.eye(8))+sp.kron(eye,H0)
    H=(H+sp.kron(edge(M),A)+sp.kron(edge(2*M+1),B)).tocsr()
    H.eliminate_zeros()
    # Common shift 2g suppressed. Check simultaneous translation and reality.
    tr=(np.arange(8*n).reshape(-1,8)[:,::-1]).ravel()
    assert (H-H.T).nnz==0 and (H[tr,:][:,tr]-H).nnz==0
    # Finite-volume focused packet through Fourier quadrature.
    def packet(q):
        p=np.arange(q)*(2*pi/q)
        wave=(np.sin(p)**(2*r))*(p<pi)*np.exp(-1j*X*np.cos(p))
        c=np.fft.ifft(wave)[-M:]
        return c/np.linalg.norm(c)
    c=packet(32768)
    assert np.linalg.norm(c-packet(65536))<1e-11
    psi=np.zeros(n*8,dtype=complex);psi[2:M*8:8]=c
    e=np.vdot(psi,H@psi).real
    assert abs(e-4*h)<1e-10
    print("Scaled moving station: dimension",H.shape[0],"time, blank, correct, decoy, support-target parity")
    # Uniform grid spacing 0.5 places samples at both ends of the unit gate.
    final=[]
    for index,y in enumerate(expm_multiply(-1j*H,psi,start=0,stop=2*t,num=41,traceA=-1j*e*n*8)):
        assert abs(np.linalg.norm(y)-1)<2e-10 and abs(np.vdot(y,H@y).real-e)<1e-9
        assert abs(np.vdot(y,y[tr]))<1e-10
        a=y.reshape(-1,8)
        energy=np.vdot(a,a@H0).real
        # Bipartite lattice and imaginary nearest-neighbor coherences.
        assert abs(energy-e)<1e-10
        # Correlated recoil is detected by correlations rather than mean kinetic energy.
        Q=np.kron(I[:,::-1],np.kron(I[:,::-1],I))
        corr=np.vdot(a,a@Q).real
        if abs(corr)<1e-10:corr=0.
        prob=(np.abs(a)**2).sum(axis=1)
        s=[prob[:M].sum(),prob[M:2*M+1].sum(),prob[2*M+1:].sum()]
        if index in (0,18,19,20,21,22,30,40):
            print("%5.1f   %.8f  %.8f  %.8f  %+.8f"%(index/2,*s,corr))
        if index<20:assert s[0]>.99
        if index>20:final.append(s[1])
    assert min(final)>.99
    print("Translation, normalization and energy tests passed at 41 times")
    print("All 30 distinct ordered label pairs equivalent by rail relabeling")

if __name__=='__main__':
    if not __debug__:raise RuntimeError('enable Python assertions')
    analytic()
    sample()
