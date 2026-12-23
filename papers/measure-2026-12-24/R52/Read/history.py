"""R52. Exact integer/rational checks for the two visits and a sign-only query."""
from fractions import Fraction as F
from math import comb, sqrt

if not __debug__:
    raise RuntimeError("Enable assertions")

N=128


def weights(p):
    row=[comb(N,k)*p**k*(1-p)**(N-k) for k in range(N+1)]
    assert sum(row)==1
    return row


def site(n,d,ell):
    pointer=(d*((n>=ell)+(n>=N-ell)))%5
    head=(n,d) if n in (ell,N-ell) else ()
    return pointer,head


def laws(p,ell):
    dist=weights(p)
    hist=[]
    for d in (1,-1):
        states={}
        for n,v in enumerate(dist):
            local=site(n,d,ell)
            states[local]=states.get(local,0)+v
            # Check that the local vacuum aliases no visited state, even
            # when an incoming or returning head is available for measurement.
            assert (local==(0,()))==(n<ell)
            assert local[0] in ((0,1,2) if d==1 else (0,3,4))
        hist.append(states)
    a,b=hist
    common=set(a)&set(b)
    assert common=={(0,())}
    distance=sum(abs(a.get(k,0)-b.get(k,0)) for k in set(a)|set(b))/2
    assert distance==sum(dist[ell:])
    return distance


def dynamics():
    e,r,w=F(1,50),F(1,2),10**6
    gap=2*e*r/(1+e**2)
    h=F("2.35")
    assert h**2>4+1+e**2+r
    M=F(".00295")
    assert e*r*h < M*w*gap**3
    for x,a in ((F(1),F(".04")),(F(1,4),F(".02"))):
        d=x*(1-e**2)-r
        assert d**2 > (1-2*a*a)**2*(d**2+4*e**2*x**2)
    B=F(".0521")
    assert (F(".04")+4*M)/(1-M*F(11,7))<B
    assert (F(".02")+B)**2<F(".0053")
    c,s=F(".868"),F(".998")
    assert c*c+F(".497")**2>1 and s*s+B*B<1
    assert F(".497")*s>B*c
    assert (F(".497")*s-B*c)**2>F(".2")
    assert (F(".502")+B*c)**2<F(".3")
    print("One possible break in expansion rate. Bounds on lower amplitude <0.0521 and late 1-p <0.0053 passed.")
    print("Instantaneous upper-mode S amplitude 0.497..0.502 implies p in [0.20,0.30].")


def events():
    early=weights(F(1,5))
    miss=sum(early[:10])
    leak=laws(F(3,10),60)
    assert miss==1-laws(F(1,5),10)
    late=weights(F(53,10000))  # Number of steps still missing.
    first,second=sum(late[11:]),sum(late[61:])
    delta=first+second
    assert miss<F("0.000040164") and leak<F("0.000043431")
    assert first<F("1.278e-10") and second<F("2.226e-102")
    for p in (F(1,5),F(1,4),F(3,10),1-F(53,10000)):
        for ell in (10,60):
            laws(p,ell)
    print(f"Early, first sign blank <= {float(miss):.12g}.")
    print(f"Early, second sign accessible <= {float(leak):.12g}.")
    print(f"Early, best fair-bit guess <= {float((1+leak)/2):.12g}.")
    print(f"Unqueried reference, late echo missing <= {float(first):.12g}, {float(second):.12g}.")
    # Exact proof of (sqrt(miss)+sqrt(delta))^2 < cap, no float comparisons.
    cap=F("0.00004031")
    assert cap>miss+delta and (cap-miss-delta)**2>4*miss*delta
    assert miss+(1-miss)*cap<F("0.00008048")
    angle=(sqrt(float(miss*(1-delta)))+sqrt(float(delta*(1-miss))))**2
    pair=miss+leak-miss*leak
    paircap=F(".00008381")
    assert paircap>pair+delta and (paircap-pair-delta)**2>4*pair*delta
    assert pair+(1-pair)*paircap<F(".0001675")
    assert 4*F(1,50)**2*10*119*early[9]*early[10]/N**2<F("5.33e-7")**2
    print(f"Conditional echo error bound {angle:.12g}.")
    print(f"Joint first-read and later-echo failure bound {float(miss)+(1-float(miss))*angle:.12g}.")
    print("Checking first sign and second blank together, then both echoes: failure <0.0001675.")
    print("Nonselective read: absolute change in scaled energy of queried track < 5.33e-7.")


if __name__=="__main__":
    dynamics()
    events()
