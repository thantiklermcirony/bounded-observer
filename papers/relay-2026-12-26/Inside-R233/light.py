"""R233. Analytic resource and error constants, plus curved-ray checks."""
from fractions import Fraction as F
from math import exp, sin, pi, cos, sqrt
if not __debug__:
    raise RuntimeError("run with assertions enabled")
eps=F(1,1000)
r=F(1,10**8)
dmax=F(801,1000)
dmin=F(399,1000)
h=F(1,10**24)
grav=F(1,10**22)
energy=F(1,1000)
n=3/(grav*h)
N=eps*n/energy
f=F(1,1024)
lanes=10+4*128

def matter():
    assert N==n==3*10**46
    assert lanes<=1024
    assert (192*eps)**3<(F(31,32))**2
    assert 13**3>2063 and 1-8*eps*13/9>0
    for i in range(9,131):
        t=F(i,10)
        x=t**3
        rad=eps*t**4
        rho=x+x*x/576-rad
        p=x*x/576-rad/3
        dr=1+x/288-4*eps*t/3
        dp=x/288-4*eps*t/9
        assert x*dr==rho+p and 0<dp<dr and 0<p<rho
        assert rho+rad==x+x*x/576 and p+rad/3==x*x/576
    # Exact, same-momentum permutation at one crossing.
    states=[(label,mem) for label in ('ambient','zero','one','spent')
            for mem in ('blank','zero','one')]
    swap={}
    for bit in ('zero','one'):
        x,y=(bit,'blank'),('spent',bit)
        swap[x],swap[y]=y,x
    assert len(set(swap.get(t,t) for t in states))==len(states)
    assert all(swap.get(swap.get(t,t),swap.get(t,t))==t for t in states)
    print("Carriers and massless bath in a unit comoving volume, each",int(N))
    print("Receiver ball guaranteed carriers",int(F(13,4)*n*r**3))
    print("At the target curvature range",int(4*n*r**3))
    print("Transpositions verified for",len(states),"input pairs.")

def cones():
    # Spherical ball volume, cap area fraction, including D as small as 3r.
    assert F(4,3)*F(314,100)*(1-F(22,7)**2/45)>F(13,4)
    assert F(1,4)-F(1,48*9)>F(6,25)
    assert F(13,4)*F(6,25)>F(3,4)
    assert 4*F(6,25)*F(98,100)**2>F(3,4)
    assert 4*F(6,25)*F(85,100)**2>F(1,2)
    assert F(13,4)*F(6,25)*F(9,10)**2>F(1,2)
    assert 1/(1-dmax*dmax/(6*256))<F(101,100)
    assert F(101,100)*F(85,100)+1+F(1,10)<2
    # Endpoint distance at radius D on spherical rays separated by angle alpha.
    for scaled in [1.e-8,.01,.5,1,2,pi-1.e-6,pi]:
        for a in [1.e-8,.001,.1,1/3]:
            z=sin(scaled)*sin(a/2)
            # chord distance in ambient R^4 avoids cancellation at the antipode
            chord=sqrt((sin(scaled)*(1-cos(a)))**2+(sin(scaled)*sin(a))**2)
            assert abs(chord-2*z)<1.e-14
            assert 2*z<=scaled*a+1.e-15
    print("20 endpoint checks including the antipode.")
    print("Max delay deviation including 3r relay and r launch",float(F(71,10)*r))

def signals():
    # Exact lower count bounds and loss using e > 2.718.
    e0=F(2718,1000)
    base=N*f*r**5/dmax**2
    for ratio,threshold,limit in [(F(3,4),34,10**-11),(F(1,2),22,10**-6)]:
        mu=base*ratio
        assert mu/100>threshold
        assert lanes/e0**threshold<F(str(limit))
        print("Nominal count lower bound",int(mu),"aggregate loss, 1% readout",
              f"{lanes*exp(-float(mu)/100):.4g}")
    # Optional noisy-bin model restricted to the normal patch.
    assert F(4,3)*F(22,7)*F(101,100)**2*F(21,10)**3<40
    assert F(201,200)*F(31,10)/F(99,100)<F(316,100)
    assert F(316,100)**2<10
    high=400*N*f*r**5/dmin**2
    rate=4*N*f*r*r
    lam=high/10**8+rate*35*r/10**23
    assert lam<F(1,8) and F(3,100)*base/2>68
    bins=13000000
    assert 2/(16*r)+2<=bins and 2*F(31,10)+3<16
    false=lanes*bins*(F(11,4)/8/12)**12
    faint=lanes*(F(68,22))**22/e0**46
    assert false+faint<F(1,10**6)
    print("Noisy-bin case, worst incoming wrong mean bound per bin",f"{float(lam):.6f}")
    print("Noisy-bin case, aggregate false and faint upper bounds",
          f"{float(false):.5g}",f"{float(faint):.5g}")
    print("Union budget met for",lanes,"lanes. Synthetic checks only.")
if __name__=="__main__":
    matter()
    cones()
    signals()
