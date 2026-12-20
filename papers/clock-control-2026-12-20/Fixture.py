"""Checks for Fixture.md. Python 3.9+ standard library."""
from fractions import Fraction as Q
from itertools import product
from math import cos, sin, pi, exp

if not __debug__:
    raise SystemExit("Enable assertions.")


def frame():
    # Variables are f and the three components of l grad f.
    cases=0
    for f,x,y,z in product(map(Q,[-2,-1,0,1,2]),repeat=4):
        a,b,c,d,e=f+x-(y+z)/2, f-y/2, f-z/2, y,z
        assert [[a+(d+e)/2,d/2,e/2],[d/2,b+d/2,0],[e/2,0,c+e/2]] == [
            [f+x,y/2,z/2],[y/2,f,0],[z/2,0,f]]
        cases+=1
    print(cases,"five-direction reconstructions, both signs of every weight.")


def limits():
    # Conservative bounds on a general line of the fixture.
    q=Q(1,16)
    base=Q(16)
    gap=base-2*q
    v=Q(1,100)
    assert 2*q/gap<v
    assert ((1+v*v)*q+v*2*q)/(gap-2*v*q)<v
    g=Q(1001,1000)
    assert g*g*(1-v*v)>1
    # exp(x) <= 1/(1-x) for 0<=x<1, exp(-x)>=1-x.
    lo,hi=Q(9,10),Q(11,10)
    assert lo < 1-6*v and g/(1-6*v)<hi
    pm=q*(1+v)
    assert pm<Q(64,1000)
    assert max(hi-1,1-lo)+pm/4 < Q(1,8)
    assert lo*(base-pm)-10-pm**2/8>4 and hi*(base+pm)-10<8
    assert 4*Q(11,8)**2 < 12-Q(11,8)
    print("Subluminal speeds, pressure, programmed setting and reserve intervals verified.")


def boost():
    cases=0
    for i,j,k in product(range(-4,5),repeat=3):
        z=Q(i,1000)
        v=2*z/(1+z*z)
        gamma=(1+z*z)/(1-z*z)
        nu=1+Q(j,100)
        p=Q(k,100)
        a=nu-1+p/4
        elastic=2*(nu-1-a)**2
        b=Q(6)
        energy=10+b+elastic
        rho=energy/nu
        E=(rho+p)*gamma**2-p
        J=(rho+p)*gamma**2*v
        P=(rho+p)*gamma**2*v**2+p
        X=nu/gamma
        assert (E+P)*v==J*(1+v*v)
        assert E-v*J==rho and P-v*J==p
        assert nu*(E-v*J)-10-p*p/8==b
        assert X*J==gamma*v*(energy+p*nu)
        assert X*E==gamma*(energy+p*nu*v*v)
        assert J-v*E==p*v
        # Derivative of the kinetic Lagrangian at fixed X with respect to v.
        assert gamma*v*energy+(1/gamma)*p*X*v*gamma**3==X*J
        cases+=1
    print(cases,"exact boosts and canonical energy, momentum and flux identities.")


def exponents():
    for p in [Q(2),Q(5,2),Q(3),Q(7,2)]:
        # For degree one, the Sweep patch infimum grows as Omega^2.
        print("m",p,"powers: stream transfer",3-p,"elastic work",5-2*p,
              "energy floor",6-2*p,"variance floor",5-2*p)
    assert sum(abs(x) for x in [1,-3,3,-1])==8
    assert sum(x*x for x in [1,-3,3,-1])==20


def point_check():
    # Representative even polynomial pulse, not used as a spectral hypothesis.
    # Along the fixed centre of a transverse rod, v=0 but the length changes.
    N=65536
    eta=1/64
    norm=2
    for j in range(1,13):
        norm*=2*j/(2*j+1)
    target=norm/(4*pi)
    print("One material point, floating quadrature. Limiting work / eta^2 %.10f"%target)
    for om in (16,64,256,1024):
        acc=work=0.
        gain=eta*om**(-2.5)
        peak=0.
        for i in range(N):
            t=-1+(2*i+1)/N
            c,s=cos(om*t),sin(om*t)
            q=1-t*t
            f=q**6
            fp=-12*t*q**5
            fpp=-12*q**5+120*t*t*q**4
            fppp=360*t*q**4-960*t**3*q**3
            E=16-12*gain*f*c
            dE=-12*gain*(fp*c-om*f*s)
            p=gain*(fpp*c-2*om*fp*s-om**2*f*c)
            dp=gain*(fppp*c-3*om*fpp*s-3*om**2*fp*c+om**3*f*s)
            rate=-dE/(E+p)
            nu=exp(acc+rate/N)
            acc+=2*rate/N
            b=nu*E-10-p*p/8
            da=nu*rate+dp/4
            db=nu*(dE+E*rate)-p*dp/4
            assert abs(db+p*da)<1e-12 and 4<b<8
            peak=max(peak,abs(da))
            work+=2*abs(db)/N
        assert abs(acc)<1e-12
        print("  Omega",om,"work / eta^2 %.10f  max setting rate %.8f"%(work/eta**2,peak))
    assert abs(work/eta**2-target)<0.0001


if __name__=="__main__":
    frame()
    limits()
    boost()
    exponents()
    point_check()
