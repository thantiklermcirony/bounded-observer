"""Two-level linear-control comparison with matched phases."""
import numpy as np
from math import sqrt,cos,sin,atan2,pi,isqrt
from fractions import Fraction as Q
if not __debug__:
    raise RuntimeError("Enable assertions")
n=64
m=4
beta=1-3/n
v=m/n


def sq(z):
    return (1+z)**2+12*m*z/n+19*m*z*z/n**2


def amplitude(sign,count):
    psi=np.array([1.+0j,0j])
    baseline=phases=0.
    a=sign*v
    for j in range(count):
        z=1-(j+.5)/(2*count)
        x0=sqrt(sq(z))
        scale=2*n/(count*z*z)
        Z=x0+beta*z*z*a/x0
        X=z*a*sqrt(2-beta**2*z*z/x0**2)
        h=sqrt(Z*Z+X*X)
        assert abs(h*h-sq(z)-2*beta*z*z*a-2*z*z*a*a)<2e-14
        theta=atan2(X,Z)
        if j: assert abs(theta)<=abs(last)
        last=theta
        baseline+=scale*x0
        phases+=scale*(h-x0)
        psi=cos(scale*h)*psi-1j*sin(scale*h)/h*np.array([[Z,X],[X,-Z]])@psi
    arm=psi[0].conjugate()*np.exp(-1j*baseline)
    assert abs(arm-np.exp(1j*phases))<.045**2/2+1e-10
    assert abs(np.linalg.norm(psi)-1)<1e-12
    return arm,phases


def bracket(a):
    k=10**20
    t=isqrt(a.numerator*k*k//a.denominator)
    assert t*t<=k*k*a<(t+1)**2
    return (Q(t,k),Q(t+1,k))


def interval(a,b):
    def H(z,sg):
        j=m*sg
        return ((1+z)**2+12*m*z/n+19*m*z*z/n**2+
                2*Q(n-3,n)*z*z*j/n+2*(z*j/n)**2)
    h0,hp,hm=[(bracket(H(a,sg))[0],bracket(H(b,sg))[1]) for sg in (0,1,-1)]
    def G(i,z):
        return 2*z*z*(Q(n-3+m,n)**2/(hp[i]+h0[i])**2+
                      Q(n-3-m,n)**2/(hm[i]+h0[i])**2)/h0[i]
    return np.array([2/h0[1],2/h0[0],G(1,a),G(0,b)],dtype=object)


def show(x,y):
    return "(" + str((x*10**9).__floor__()/1e9)+", "+str((y*10**9).__ceil__()/1e9)+")"


def certify():
    L=1024
    B=10**12
    code=[0,0,0,0]
    for j in range(L):
        leaf=interval(Q(L+j,2*L),Q(L+j+1,2*L))
        for i,x in enumerate(leaf):
            code[i]+=int(x*B)+(i%2)
    t,T,g,G=[Q(i,2*L*B) for i in code]
    p=np.array([Q(0)]*4,dtype=object)
    for i in range(8):
        z=1-Q(2*i+1,32)
        p+=interval(z,z)/16
    d,D=p[0]-p[3],p[1]-p[2]
    print("Root",show(t-G,T-g),"tangent",show(t,T))
    print("Gap",show(g,G),"eight-step root",show(d,D))
    assert max(D-(t-G),(T-g)-d)<Q(1,1000)
    assert Q(3,100)<g<G<Q(4,100)
    assert d>0 and D<1
    assert (Q(1,16)*Q(1,2)*Q(1415,1000)/(1-Q(1,64)))<Q(45,1000)
    return float(t-G),float(T-g),float(t),float(T)


def run():
    a,b,c,d=certify()
    for steps in (1,2,4,8,16,64,1024):
        r,x=amplitude(1,steps)
        s,y=amplitude(-1,steps)
        if steps==8:
            print("Arm-zero probabilities: +0, +pi/2, -0, -pi/2")
            print("%.12f %.12f %.12f %.12f"%tuple((1+j)/2 for j in [r.real,r.imag,s.real,s.imag]))
        print("Steps %4d, product phase %.10f, magnitude %.10f, eigenphase %.10f"%
              (steps,np.angle(r*s),abs(r*s),x+y))
        if steps in (8,1024):
            assert max(abs(r*s-np.exp(1j*u)) for u in [a,b])<.0031
            assert min(abs(r*s-np.exp(1j*u)) for u in [c,d])>.026


if __name__=='__main__':
    run()
