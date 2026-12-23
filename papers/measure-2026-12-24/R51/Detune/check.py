"""R51 detuning. Run python -B check.py with NumPy, no plotting or files.
Local characteristic cones use exact shifts, a split source and no angular
interpolation. The finite list of checks is independent of the proofs.
"""
from fractions import Fraction as R
from math import exp, log, pi, sqrt
import numpy as np

if not __debug__:
    raise RuntimeError("Enable assertions.")

a,b=0.45,0.65
H=log(2)


def geometry():
    # Rational inclusions, using 3.14 < pi < 3.15.
    lo,hi,rad=R('2.3'),R('2.6'),R('0.1')
    start,stop=R('.45'),R('.65')
    plo,phi=lo-rad-2*(stop-start),hi+rad
    qlo,qhi=-rad-hi+2*start+2*R('3.14'),rad-lo+2*stop+2*R('3.15')
    assert R('1.80')<=plo<=phi<=R('3.10')
    assert R('4.44')<=qlo<=qhi<=R('5.74')
    print("Initial phase enclosures for the whole late tube:")
    print("  p: [%.2f, %.2f]   q (mod 2pi): [%.2f, %.2f]"%(plo,phi,qlo,qhi))
    print("Guaranteed full-aperture signed gain at M=log(2): %.6f"%
          (1200*(sqrt(2)-1)/1.26))
    print("Guaranteed late-tube signed gain at H=log(2): %.6f"%(600/1.26))


def S(x):
    return x*x*x*(10+x*(-15+6*x))


def profile(x,d,e):
    """Complex E_y+i E_z normalized by V. Periodic R50 pulse convention."""
    t=(np.asarray(x)+.51)%(2*pi)-.51
    P=np.full(t.shape,complex(np.nan,np.nan))
    for j,(left,sign) in enumerate(zip((-.51,1.79,3.11,4.43),(d,e,-e,-d))):
        mask=(left<=t)&(t<left+1.32)
        v=t[mask]-left
        theta=pi/2*(S(np.clip(v/.01,0,1))+S(np.clip((v-1.31)/.01,0,1)))
        P[mask]=sign*np.sin(theta)+1j*((-1)**j)*np.cos(theta)
    for l,r,pole in ((.81,1.79,-1),(5.75,2*pi-.51,1)):
        mask=(l<=t)&(t<r)
        w=2*(t[mask]-l)/(r-l)
        angle=pi*S(w%1)
        P[mask]=pole*np.where(w<1,1,-1)*(np.sin(angle)+1j*np.cos(angle))
    assert np.all(np.isfinite(P))
    return P


def F(s,zero=False):
    """Integral of f. The echo control first rises to H/2 then falls to 0."""
    u=max(0.,min(1.,(s-a)/(b-a)))
    return H/2*S(2*min(u,1-u)) if zero else H*S(u)


def cone(s,x,d,e,n,zero=False):
    """Strang splitting on two backwards cones from a single event.
    Source-only evolution is exact in the factor exp(-integral f)."""
    if s<=a:
        return complex(profile(np.array([x+s]),d,e)[0]),0j
    stop=min(b,s)
    L=stop-a
    # After stop we translate on the two characteristics exactly.
    centers=np.array([x+s-stop,x-s+stop])[:,None]
    u=profile(centers+np.linspace(-L,L,n+1)[None,:]+a,d,e)
    v=np.zeros_like(u)
    # Merge the two adjacent source half-steps into one exact subflow.
    prev=F(a,zero)
    for j in range(n+1):
        now=F(a+L*min(1.,(j+.5)/n),zero)
        mix=.5*(exp(prev-now)-1)*(u+v)
        u=u+mix
        v=v+mix
        if j<n:
            u=u[:,1:]
            v=v[:,:-1]
        prev=now
    return u[0,0],v[1,0]


def test_pulses():
    # Point sampling checks shape and period. Mean-zero also follows by symmetry.
    t=2*pi*np.arange(1<<16)/(1<<16)
    for d in (-1,1):
        for e in (-1,1):
            y=profile(t,d,e)
            assert np.max(abs(abs(y)-1))<1e-13 and abs(y.mean())<1e-8
    assert np.max(abs(profile(t,1,1)-profile(t+2*pi,1,1)))<1e-10
    early=np.linspace(-.8,.8,2001)
    assert np.max(abs(profile(early,1,1)-profile(early,1,-1)))<1e-13
    print("R50 periodic pulses, unit norm, sampled mean and early support passed.")
    print("Late center s=2.45, x=0, single coded beam. H=log(2).")
    print("d   e      E_y     h_y       u    T0x    Tzz-Tyy    |E|^2")
    for d in (1,-1):
        for e in (1,-1):
            p,q=cone(2.45,0,d,e,64)
            E=p+q
            h=p-q
            assert abs(p-.75*e)<1e-13 and abs(q-.25*d)<1e-13
            rho=(abs(E)**2+abs(h)**2)/2
            flux=(E*h.conjugate()).real
            stress=E.real**2-E.imag**2+h.imag**2-h.real**2
            assert abs(rho-.625)<1e-13 and abs(flux-.5)<1e-13
            assert abs(stress-.75*d*e)<1e-13
            print("%+d %+d   %6.2f  %6.2f   %.3f   %.2f     %+.2f      %.2f"%
                  (d,e,E.real,h.real,rho,flux,stress,abs(E)**2))
    for s in (2.3,2.45,2.6):
        for x in (-.1,0,.1):
            for zero in (False,True):
                J=0. if zero else H
                p,q=cone(s,x,1,-1,64,zero)
                assert abs(p+.5*(1+exp(-J)))<1e-12 and abs(q-.5*(1-exp(-J)))<1e-12
    print("Late tube and zero-integral echo checks passed.")


def ramp():
    # At this event p still sees the ramp and q mixes its earlier phases.
    # The zero-integral pulse is active. Compare its two e choices.
    s=a+.05
    x=1.795-s
    print("Zero-integral control, in-pulse event s=0.5, x=1.295.")
    print("steps  normalized difference T_yz(+)-T_yz(-)    adjacent change")
    prev=None
    for n in (32,64,128,256,512,1024):
        stress=[]
        for e in (1,-1):
            p,q=cone(s,x,1,e,n,True)
            E=p+q
            h=p-q
            stress.append(h.real*h.imag-E.real*E.imag)
        delta=stress[0]-stress[1]
        if prev is None:
            print("%5d     %+.10f                           --"%(n,delta))
        else:
            err=abs(delta-prev)
            print("%5d     %+.10f                           %.3e"%(n,delta,err))
        prev=delta
    assert abs(delta)>1e-3 and err<1e-5


if __name__=="__main__":
    geometry()
    test_pulses()
    ramp()
