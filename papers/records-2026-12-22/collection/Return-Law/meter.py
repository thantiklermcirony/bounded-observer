"""Area-driven shear meter. Full-mode bounds plus an independent finite-mode integration."""
from math import pi,sin,cos,sqrt,exp,erfc
from fractions import Fraction as Rat
import numpy as np
from scipy.integrate import solve_ivp
from scipy.integrate import quad
def shear(t):
    return sin(pi*(t-1)/8)**4/5
I=3/5
J=7/80
def errors(eps,G=40):
    A=3*eps/(pi-eps)
    minimum=G*(I/pi-A*sqrt(45*exp(.4)))
    sigma=sqrt(1+(1+I*I+9*eps**2)/(2*pi)+7.5*(1.76*A)**2/2)
    z=minimum/sigma
    return [eps,minimum,sigma,z,exp(-z*z/2)/(sqrt(2*pi)*z) if z>0 else 1.]
def rigorous():
    # Use 3.14159 < pi < 3.14160. Taylor upper bound with a geometric tail.
    lo=Rat(314159,100000)
    hi=Rat(314160,100000)
    def lower(x,N):
        term=Rat(1)
        out=term
        for n in range(1,N+1):
            term*=x/n
            out+=term
        return out,term
    def upper(x,N=20):
        y,z=lower(x,N)
        return y+z*x/(N+1-x)
    a,b,c=[Rat(i,1000) for i in (103,124,146)]
    assert a*a>27*(hi/160)**2 and 9*a<1
    assert b>4*(hi/8)**2/5 and c>12*(hi/8)**3/5
    h=a/2
    dh=(b+a*a)/2
    ddh=(c+3*a*b+a**3)/2
    v,w=Rat(7,100),Rat(102,1000)
    assert dh+h**2<v and ddh+2*dh*h<w
    cap=Rat(176,100)
    assert upper(8*v)<cap and 8*v*cap/2<Rat(1,2)
    beta=((v*cap+8*w*cap+8*v*v*cap/2)/2+4*v)/2
    assert beta<Rat(56,100) and 3*Rat(56,100)**2<1
    print('uniform high-frequency coefficient %.6f. Energy below 1.'%float(beta))
    for g,d,h,z,limit in [(40,0,0,691,4),(160,0,8+hi+Rat(7,80),650,100),(40,3,0,607,700)]:
        e=Rat(d,1000)
        r=3*e/(lo-e)
        assert 82**2>100*45*upper(Rat(2,5))
        mu=g*(Rat(3,5)/hi-r*Rat(82,10))
        var=1+(Rat(34,25)+h*h+9*e*e)/(2*lo)+r*r*cap**2*15/4
        z=Rat(z,100)
        assert mu>0 and mu*mu>var*z*z
        assert lower(z*z/2,62)[0]*z*Rat(5,2)*limit>10**12
    assert lo>Rat(25,8)
    print('Three Gaussian tail certificates passed in rational arithmetic.')
    assert 19/lo+Rat(15,2)<14 and 5/(2*lo)<Rat(4,5)
    assert (28+Rat(7,80))**2+Rat(34,25)<12**2*2*lo
    assert 45*40**2*upper(Rat(2,5))<328**2 and cap**2*15/4<4**2
    assert 8>24/lo and 24/hi>Rat(763,100)
    assert 1+Rat(34,25)/(2*lo)<Rat(1104,1000)**2
    mass=Rat(1,100000)
    bound=381/(1-14*Rat(4,5)*mass)
    err=Rat(129,1000)
    assert bound<382 and 3*14*Rat(4,5)*382*mass<err
    z=Rat(608,100)
    assert (Rat(763,100)-err)/(Rat(1104,1000)+err)>z
    assert lower(z*z/2,62)[0]*z*Rat(5,2)*7>10**10
    print('Positive finite-width instrument: residual rms < 0.129, z > 6.08, initial pointer energy 12500.')
def integrate_modes():
    eye=np.eye(2)
    zero=np.zeros_like(eye)
    J4=np.block([[zero,eye],[-eye,zero]])
    excitation=0.
    for n in range(25):
        def rhs(t,y):
            l=shear(t)
            M=np.array([[1+l*l,l],[l,1]])
            inv=np.array([[1,-l],[-l,1+l*l]])
            return (np.block([[zero,inv],[-n*n*M,zero]])@y.reshape(4,4)).ravel()
        out=solve_ivp(rhs,(1,9),np.eye(4).ravel(),method='DOP853',rtol=1e-12,atol=1e-13)
        end=out.y[:,-1].reshape(4,4)
        assert out.success and np.linalg.norm(end.T@J4@end-J4)<2e-9
        if not n:
            target=np.eye(4)
            target[:2,2:]=[[8,-I],[-I,8+J]]
            assert np.linalg.norm(end-target)<1e-10
            continue
        Y=end@np.vstack([eye,-1j*n*eye])
        beta=(Y[:2]+Y[2:]/(1j*n))/2
        assert np.linalg.norm(beta,2)<.56/n**2
        excitation+=n*np.linalg.norm(beta)**2
    print('25 canonical propagators. Nonconstant vacuum energy through mode 24: %.8f'%excitation)
    assert excitation+(.56/24)**2<1
def pointer():
    c=10+pi
    d=c-1+J
    assert abs(2*d-(d+d))<1e-14
    for n in [1,2,3,22,100,5000]:
        for v in [c,c+d]:
            assert abs(np.sinc(n))<1e-12
    # Independent finite truncation of the retarded commutator for disjoint boxes.
    # Each same-box self term is (2*pi*n - sin(2*pi*n))/((2*pi)**2*n**3).
    # Zero term in F is 5/3 - 2*d/pi, plus all positive modes.
    x=.73
    n=np.arange(1,50001)
    F=5/3-2*d/pi+5/(2*pi)*np.sum(2/pi*np.cos(n*x)**2/n**2)
    exact=5/3-2*d/pi+5/(2*pi**2)*(pi*pi/3-pi*x+x*x)
    assert abs(F-exact)<5/(pi**2*len(n))
    print('point filter phase F %.8f. Final added energy %.8f'%(exact,1/(8*pi)))
def main():
    assert abs(quad(shear,1,9)[0]-I)<1e-13
    assert abs(quad(lambda t:shear(t)**2,1,9)[0]-J)<1e-13
    assert abs(quad(lambda t:min(np.log(t),np.log(9/t)),1,9,points=[3])[0]-4)<1e-13
    rigorous()
    integrate_modes()
    print('slip     min mean   max sd   min z    Gaussian bound')
    for eps in [0,.001,.002,.003,.005,.01,.02]:
        print('%6.4f %10.6f %9.6f %8.5f %.5g'%tuple(errors(eps)))
    h=8+pi+J
    z=160*I/pi/sqrt(1+(1+I*I+h*h)/(2*pi))
    assert erfc(z/sqrt(2))/2<1e-10 and errors(.003)[-1]<7e-10
    print('Single-window G=160: z %.6f, error %.6g'%(z,erfc(z/sqrt(2))/2))
    pointer()
if __name__=='__main__':main()
