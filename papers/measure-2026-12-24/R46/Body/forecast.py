"""An internal controller in reduced logarithmic scale time. No gate acts on the source."""
from math import pi, sqrt
import numpy as np
from functools import reduce
from fractions import Fraction as F
T=pi/2
I=np.eye(2)
X=I[::-1].copy()
Z=np.diag([1.,-1.])
def tensor(*args):
    return reduce(np.kron,args)
def at(g,i):
    return tensor(*[g if j==i else I for j in range(3)])
def bit(i):
    return at((I-Z)/2,i)
def control(j,i):
    return bit(j)@at(X-I,i)+np.eye(8)
def block(k):
    lo,hi=sqrt(k+16),sqrt(k+256)
    return ((lo+hi)*np.eye(8)+(lo-hi)*at(X,0))/2
def evolve(H,t):
    w,u=np.linalg.eigh(H)
    return (u*np.exp(-1j*t*w))@u.conj().T

# Bits M (phase of shell), R (memory sign), D (syndrome axis).
def packets(fault,repair,apply=True):
    eye=np.eye(8)
    # The unused sensor sign has X eigenvalues +1 (False) and -1 (None).
    first=[control(0,1),control(1,0),at(X,1) if fault else (-eye if fault is None else eye),
           control(1,0) if apply else eye]
    second=[control(0,1) if repair else eye,control(0,2),control(2,0),control(1,0)]
    return first,second

cases=[(0,0,F(2,5)),(105,0,F(3,5)),(33,1,F(7,8)),(273,1,F(1,8))]
def target(x,fault,repair):
    return 4*(fault and not repair)+2*(x^(fault and not repair))+int(fault)
def stages(k,fault=True,repair=True,w=0.):
    H=block(k)
    y=np.eye(8,dtype=complex)[:,0]
    for j,layers in enumerate(packets(fault,repair)):
        y=evolve(H,T-w*(1 if j else .5))@y
        for g in layers:
            y=evolve(w*H/4+pi*(np.eye(8)-g)/2,1)@y
    return evolve(H,T-w/2)@y
def exact_checks():
    laws=[{},{}]
    for k,x,b in cases:
        H=block(k)
        assert np.allclose(H@H,(k+136)*np.eye(8)-120*at(X,0))
        for sq in [k+16,k+256]:
            e=round(sqrt(sq))
            assert e*e==sq
            laws[x][e]=laws[x].get(e,0)+b/2
        for fault in (False,True):
            for repair in (False,True):
                y=stages(k,fault,repair)
                assert abs(abs(y[target(x,fault,repair)])-1)<2e-13
        m0=np.eye(8)[:,2*x]
        for err in (0,1):
            m=at(X,1)@m0 if err else m0
            assert abs(m@H@m-m0@H@m0)<1e-12
            z=evolve(H,T)@control(1,0)@m
            assert abs((z.conj()@bit(0)@z).real-err)<1e-12
    def moments(law):
        return [sum(mass*e**j for e,mass in law.items()) for j in range(4)]
    assert all(moments(law)[:3]==[1,13,199] for law in laws)
    print('Initial expansion moments up to order three')
    for law in laws:print(' '.join(map(str,moments(law))))
    print('16 ideal histories and equal-energy fault checks passed.')
    for w in (.0025,.01,.03,.1,.2,.4):
        worst=max(1-abs(stages(k,f,r,w)[target(x,f,r)])**2
                  for k,x,_ in cases for f in [False,True] for r in [False,True])
        assert worst<=min(1,(24*w)**2)+1e-12
        print('packet width %.4f worst complete word error %.9g norm bound %.9g'%
              (w,worst,min(1,(24*w)**2)))

def certificate(w,R,L):
    assert 0<w<.5 and 1<R<=L
    V=4*pi/w
    width=pi*pi/(4*(R+1))
    angle=12*width+2*width/(T-w/2)
    cut=(1+3*T*V)*(R+12+2*V)/(L+1)
    amp=24*w+angle+cut
    return amp,amp*amp
if __name__=='__main__':
    if not __debug__:raise RuntimeError('enable assertions')
    exact_checks()
    for w,R,L in [(.001,2000,10**11),(.0001,20000,10**14)]:
        amp,loss=certificate(w,R,L)
        print('clock w %.5g R %d L %d norm %.9g word loss bound %.9g'%(w,R,L,amp,loss))
