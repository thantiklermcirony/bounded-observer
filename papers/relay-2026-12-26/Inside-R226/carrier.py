"""Exact trace and full scalar-operator comparison in Carrier section 7."""
from fractions import Fraction as Q

def event(x):
    # x = positive sqrt(s), in reference cosmic time. Derivatives are
    # encoded as first/sqrt(3) and second without rescaling.
    s=x*x
    y=s+1
    h=x/3                     # Hubble parameter / sqrt(3)
    dh=-y/2                   # dH/dt
    ds=-x*y                   # ds/dt / sqrt(3)
    dds=3*y*y/2+3*s*y
    r=-6*(dh+6*h*h)
    assert 9*h*h+1==y and 2*dh+9*h*h+1==0 and r==3-s
    assert ds+3*h*y==0        # comoving count conservation
    # Alternative FLRW proper time d tau = x dt, new scale factor x*a.
    dx=ds/(2*x)
    ddx=dds/(2*x)-3*ds*ds/(4*x**3)
    ht=(h+dx/x)/x
    dht=(dh+ddx/x-3*(dx/x)**2)/s-3*(h+dx/x)*dx/(x*s)
    rt=-6*(dht+6*ht*ht)
    assert s*rt==r
    # In coordinate time normalize to coefficient one on d_tt.
    # Principal spatial coefficient agrees since (x*a)^2 = s*a^2.
    drift=-dx/x+3*x*ht
    # Physical field = reading / x.
    gain_d=-dx/x
    gain_dd=6*(dx/x)**2-ddx/x
    assert drift+2*gain_d==3*h
    for m,b in [(Q(1),Q(0)), (Q(2),Q(1))]:
        zero=gain_dd+3*drift*gain_d+s*(m/3+(b+m/3-Q(1,6))*rt)
        assert zero==m+(b-Q(1,6))*r
    # Current under change of volume, unit reference mass and coupling.
    alt_density=y/x**3
    assert alt_density*(x**3/y)==1
    return s,s*rt,s*alt_density

def dot(a,b):
    return sum(x*y for x,y in zip(a,b,strict=True))

if __name__=="__main__":
    for j in range(1,129):
        event(Q(j,11))
    columns=list(zip(*(event(x) for x in (Q(1,2),Q(1),Q(2)))))
    s,w,f=columns
    weights=(-44,75,-16)
    assert dot(weights,s)==dot(weights,f)==0
    assert dot(weights,w)==45
    bound=dot(weights,w)/sum(map(abs,weights))
    assert bound==Q(1,3)
    def residual(l,c):
        return tuple(z-4*l*t+c*v for t,z,v in zip(s,w,f))
    assert residual(-Q(1,4),-Q(6,5))==(0,Q(3,5),0)
    attained=residual(-Q(1,4),-Q(4,3))
    assert attained==(-bound,bound,-bound)
    print("131 exact evaluations, two scalar operator rows and one current.")
    for t,z,v in zip(s,w,f):
        print(f"s={t}   s R_alt={z}   count factor={v}")
    print("Eliminated coefficients (-44,75,-16), weighted discrepancy 45.")
    print(f"Sharp maximum-norm lower bound {bound} with fixed columns, either sign.")

    matrix = tuple(zip(s,f,w))
    inv = [[Q(x,45) for x in row] for row in
           [(-56,75,-4),(72,-90,18),(-44,75,-16)]]
    assert [sum(map(abs,row)) for row in inv]==[3,4,3]
    for i,row in enumerate(inv):
        assert [dot(row,col) for col in (s,f,w)]==[int(i==j) for j in range(3)]
    z=(3,-4,3)
    for row in matrix:
        delta=[-Q(dot(row,z)*k,10) for k in (1,-1,1)]
        assert set(map(abs,delta))=={Q(1,10)}
        assert dot(row,z)+dot(delta,z)==0
    print("Independent absolute changes in all nine entries: exact threshold 1/10.")
