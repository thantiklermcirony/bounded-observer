"""R343. One-pass relative phase with a correlated supply.
Run python -B depth.py PATH_TO_R341 PATH_TO_R342 with assertions enabled.
"""
import sys,math,cmath
from fractions import Fraction as R
from math import isqrt
from pathlib import Path

if not __debug__:raise RuntimeError("Assertions required")
sys.path.insert(0,str(Path(sys.argv[2]).resolve()))
from margin import bound,cert as c
S=10**9
dc=R(188280799,S)
terms=[(1,-6204620,1704797),(2,-5928668,2032663),
       (58,-2470368,-4242370),(60,145215322,30792316)]
rows=[tuple(map(R,row)) for row in c.read_csv("Bao60",["phase_rad","k_phi","k_phi_err"])]
assert len(rows)==122
v=c.split_table("witness",["trace","row","weight"])["Bao60"]
floor=bound("Bao60",60,v)
assert floor>=R(6541990,10**8)>R(1,16)
print("Order 60 coefficient at least",c.show(floor,False))
print("Depth at most 59 on 60 + 60 spins gives at most 1/16.")
print("Weight of higher-depth component at least",c.show((floor-R(1,16))/R(3,16),False))

def exact():
    total=R(0)
    charges={j for j,a,b in terms}
    assert len(charges)==len(terms)
    assert 5 not in ({0}|{2*j for j in charges})
    # Both full local strings are orthogonal to every yes vector.
    assert 5 not in charges
    for j,a,b in terms:
        assert 1<=j<=60
        q=isqrt(a*a+b*b)
        assert 0<q*q<=a*a+b*b<(q+1)**2
        total+=R(q+1,S)
    assert total<dc<1 and dc+3*total<1
    assert 1-dc-2*total>R(".4796")
    print("Both banks empty before readout. Design I above 0.4796. Design II zero.")
    print("Sum of amplitudes below",c.show(total,True))
    print("Mixture weight before the always-no sector below",c.show(dc+3*total,True))
    worst=R(0)
    for x,y,e in rows:
        z=c.rotation(x)
        p=c.iv(dc)
        for j,a,b in terms:
            h,k=c.ONE,c.ZERO
            for _ in range(j):h,k=c.times((h,k),z)
            p=c.add(p,c.add(c.scale(h,a,S),c.scale(k,b,S)))
        assert p[0]>=0 and p[1]<=c.S
        worst=max(worst,max(abs(R(v,c.S)-y) for v in p)/e)
    assert worst<R(29117,10000)
    print("Four harmonics. All 122 rows at most",c.show(worst,True),"bars.")
    print("Minimum 120 spins. At 120, minimum input depth 60.")

def sparse():
    # Low 60 bits form the signal. Higher 60 bits form the reference.
    states=[]
    pointer={5:{31:1.0}}
    base=float(dc)
    used=0.
    mask=(1<<60)-1
    for j,a,b in terms:
        sig=(1<<j)-1
        ref=sig<<60
        amplitudes={i|k:0.5 for i in [0,sig] for k in [0,ref]}
        assert len(amplitudes)==4 and sig.bit_count()==j
        direction=complex(a,b)/math.hypot(a,b)
        pointer[j]={ref:1/math.sqrt(2),sig:direction/math.sqrt(2)}
        strength=math.hypot(a,b)/S
        states.append((4*strength,amplitudes))
        used+=4*strength
        base-=strength
    states.extend([(base,{31:1.}),(1-base-used,{0:1.})])
    assert min(w for w,u in states)>0 and abs(sum(w for w,u in states)-1)<1e-14
    for x,y,e in rows:
        target=float(dc)+sum((a*math.cos(j*float(x))+b*math.sin(j*float(x)))/S for j,a,b in terms)
        for theta in (0.,.375,-1.111):
            p=0.
            for weight,amps in states:
                for vec in pointer.values():
                    overlap=sum(vec.get(i,0.).conjugate()*u*cmath.exp(1j*((i&mask).bit_count()*float(x)
                                +theta*i.bit_count())) for i,u in amps.items())
                    p+=weight*abs(overlap)**2
            assert abs(p-target)<2e-13
    print("Sparse model. 120-bit basis, three common rotations, all rows matched.")

def mean_cap():
    # A degree-60 curve has exact mean on the 122-point uniform grid.
    # A phase shift by d moves the signal unitary by <=60*abs(d).
    # No dependency on a numerical package. The extra path is for the
    # earlier harmonic verifier. Only the pi function is used here.
    from relative import pi_box
    lo,hi=pi_box()
    shift=max(abs(x-2*i*pi/122) for i,(x,y,e) in enumerate(rows) for pi in [lo,hi])
    assert shift<R(1,10**12)
    cap=sum(y+3*e for x,y,e in rows)/122+120*shift
    assert cap<R(".201920") and cap/4<floor
    print("DC upper bound",c.show(cap,True))
    print("If input and yes effect both separate by bank, top coefficient at most",c.show(cap/4,True))
    assert 4*floor-cap>R(".05975")
    print("Required excess of four times the top magnitude over DC exceeds 0.05975.")

def separately_read():
    # Each 60-spin arm has disjoint two-string spaces for the four terms.
    # Lo has weight 1 except at j=60. Hi adds j ones.
    mask=(1<<60)-1
    states=[]
    vectors=[]
    base=float(dc)
    used=0.
    labels=set()
    for i,(j,a,b) in enumerate(terms):
        lo=(1<<i) if j<60 else 0
        hi=lo | (((1<<j)-1)<<(i+1)) if j<58 else mask-1 if j==58 else mask
        assert 0<=lo<hi<=mask and hi.bit_count()-lo.bit_count()==j
        assert lo not in labels and hi not in labels
        labels.update([lo,hi])
        strength=math.hypot(a,b)/S
        direction=complex(a,b)/math.hypot(a,b)
        states.append((2*strength,{(hi,lo):1/math.sqrt(2),(lo,hi):1/math.sqrt(2)}))
        used+=2*strength
        base-=strength
        # Four phases erase both difference-one and difference-two logical
        # coherences. Same-sign outcomes are yes. The two arms share the draw.
        for phase in (1,1j,-1,-1j):
            for sign in (1,-1):
                vectors.append(({lo:1/math.sqrt(2),hi:sign*phase*direction/math.sqrt(2)},
                                {lo:1/math.sqrt(2),hi:sign*phase/math.sqrt(2)}))
    assert not {31,63} & labels
    states.extend([(base,{(31,31):1.}),(1-base-used,{(63,63):1.})])
    assert min(w for w,u in states)>0 and abs(sum(w for w,u in states)-1)<1e-14
    for x,y,e in rows:
        target=float(dc)+sum((a*math.cos(j*float(x))+b*math.sin(j*float(x)))/S for j,a,b in terms)
        for theta in (0.,.375,-1.111):
            p=0.
            for weight,amps in states:
                p+=weight*abs(amps.get((31,31),0.))**2
                for u,v in vectors:
                    overlap=sum((u.get(i,0.)*v.get(k,0.)).conjugate()*t*
                                cmath.exp(1j*(i.bit_count()*float(x)+theta*(i.bit_count()+k.bit_count())))
                                for (i,k),t in amps.items())
                    p+=weight*abs(overlap)**2/4
            assert abs(p-target)<2e-13
    print("Same polynomial. Bank-separable readout, three common rotations, all rows matched.")

if __name__=="__main__":
    mean_cap()
    exact()
    sparse()
    separately_read()
