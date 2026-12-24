"""R111 Transfer. Exact support geometry, polynomial contact controls, error bounds."""
from fractions import Fraction as F
from math import comb

if not __debug__:
    raise RuntimeError("Run Python with assertions enabled")

kappa, E0, density = F(3,2), 1000, F(1,3072000)
beta, matter = 2*kappa*E0*density, F(1,64)
assert beta == F(1,1024)
assert 3*(beta+matter)==F(51,1024)
assert sum(s*E0*density for s in (-1,1))==0
print("load from two beams", beta, "early B increment from beams + material at T=4", 3*(beta+matter))

centre = F(3,2)
gap = F("0.08")
width, packet, guard, station = map(F, ("0.01","0.005","0.006","0.005"))
freeze, last, R = F("4.98"), F("5.2"), F("1.08")
Amax = lambda t: 4+R*(t-4)

def crossing(x,a,s):
    return 1+s*(x-a)

def bounds(x,w,a,h,s):
    ends=[crossing(x+i*w,a+j*h,s) for i in (-1,1) for j in (-1,1)]
    return min(ends), max(ends)

# The detector reads after both selected packet windows. Check the whole
# receiver support and the rightmost edge of its past cone as well.
for s in (-1,1):
    a0=centre-4*s
    xr=centre+s*gap
    assert abs(a0)+guard < 6
    assert abs(xr)+station+last-4 < 3
    assert abs(xr)+station+last-1 < 6
    first,final=bounds(centre,width,a0,packet,s)
    assert (first,final)==(F("4.985"),F("5.015"))
    on,off=bounds(centre,width,a0,guard,s)
    assert (on,off)==(F("4.984"),F("5.016"))
    assert on>freeze
    arrive,depart=bounds(xr,F(0),a0,packet,s)
    assert (arrive,depart)==(F("5.075"),F("5.085"))
    assert Amax(depart)==F("5.1718")
    b0,b1=bounds(xr,station,a0,packet,s)
    assert (b0,b1)==(F("5.070"),F("5.090"))
    assert b0>off and Amax(b1)<F("5.18")
    assert gap > width+station
    print(f"direction {s:+d}: labels near {a0}, station {xr}, latest central area {Amax(depart)}")

# C^3 polynomial bump on [-1,1]. For a uniform centre crossing the area
# integral gives a phase exactly independent of offset and ray direction.
def primitive(t):
    return F(315,256)*sum(F((-1)**k*comb(4,k),2*k+1)*t**(2*k+1)
                          for k in range(5))

def cdf(t):
    return primitive(max(F(-1),min(F(1),t))) - primitive(F(-1))

assert cdf(1)==1 and cdf(-1)==0 and cdf(0)==F(1,2)
count=0
for s in (-1,1):
    a0=centre-4*s
    for i in range(-10,11):
        a=a0+packet*F(i,10)
        # Integrate the actual path via the normalized spatial primitive.
        def sent(t):
            x=a+s*(t-1)
            return s*(cdf((x-centre)/width)-cdf(-s))
        assert sent(freeze)==0 and sent(F("5.016"))==1
        assert sent(crossing(centre,a,s))==F(1,2)
        for j in range(-4,5):
            xr=centre+s*gap+station*F(j,4)
            assert sent(crossing(xr,a,s))==1
            def received(t):
                ray=xr-s*(t-1)
                return -s*(cdf((ray-a0)/packet)-cdf(s))
            assert received(F("5.070"))==0
            assert received(F("5.090"))==1
            assert received(crossing(xr,a0,s))==F(1,2)
            count+=1
print("both oriented contacts: half and full integral controls",count)

# Check angular separation; pi > 3.14 is enough.
pi_lo,pi_hi=F("3.14"),F(22,7)
lo,hi=F("1.2"),F("4.95")
assert 2*pi_lo-hi>lo and (hi+pi_hi+F(".1"))/8<F("1.1")
def cos_upper(x):
    assert 0<x<1
    return 1-x*x/2+x**4/24-x**6/720+x**8/40320

def up(x, places=16):
    return F(-((-x.numerator*10**places)//x.denominator),10**places)
for n,err,limit in [(64,F(0),F("3e-11")),(65,F("2e-5"),F("8e-9"))]:
    plus=n*(err/2)**2
    minus=cos_upper((lo-err)/2)**(2*n)
    assert max(plus,minus)<limit
    print(f"{n} spins, plus and minus error upper {float(up(plus)):.16f} {float(up(minus)):.16f}")
# Three-window version: phase budget 0.07 from meter and 0.03 in transit.
err = F(".07")+F(".03")
assert lo-err>pi_hi/3 and hi+err<5*pi_lo/3
n=128
false_plus=F(comb(n,8),400**8)
false_minus=sum(F(comb(n,k)*3**(n-k),4**n) for k in range(8))
assert max(false_plus,false_minus)<F("6e-9")
print("128 spins with 0.1 radian error upper",float(up(false_plus)),float(up(false_minus)))
print("PASS")
