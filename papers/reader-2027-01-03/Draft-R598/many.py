"""Rational checks for the Dicke-sector recovery. No reliance on fitted data."""
import math
from pathlib import Path
from fractions import Fraction as Q
import sys
sys.dont_write_bytecode = True
here = Path(__file__).resolve().parent
if here.name.startswith("R598-"):
    base = here.parents[1] / "outputs"
else:
    base = here.parent
sys.path.insert(0, str(base / "Draft-R595"))
from spectrum import HIGH, NODES, witness

def up(x):
    assert x >= 0
    r = (math.isqrt(int(x*10**36))+1)*Q(1,10**18)
    assert r*r >= x
    return r

def upper_string(x, digits):
    # Directed rounding in displayed bounds as well as internal arithmetic.
    p = 10**digits
    m = math.ceil(x*p)
    assert x<=Q(m,p)
    return str(m//p)+"."+str(m%p).zfill(digits)

def motif():
    A, B = (6626,1220,6626,0), (6622,1229,6622,0)
    assert all(x in NODES for x in A+B)
    assert tuple(b-a for a,b in zip(A,B)) == (-4,9,-4,0)
    for a, x in enumerate((A,B)):
        for b,y in enumerate((B,A)):
            assert sum(x)-sum(y)==a+b-1
    nodes, p = witness()
    assert all(x==HIGH*i/10000 for x,i in zip(nodes,NODES))
    moment = sum(w*i*i for i,w in zip(NODES,p))
    assert moment < 20200000
    h = HIGH/3200000
    print("Unit block verified. Nominal E[n^2] %.10f"%moment)
    return h, moment

def bounds(name,dense,a,b,D,q,small,large,moment):
    # b is twice the operator bound on B. All data are rational.
    assert a >= D >= 0 and 0 <= b < Q('.01') and 0 <= q <= Q('.001')
    if dense:
        assert not q
    for m,low,d in [(250000,Q('.45'),small),(10**8,Q('.499'),large)]:
        assert (Q(1,2)-low)*m>=10002
        assert Q(1,m-1)<Q('.001')
        assert Q(m-1,m-2)<2
        # Moment and normalized shift bounds for fixed-size populations.
        f=1 if dense else 2
        total=Q(f,2)
        assert total**2+Q(2,4)<=f*f
        step=4 if dense else 7
        assert (total+f+b/2)<=Q('.45')*step
        assert (1-low)/low < Q('1.5')**2
        a0=(1-D)*(1-f*f*b*b/2)*(1-q*q/2)
        assert a0>0
        vg=2*a
        if dense:
            vg=2*(up(D*(1-low+Q('.001')))+b*up(a))**2 + 2*a*D
        vs=((7+2*f)*b + 2*q + 4*b*b)**2/2
        bias=(step*b*20001/2)**2/m
        d2=4*((vg+vs)/low + bias)/a0**2
        assert d2<d*d,(name,d2,d)
        print("%s M >= %d adjacent coefficient <= %s < %.3f"%(name,m,upper_string(up(d2),9),d))
        print("  failure times M at quoted d, extreme <= %.2f, nominal < %.2f"%
              (10**8*d*d,20200000*d*d))
        if dense:
            # R597 nonlinear homogeneous residual, separate from spatial model.
            N=10**13
            v=moment*(HIGH/3200000)**2
            fourth=(HIGH/320)**4
            extra = up(2*v*504/N+fourth*Q(51041,N)**2)+Q('4.2')*up(Q(1,N))
            err=(d*up(4*moment/N)+extra+Q('3e-12'))**2
            print("  nominal N=10^13 at quoted d, combined error upper",upper_string(err,18))
            if m>=10**8 and name=="dense":
                assert err<Q('5.6e-7')

def main():
    h,moment=motif()
    a,b,D=map(Q,(".033",".0016",".0075"))
    # No alias below q=125. Up to 28002*r positive selected frequencies.
    f=h*h/4*(1+4*(2*Q(22,7)*32/1000)**2)**2
    assert f*3200000000<a and f*77000000<b/2
    assert 2*28002*a/250000<D
    bounds("dense",True,a,b,D,Q(0),Q(".39"),Q(".26"),moment)
    bounds("sparse",False,a,b,D,Q(".001"),Q(".90"),Q(".74"),moment)
    # Smaller independent input caps, stated conditionally.
    a,b,D=map(Q,(".00142",".000237",".000069"))
    f=h*h/4*(1+4*(2*Q(22,7)*12/1000)**2)**2
    assert f*180000000<a and f*15000000<b/2
    assert 2*6001*a/250000<D
    bounds("dense-6-12",True,a,b,D,Q(0),Q(".047"),Q(".025"),moment)

if __name__=="__main__":
    main()
