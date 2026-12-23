"""R67. Constrained Einstein and material evolution in the homogeneous core."""
from math import sin,cos,sinh,cosh,exp,sqrt,pi
from fractions import Fraction as Q
import numpy as np
from scipy.integrate import solve_ivp, quad
e=.5
T=1.25

def pulse(t):
    if not 0<t<1: return 0.,0.,0.
    x=4*t*(1-t)
    y=4-8*t
    return x**8, 56*x**6*y*y-64*x**7,336*x**5*y**3-1344*x**6*y

def solve(fun,init,to=T):
    res=solve_ivp(fun,[0,to],init,atol=2e-14,rtol=4e-13,
                  method='DOP853',dense_output=True,max_step=.008)
    assert res.success
    return res

def f(k,s):
    if k==-1: return cosh(s),sinh(s)
    if k==0: return 1.,0.
    return cos(s),-sin(s)

def flat(k):
    def rhs(t,z):
        s,p=z
        F,dF=f(k,s)
        return [p,-e**2*F*dF]
    return solve(rhs,[0,e])

def main():
    mixed()
    # Independent quartic oscillator and original angular metrics.
    quartic=solve(lambda t,y:[y[1],-2*e*e*y[0]**3],[0.,e])
    plus,minus=flat(1),flat(-1)
    for t in np.linspace(0,T,257):
        u,v=quartic.sol(t)
        assert abs(v*v-e*e*(1-u**4))<1e-12
        assert abs(sin(plus.sol(t)[0])-u)<1e-12
        assert abs(sinh(minus.sol(t)[0])-u)<1e-12
    I=quad(lambda t:pulse(t)[0]*quartic.sol(t)[0]**2,0,1,epsabs=1e-14)[0]
    ell=4*pi/(3*e*e*I)
    assert 0<ell<3600
    R=.5*ell*quad(lambda t:(8*(4*t*(1-t))**7*(4-8*t))**2,0,1,epsabs=1e-13)[0]
    print('257 times. Opposite stresses and quartic invariant passed.')
    print('I = %.10f   ell squared = %.7f   leading recoil slope = %.6f'%(I,ell,-R))
    print('alpha    K    phase at j=-1, 0, +1        central recoil / delta')
    for power in (8,12,16,40):
        alpha=2.**(-power)
        for k in (-1,0,1):
            vals=[trial(alpha,k,j,ell) for j in (-1,0,1)]
            slope=(vals[2]-vals[0])/(2*alpha*alpha)
            if power<40:
                assert abs(slope/R+1)<20*alpha+.0001
                ss='%13.4f'%slope
            else:
                assert max(abs(y+2*pi*k/3) for y in vals)<1e-8
                ss='below float resolution'
            print('2^-%2d  %2d   '%(power,k)+' '.join('% .8f'%v for v in vals)+'   '+ss)
    budget=Q(5,4)*1800*(960*(40+16)+2*26880*13)/2**40
    assert budget<Q(2,1000)
    assert Q(15,16)**8>Q(59,100)
    assert Q(1,4)*Q(59,100)*Q(18,100)**2>Q(47,10000)
    assert 4*Q(22,7)/(3*Q(1,4)*Q(47,10000))<3600
    print('Conservative analytical angle error budget at alpha=2^-40: %.9f radians'%float(budget))
    print('36 homogeneous core runs. Scaled Einstein constraint checked along all 36.')
    print('The core replay does not simulate the outer transition or quantized matter.')

def mixed():
    a=Q(1,2)
    for F in (Q(3,4),Q(1),Q(5,4)):
        for r in (Q(1,4),Q(1,2),Q(1),Q(3,2)):
            R=r+a*a*(F-1)
            W=r+a*a*F
            assert W==R+a*a
            assert (1/F+a*a/r)-(1+a*a/R)==-(F-1)*(r-a*a)*W/(F*r*R)
            assert (1/F+a*a/r==1+a*a/R)==(F==1 or r==a*a)
            D=F*r
            A=W/(1+a*a)
            speeds=set()
            for B in (Q(-1,3),Q(0),Q(1,3)):
                C=(D+B*B)/A
                assert A*C-B*B==D
                # Coordinates in normalized (w,n) basis. Divide by p/V.
                x=(A-a*B)/D
                y=(-B-a*A)/D
                assert x-a*y==W/D and (A-D*x)/a==B
                speeds.add(x)
            assert len(speeds)==3
    print('12 exact diagonal transfers and 36 mixed kinetic matrices passed.')

def trial(alpha,k,j,ell):
    delta=alpha**2
    # Mean log scale for axes 1 and 2, axis 3. Shear divided by delta.
    def data(y):
        x,z,A,h,r,B,Z,p,s,v,phase=y
        q=exp(-2*x)
        q1=q*exp(-delta*A)
        q2=q*exp(delta*A)
        q3=exp(-2*z)
        QD=-2*q*sinh(delta*A)/delta
        w,w2,w3=pulse(Z)
        F,dF=f(k,s)
        Q1=q1*(1+j*delta*w2/2+e*e*F*F)
        Q2=q2*(1-j*delta*w2/2+e*e)
        Q3=q3*(1+e*e)
        return q1,q2,QD,w2,w3,F,dF,Q1,Q2,Q3
    def rhs(t,y):
        x,z,A,h,r,B,Z,p,s,v,phase=y
        q1,q2,QD,w2,w3,F,dF,Q1,Q2,Q3=data(y)
        theta=alpha*(2*h+r)
        dB=-theta*B+(1+e*e)*delta*QD+j*delta*w2*(q1+q2)/2+e*e*q1*(F*F-1)
        return [alpha*h,alpha*r,B,-theta*h+alpha*(1+(Q1+Q2)/2),
                -theta*r+alpha*(1+Q3),dB,p,-theta*p-j*delta**2*w3*QD/4,
                v,-theta*v-e*e*q1*F*dF,-ell*exp(2*x+z)*w2*QD/4]
    init=sqrt((3+2*e**2)/3)
    sol=solve(rhs,[0.,0.,0.,init,init,0.,0.,1.,0.,e,0.])
    for y in sol.y.T:
        x,z,A,h,r,B,Z,p,s,v,phase=y
        *_,Q1,Q2,Q3=data(y)
        rho=1+.5*(p*p+v*v+Q1+Q2+Q3)
        assert abs(h*h+2*h*r-delta*B*B/4-rho)<2e-10
        assert p>0
    assert sol.y[6,-1]>1
    return sol.y[-1,-1]

if __name__=='__main__': main()
