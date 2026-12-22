"""Checks of the two-stage relay, including integration in canonical variables."""
from math import pi, sin, sqrt, exp, cosh, sinh
from fractions import Fraction as R
import numpy as np
from scipy.integrate import solve_ivp
def series(x):
    assert 0<=x<1
    a=c=s=R(1)
    s=R(0)
    for j in range(1,17):
        a*=x/j
        if j%2:s+=a
        else:c+=a
    tail=a*x/(17-x)
    return c+tail,s+tail
def bounds():
    low,high=R(314159,100000),R(314160,100000)
    e1,e2=R(1,10),R(3,50)
    assert 2*e1*(1+high)<1 and 2*e2*(1+2*high)<1
    assert sum(4*e+high*e**2/2 for e in [e1,e2])<R(67,100)
    assert sum(12*e+4*e**2 for e in [e1,e2])<R(21,10)
    assert sum(series(R(67,100)))<2
    assert (2*R(231,100)+R(21,100)*R(67,100))/4+R(67,100)**2/2<R(3,2)
    c2=series(2*e2)[0]
    r1,r2=[series(2*e)[1]-2*e for e in (e1,e2)]
    d1,d2=[e*low/2 for e in (e1,e2)]
    D1,D2=[e*high/2 for e in (e1,e2)]
    assert 1+8/(3*low)<R(186,100)
    # sqrt(2)<1.415, sqrt(8)<2.83, cos(.5)>.875
    assert R(1415,1000)**2>2
    for k,m,M,m0,m1,B in [
        (c2*r1,d1-r1,c2*(D1+r1),1260,1100,1400),
        (r1*r2,(d1-r1)*(d2-r2),(D1+r1)*(D2+r2),123,108,140)]:
        m*=8/(3*high)
        M*=8/(3*low)
        rem=R(186,100)*R(1415,1000)*k
        assert m-rem>R(m0,10000) and M+rem<R(B,10000)
        assert R(7,8)*m-rem>R(m1,10000)
        assert high*(M+R(283,100)*k)**2<4*R(B,10000)**2
        print('all phases: norm in (%.8f, %.8f), aperture norm > %.8f'%
              (float(m-rem),float(M+rem),float(R(7,8)*m-rem)-1e-8))
    C=R(122,100)
    assert series(R(64,100))[0]<C
    assert R(1,2)/low+C*R(1733,1000)*high+1<8 and R(1733,1000)**2>3
    assert 16*high**5<4900 and 4*high**3<125 and 3*high<10
    assert 2*(R(4900,54)+3*(10+125)+160)<1400
    assert R(1,2)/low+C*R(1225,1000)*(R(1415,1000)*high+4)<14
    assert R(1225,1000)**2>R(3,2)
    def upper(x):
        # e^-x <= [sum_{k=0}^96 x^k/k!]^-1
        a=y=R(1)
        for k in range(1,97):
            a*=x/k
            y+=a
        return 1/y
    risk=sum(2*upper((R(m,10000)*4096)**2/64) for m in [1100,108])
    risk2=sum(R(5600+112*(B*100)**2,(m*100)**4) for B,m in [(1400,1260),(140,123)])
    assert risk<R(11,10**14) and risk2<R(1,10**6)
    print('probability bounds: Gaussian %.8g, additive density %.8g'%(float(risk),float(risk2)))
    print('initial excess energy for A=4096: %.6f'%(7*pi*4096**2/8))
def pair(n,e):
    # Solve the original second-order equation with conjugate canonical momenta.
    S=np.array([[0.,1.],[1.,0.]])
    I=np.eye(2)
    def rhs(v,y):
        t=2*e*sin(v)**2
        c,s=cosh(t),sinh(t)
        phi,p=y.reshape(4,4).reshape(2,2,4)
        return np.stack([(c*I-s*S)@p, -n*n*(c*I+s*S)@phi]).ravel()
    run=solve_ivp(rhs,(0,pi),np.eye(4).ravel(),method='DOP853',rtol=2e-12,atol=2e-13)
    assert run.success
    F=run.y[:,-1].reshape(4,4)
    J=np.block([[0*I,I],[-I,0*I]])
    assert np.linalg.norm(F.T@J@F-J)<1e-8
    if n==0:
        assert np.linalg.norm(F[2:]-np.eye(4)[2:])<1e-12
        return 1.,0.
    w=(-1)**n*(F[2:]+1j*n*F[:2])
    M=w[:,2:]
    N=w[:,:2]/(1j*n)
    a,b=(M+N)/2,(M-N)/2
    assert np.linalg.norm(a-I*a[0,0])+np.linalg.norm(b-S*b[0,1])<1e-9
    a,b=a[0,0],b[0,1]
    assert abs(abs(a)**2-abs(b)**2-1)<1e-9
    assert abs(b-(1j*pi*e/2 if n==1 else 0))<sinh(2*e)-2*e+1e-9
    return a,b
def integrate(N=32):
    values=[]
    for n in range(N+1):
        a,b=pair(n,.1)
        c,d=pair(n,.06)
        if n==0:continue
        y,z=c*b,d*b.conjugate()
        ny,nz=abs(y)**2+abs(d)**2,abs(d*a)**2
        assert max(ny,nz)<min(sinh(.32)**2,2.25/n**4)
        g=.5 if n==2 else 8*sin(n*pi/2)/(pi*n*(4-n*n))
        values.append((n,y*g,z*g,ny,nz))
        if n<=3:print('n %d: Y gain %.10f Z gain %.10f, N(Y) %.8g N(Z) %.8g'%(n,abs(y),abs(z),ny,nz))
    phase=np.linspace(0,2*pi,1025)
    for j in [1,2]:
        f=np.array([sum(np.real(np.exp(1j*n*phase)*v[j]*(1 if k==0 else (-1)**j*1j*n)) for v in values for n in [v[0]]) for k in [0,1]])
        amp=np.linalg.norm(f,axis=0)
        assert amp.min()>[0,.126,.0123][j] and amp.max()<[0,.14,.014][j]
        print('receiver %d: %.8f to %.8f in %d-mode illustration'%(j,amp.min(),amp.max(),N))
if __name__=='__main__':
    bounds()
    integrate()
