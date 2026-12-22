"""An autonomous, conformal two-channel learner. Dimensionless test inputs."""
from math import comb,sin,pi,sqrt
from fractions import Fraction as F
from collections import Counter
from itertools import product
import numpy as np
from scipy.linalg import expm
from scipy.integrate import quad,solve_ivp
from scipy.optimize import brentq

def charges(n):
    if n==3:
        X=Y=F(47,72)
        g=F(1,36)
        a,b,c,d=2,-3,1,6
    elif n==2:
        X=Y=F(3,8)
        g=F(1,4)
        a,b,c,d=1,1,-2,-2
    else: raise ValueError
    A,B,C,D=X+g*a*a,Y+g*b*b,X+Y+g*c*c,g*d*d
    assert (A+B+C,D)==(3,1)
    return A,B,C,D

def phases(n):
    for x in range(6):
        for s in range(1 if n==3 else 2):
            z=np.exp(2j*pi*x/6)
            U,V=(z**-2,z**3) if n==3 else (z,(-1)**s/z)
            assert abs(U**n*V**2-1)<1e-12
            a,b,c=(U.conjugate(),V.conjugate(),U*V) if n==3 else (U,V.conjugate(),V/U)
            def read(amps):
                p=np.abs(np.fft.fft(amps)/6)**2
                i=int(np.argmax(p))
                assert abs(p[i]-1)<2e-12
                return i
            # B is cleared by subtracting 3j modulo 6 before the A transform.
            u=read([a**j*b**((3*j)%6) for j in range(6)])
            decoded=tuple(read([v**j for j in range(6)]) for v in (a,b,c))
            expected=((2*x)%6,(-3*x)%6,x) if n==3 else (x,(x+3*s)%6,(-2*x+3*s)%6)
            assert decoded==expected and (decoded[0]+3*decoded[1])%6==u
            assert (u*(-1 if n==3 else 1))%6==decoded[2]
            yield (*decoded,u)

def best(rows,i):
    h=Counter((r[i],r[2]) for r in rows)
    return F(sum(max(h[a,c] for c in range(6)) for a in range(6)),len(rows))

def correct(r,p=F(1,5)):
    return sum(comb(r,i)*p**i*(1-p)**(r-i) for i in range(r//2+1))

def ideal(r):
    return correct(r)*(1-F(1,3**r))
def setup(r,wait=24,extra=0):
    L=4*r+5+wait
    om=4/(L+1)
    R=3*(r+1)+(r+3)+om*L/2+extra
    return L,om,R
def time_left(R,lam=1.e-5,k=0.,B=.01):
    # x=1/a. Expanding from a=1 with no turnaround.
    if min(lam-k*x*x+B*R*x**4 for x in (0.,1.,sqrt(max(0,min(1,k/(2*B*R))))))<=0:
        raise ValueError("not the eternal expanding branch")
    return quad(lambda x:1/sqrt(lam-k*x*x+B*R*x**4),0,1,epsabs=1.e-11,epsrel=1.e-12)[0]
def score(r,lam=1.e-5,k=0.,extra=0):
    L,w,R=setup(r,extra=extra)
    T=time_left(R,lam,k)
    end=pi/w
    done=sin(min(w*T,pi)/2)**(2*L)
    return R,end,T,done,float(ideal(r))*done
def cutoff(r):
    return brentq(lambda lam:score(r,lam)[2]-score(r,lam)[1],1.e-8,.1,xtol=2e-16)
def check_walk(r):
    L,w,R=setup(r)
    off=np.array([.5*w*sqrt((j+1)*(L-j)) for j in range(L)])
    assert max(off)<=1.0000000001
    A=np.diag(off,-1)+np.diag(off,1)+np.eye(L+1)*(w*L/2)
    assert np.linalg.eigvalsh(A).min()>-1.e-10
    assert abs(A[0,0]+3*(r+1)+r+3-R)<1.e-12
    t=2*np.arcsin(sqrt((L-13)/L))/w
    window=0
    for u in (0.0,t,pi/w,min(pi/w,time_left(R))):
        psi=expm(-1j*u*A)[:,0]
        p=sin(u*w/2)**2
        analytic=[comb(L,i)*p**i*(1-p)**(L-i) for i in range(L+1)]
        assert np.max(abs(abs(psi)**2-analytic))<1.e-10
        if u==t:window=sum(analytic[L-25:L])
    def event(t,x):return x[0]
    event.terminal=True
    def rate(t,x):return [-sqrt(1.e-5+.01*R*x[0]**4)]
    sol=solve_ivp(rate,(0,2*time_left(R)),[1.],events=event,rtol=1.e-11,atol=1.e-13,method='DOP853')
    assert sol.success and abs(sol.t[-1]-time_left(R))<1.e-8
    print("clock audit",r,"window %.9f"%window,"time %.8f"%t,"geometry %.8f"%sol.t[-1])
if __name__=='__main__':
    for n in (3,2):
        a,b,c,d=charges(n)
        print("Energies",n,2,*charges(n),"contrast",(c-a-b)/d)
        rows=list(phases(n))
        assert len({(a,b) for a,b,c,u in rows})==len(rows)
        for i in (2,3):
            assert Counter(r[i] for r in rows)==Counter({j:len(rows)//6 for j in range(6)})
        print("central signals",len(rows),"A only",best(rows,0),"B only",best(rows,1),"both",1)
    print("r  R  transfer  horizon  ideal_success  peak_done  peak_joint  critical_lambda")
    for r in (1,3,5,7,9,11,13,15):
        E,end,T,p,j=score(r)
        print(r,'%.6f %.6f %.6f %.8f %.9f %.9f %.11g'%(E,end,T,float(ideal(r)),p,j,cutoff(r)))
    for r in (3,5,7,9):check_walk(r)
    print("r=5, geometry or load intervention, curvature extra horizon peak_done peak_joint")
    for k,extra in [(0.,0.),(-.001,0.),(.001,0.),(0.,30.),(0.,100.)]:
        _,_,T,p,j=score(5,k=k,extra=extra)
        print(k,extra,'%.7f %.9f %.9f'%(T,p,j))
    print("Lambda and best odd trial count in 1..31")
    for lam in [1e-6,3e-6,1e-5,3e-5,1e-4]:
        v,r=max((score(r,lam)[4],r) for r in range(1,32,2))
        print("%.2g"%lam,r,"%.8f"%v)
