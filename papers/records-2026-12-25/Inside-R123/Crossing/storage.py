"""A spin stored by a continuous kinetic clock. No stochastic noise in the propagation."""
from fractions import Fraction as R
from math import ceil
import numpy as np
from numpy.polynomial.legendre import leggauss

b=R(1,256)
P0=2**40
delta=2**20
assert 4+44*b<3*(4-8*b) and 4>44*b and 0<1-5*b<1+5*b<3*(1-b)
assert 1 < 2-R(delta,P0)-b < 2+R(delta,P0)+b < 3
m=b*21/6
assert R(1,2)+5/(2*delta*m)<R(50018,100000)
assert ceil((R(4,5)*delta*m-3)/2)==5733
print('Scale 25   spin success < 0.50018   90-percent target requires K >= 5733')
b=float(b)
def phase(x,A):
    # omega(P,A)-omega(P0,A) by rationalization. Omit a common rotation.
    # x is (P-P0)/delta. Integrate the ramp over [2,4] at each point.
    t,w=leggauss(12)
    t=(1+t)/2
    r=2+x*delta/P0
    def diff(z):
        return 1/(np.sqrt(r+z)+np.sqrt(2+z))-1/(np.sqrt(r-z)+np.sqrt(2-z))
    ramp=sum(c*diff(b*u**3*(10-15*u+6*u*u)) for c,u in zip(w,t))
    return 2*x*delta*(ramp+(A-4)*diff(b))
def grid(n):return (np.arange(n)+.5)*(2/n)-1
def normed(x):return (2/len(x))*np.cos(np.pi*x/2)**2
def trial(n,A):
    x=grid(n)
    w=normed(x)
    y=phase(x,A)
    assert abs(w.sum()-1)<1e-12
    slope=-np.diff(y)*n/2
    assert slope.min()>delta*b*(A-4)/6 and slope.max()<delta*b*(A-2)
    # Replace sin(D) by 1 in the numerical cross-check only, error < 7.2e-13.
    g=w*np.exp(1j*y)
    un=abs(g.sum())
    assert un<5/(delta*b*(A-4)/6)
    results=[]
    for K in [16,1024,4096,16384,65536]:
        # Perfect choice of spin per bin is the modulus of the complex integral.
        opt=np.abs(g.reshape(K,-1).sum(axis=1)).sum()
        atmid=(g.reshape(K,-1).sum(axis=1)*np.exp(-1j*phase(grid(K),A))).sum().real
        assert atmid<=opt+1e-12
        assert opt<=(3+2*K)/(delta*b*(A-4)/6)+1e-10
        e=delta*b*(A-2)/K
        if e<np.pi/2:assert atmid>=np.cos(e)-1e-11
        results.append((1+opt)/2)
    return np.r_[.5+un/2,results]
print('Best decision for equal intervals using y=1, two resolutions. Spin only and K=16,1024,4096,16384,65536')
for A in (5,9,16,25):
    u=trial(2**18,A)
    v=trial(2**19,A)
    assert np.max(abs(u-v))<.001
    print('%2d '%A,' '.join('%9.6f'%val for val in v))
print('Guaranteed late success with the axis at an angle to Y, numbers within 4e-13 before rounding')
for angle in (0,30,45,60,90):
    print('%2d deg   %.8f'%(angle,(1+np.cos(np.deg2rad(angle)))/2))
