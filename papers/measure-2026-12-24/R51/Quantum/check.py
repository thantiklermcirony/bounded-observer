"""Exact constants and numerical examples for the capture restrictions.
Run with Python 3 and assertions enabled. Only the standard library is used.
"""
from fractions import Fraction as F
from math import sin, sqrt, pi, fsum, factorial
from itertools import product
if not __debug__:
    raise RuntimeError('Enable assertions')


def S(x):
    return x**3*(10-15*x+6*x*x)


def finite_tests():
    # Uniform switch q=1/(1+g^2), g=S on [0,1].
    lo=F(2,5)
    minimum=2*S(lo)*30*(lo*(1-lo))**2
    assert minimum*(1-F(1,50))>1
    print("Single frequency k=1, mixed derivative lower bound > 1 on [0.4,0.6].")
    # H_(m-1)-1+1/m, pi <22/7. Integer lower bounds by dyadic block.
    for m in (16,64,1024,65536):
        h=fsum(1/j for j in range(1,m))
        print(f"m={m:5d}  average E variance lower bound {(h-1+1/m)/pi:.8f}")
    # Exact checks of real canonical brackets during the conservative switch.
    # Input ordering (x,y,z,w) with unit canonical commutators [x,y]=[z,w]=i.
    J=[[0,1,0,0],[-1,0,0,0],[0,0,0,1],[0,0,-1,0]]
    for k,g,dg in product((1,3,17),(F(0),F(1,3),F(1)),(0,F(3,5),2)):
        Q=1/(1+g*g)
        a=Q*dg/k
        # Suppress a common sqrt(Q). Complete (X,Y) by a commuting pair.
        rows=[[1,0,g,0],[0,1,F(dg,k),g],[-g,0,1,0],[a,-g,a*g,1]]
        for i,u in enumerate(rows):
            for j,v in enumerate(rows):
                bracket=sum(u[p]*v[q]*J[p][q] for p in range(4) for q in range(4))
                assert Q*bracket==J[i][j]
        varX,varY=[Q*sum(x*x for x in v)/2 for v in rows[:2]]
        assert varX==F(1,2) and (varX+varY-1)*k/2==Q*dg**2/(4*k)
        if dg==0:
            assert Q*g**2==1-Q
    print("27 exact symplectic completions and transient energies checked.")
    # The classical impulse response differs from that of a local Ohm law.
    t,s,k=.5,1.,1
    target=(1+S(t)**2)*sin(k*(s-t))/k
    obtained=(1+S(t)*S(s))*sin(k*(s-t))/k
    assert abs(obtained/target-1.2)<1e-14
    print("Impulse at .5, read at 1, k=1. Ohm %.9f, conservative %.9f"%(target,obtained))


def poly_product(a,b):
    out=[0]*(len(a)+len(b)-1)
    for i,x in enumerate(a):
        for j,y in enumerate(b):
            out[i+j]+=x*y
    return out


def integral(a):
    return sum(F(x,i+1) for i,x in enumerate(a))


def energy():
    p=[0,0,0,10,-15,6]
    p1=[i*x for i,x in enumerate(p)][1:]
    W=1+integral(poly_product(p,p))
    assert W==F(643,462)
    d2=poly_product(p1,p1)
    assert integral(d2)==F(10,7)
    # Monotone alternating geometric sums for 1/(1+g^2) on 0<=g<=1.
    # 24/25 terms give a lower/upper enclosure by exact integration.
    lower=upper=F(0)
    for i in range(25):
        upper+=(-1)**i*integral(d2)
        if i==23:
            lower=upper
        d2=poly_product(d2,poly_product(p,p))
    assert 1/W < lower < upper < F(10,7)
    print("Quintic unit-time ramp. Integral 1/Q =", W)
    print("Exact 4k times integrated cost lower bound =",1/W)
    print("Conservative 4k times cost in (%.8f,%.8f) by rational enclosure"
          %(float(lower)-1e-8,float(upper)+1e-8))
    print("Spherical cutoff. Integrated one-field lower bound for two transverse modes.")
    for L in (4,8,16,32,64):
        # First octant with multiplicities. The two signs of n account for
        # sine and cosine real modes. The factor two below counts polarizations.
        def terms():
            for x in range(L+1):
                for y in range(L+1):
                    for z in range(L+1):
                        k2=x*x+y*y+z*z
                        if 0<k2<=L*L:
                            yield 2**((x>0)+(y>0)+(z>0))/sqrt(k2)
        val=2*fsum(terms())/(4*float(W))
        print("L %2d  cost %13.6f  cost/L^2 %.7f"%(L,val,val/(L*L)))
    print("Asymptotic lower coefficient pi/W %.7f"%(pi/float(W)))


def records():
    # p1=30x^2(1-x)^2, gate=16x^2(1-x)^2. Weighted mean sign gains.
    assert F(16,30)*F(3,5)==F(8,25)
    assert 1-F(3,10)*F('2.01')/20>F('.96')
    assert 1200*F('.96')/3==384
    assert 1200*F(1,2)/F('1.26')>476
    # sum of squares of variation bounds in one slot
    for a,b in [(F(1),F(3,4)),(F(3,4),F(1,2))]:
        assert 4*a+4*(1-b)==5
    assert F('3.14')/2>1+F(1,4)
    assert (384-F('5.423'))/F('54.90')>F('6.8')
    x=F('6.8')**2/2
    assert 2/sum(x**i/factorial(i) for i in range(80))+F('3e-38')<F('2e-10')
    print("Two-slot scaled means >=384 and >476. Conditional union error <2e-10.")
    print("Squared norm bound per momentum = 5. Two momenta give energy coefficient 5.")
    # Timing example separate from the quintic g ramp above.
    def Q(s):
        return 1-sum(S(max(0,min(1,(s-a)/.3))) for a in (0,2.3))/4
    for start in (0,2.3):
        m=10000
        xs=[(j+.5)/m for j in range(m)]
        val=fsum(30*x*x*(1-x)**2*sqrt(1-Q(start+.3*x)) for x in xs)/m
        assert abs(val-(1 if start==0 else sqrt(8)-1)/3)<1e-10
        print("Weighted capture amplitude before scale factor at %.1f: %.9f"%(start,val))


if __name__=='__main__':
    finite_tests()
    energy()
    records()
