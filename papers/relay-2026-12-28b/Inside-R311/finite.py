"""Sharp four-reading bounds. Every comparison is rational."""
from fractions import Fraction as F
from itertools import product
from math import prod

if not __debug__:
    raise RuntimeError("Enable assertions")
x,y,z=F(1),F(2),F(3)


def readings(nu,intercept,slope):
    # slope is twice the total derivative at zero.
    rho={s:w*s*(s+x)*(s+y)*(s+z) for s,w in nu.items()}
    b=(slope-sum(w/s**2 for s,w in rho.items()))/2
    return tuple(intercept+b*t+t*sum(w/(s*(s+t)) for s,w in rho.items())/2
                 for t in (F(0),x,y,z))


def infer(obs,l=None,u=None):
    dx,dy,dz=[(t-obs[0])/k for k,t in zip((x,y,z),obs[1:])]
    cxy=2*(dx-dy)/(y-x)
    cxz=2*(dx-dz)/(z-x)
    m0=(cxy-cxz)/(z-y)
    m1=cxy-z*m0
    assert m0>=0
    if m0==0:
        assert m1==0
        return 2*dx,2*dx
    r=m1/m0
    assert r>0 and (u is None or r<=u) and (l is None or r>=l)
    base=2*dx+x*(m1+(y+z)*m0)
    lo=base+x*y*z*m0/r
    hi=None
    if u==r or l==r:
        hi=lo
    elif l is not None and u is not None:
        hi=base+x*y*z*m0*(l+u-r)/(l*u)
    return lo,hi


def atom_pair(inv):
    # Two atoms with mean 2 and inverse moment inv >= 1/2.
    r=F(2)
    assert inv>=1/r
    if inv==1/r:return {r:F(1)}
    upper=F(3)
    lower=(upper-r)/(inv*upper-1)
    w=(upper-r)/(upper-lower)
    assert 0<lower<r and 0<w<1
    return {lower:w,upper:1-w}


def example():
    nu={F(1):F(1,2),F(3):F(1,2)}
    sig=readings(nu,F(0),F(-6))
    sh=readings(nu,F(0),F(2))
    for name,obs in [('conformal',sig),('shear',sh)]:
        print(name,*(str(v) for v in obs))
        print('No lower gap. Lower G',infer(obs)[0],'Upper G',infer(obs)[1])
        print('Support [1,3]. G',*(str(v) for v in infer(obs,F(1),F(3))))
    assert infer(sig)==(-7,None) and infer(sh)==(1,None)
    assert infer(sig,F(1),F(3))==(-7,-6)
    assert infer(sh,F(1),F(3))==(1,2)
    for i in range(401):
        B=1+F(i,300)
        for obs,G,base in ((sig,-3*B,-7),(sh,B,1)):
            w=atom_pair(F(1,2)+(G-base)/6)
            assert readings(w,F(0),G)==obs
    print("401 exact coefficients from 1 to 7/3 reproduce the same eight numbers.")
    coeff=[F(-17,3),F(27,2),F(-12),F(25,6)]
    assert sum(coeff)==0
    for obs in (sh,sig):
        for errors in product((-1,1),repeat=4):
            trial=[v+F(e,100) for v,e in zip(obs,errors)]
            low=sum(c*v for c,v in zip(coeff,trial))
            assert low>=infer(obs)[0]-F(106,300)
    print('Fixed tangent, sum of absolute coefficients',sum(map(abs,coeff)))
    print('Errors <= 0.01 per reading. Outer B interval',1-F(106,300),(7+F(106,300))/3)
    assert infer(readings({},F(3),F(-2)))==(-2,-2)
    assert infer(readings({F(3):F(42)},F(7),F(5)),None,F(3))==(5,5)
    for s,t,a in product(range(1,8),range(1,8),range(1,7)):
        mu={F(s):F(a,7)}
        mu[F(t)]=mu.get(F(t),0)+1-F(a,7)
        G=F(2*s-t,a)
        lower,upper=infer(readings(mu,F(5),G),F(1),F(7))
        assert lower<=G<=upper
        assert (lower==G)==(s==t)
    print('294 further rational two-atom checks and both degenerate cases passed.')
    for t in [F(0),x,y,z]:
        assert t*prod(1-t/k for k in (x,y,z))==0


if __name__=='__main__':
    example()
