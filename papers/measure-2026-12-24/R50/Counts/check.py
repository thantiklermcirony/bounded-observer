"""Two frozen records. Rational bounds and an integer packet replay.

No sampling of the random field. This script checks the assumed variance
envelope, cell geometry, finite word formats, timing and Gaussian tails.
"""
from fractions import Fraction as Q
from itertools import product
from math import comb, isqrt, sqrt
from random import Random

if not __debug__:
    raise RuntimeError("Enable assertions")

n = 16
alpha = Q(7,8)
sig = Q('54.90')


def atan_bounds(d):
    v = sum(Q((-1)**i, (2*i+1)*d**(2*i+1)) for i in range(12))
    return v, v+Q(1,25*d**25)


a,b = atan_bounds(5)
c,d = atan_bounds(239)
pi_lo,pi_hi = 16*a-4*d,16*b-4*c
assert Q('3.14159') < pi_lo < pi_hi < Q('3.14160')


def root_up(x):
    scale = 10**12
    r = isqrt(x.numerator*scale**2//x.denominator)
    assert Q(r,scale)**2<=x<Q(r+1,scale)**2
    return Q(r+1,scale)


def exp_lower(x,terms=200):
    assert x>=0
    term = total = Q(1)
    for j in range(1,terms+1):
        term = term*x/j
        total += term
    return total


def moment(power,order):
    return sum(Q((-1)**i*comb(order,i),power+2*i+1) for i in range(order+1))


def radial():
    mass = moment(2,3)
    assert mass==Q(16,315)
    c = 2*pi_hi**2/mass
    # Ratios to the normalization constant. The polynomial radial Laplacian
    # is -18 + 60 u^2 - 42 u^4 in unit-radius coordinates.
    coeff = (-18,60,-42)
    lap = sum(Q(x*y,2*i+2*j+3) for i,x in enumerate(coeff)
              for j,y in enumerate(coeff))
    ratios = (moment(2,6)/mass,36*moment(4,4)/mass,lap/mass)
    assert ratios==(Q(64,143),Q(864,143),Q(1440,11))
    u,v,w = [c*x for x in ratios]
    var = root_up(u*v)+4*u+(u+v/18+w/1296)/(2*Q('.32')**2)
    assert var<sig**2
    print("R^2 times aggregate standard deviation below 54.90 (envelope %.8f)." %
          sqrt(float(var)))


def cells():
    # Keep exactly the lattice tents whose open cube intersects the open ball.
    sites = [j for j in product(range(-n,n+1),repeat=3)
             if sum(max(0,abs(i)-1)**2 for i in j)<n*n]
    count=len(sites)
    assert count==22209
    assert max(alpha**2*sum(i*i for i in j) for j in sites)<n*n
    # The one-dimensional bump derivative bounds use exp(1/2)<5/3.
    # Tail after its linear term, from term two with ratio <=1/6.
    assert 1+Q(1,2)+Q(1,8)/(1-Q(1,6))<Q(5,3)
    # Normalized cube volume times the squared maximum of the radial test.
    u = 315**2*pi_hi/(64*n**3)
    d1 = 6+5*root_up(Q(3))*n
    d2 = 18+60*root_up(Q(3))*n+240*n*n
    var = u*(d1+4+(1+d1*d1/18+d2*d2/1296)/(2*Q('.32')**2))
    assert var<4300**2
    assert 2**16-1-1200 > 14*4300
    overflow=4*count/exp_lower(Q(98))
    assert overflow<Q(3,10**38)
    print("%d cells. R^2 times local standard deviation below 4300 (envelope %.5f)." %
          (count,sqrt(float(var))))
    print("Overflow over both records below 3e-38.")
    distance = root_up(1+alpha/(1-alpha)*Q(3,n*n))/2
    depth = (count-1).bit_length()
    assert depth==15
    assert Q(2*37,12500) < Q('.006')
    assert (depth+1)*Q('.0005')==Q('.008')
    deadline = Q('2.6')+distance+Q('.006')+Q('.006')+Q('.008')
    assert deadline<Q('3.14011')<pi_lo
    print("Longest route <= %.9f. Finish before 3.14011, earlier than pi." % float(distance))
    return count,overflow


def bound(count,overflow,power):
    # Inputs and outputs below are in scaled units R^2 X.
    err=Q(count,2**power)
    t,safety = {13:(Q('5.96'),Q('2.61e-9')),20:(Q('6.01'),Q('1.92e-9'))}[power]
    assert 2*err<10 and (330-err)/sig>t
    assert 2*pi_lo>Q('2.5')**2
    both=2/(Q('2.5')*t*exp_lower(t*t/2))+overflow
    assert both<safety
    bits=power+17
    assert count*(2**(bits-1)-1)<2**51
    print("%d bits per cell and slot, %d bits total, both absolute errors sum <= %.9f / R^2." %
          (bits,2*count*bits,float(2*err)))
    print("Either sign wrong, tie or overflow below %.4g."%float(safety))


def encode(x8,gain8,word):
    # Inputs in eighths of a code step. Gain error <= half one step.
    assert abs(gain8)<=4
    q=(x8+gain8+4)//8
    half=1<<(word-1)
    return q+half if abs(q)<half else 0


def reduce_words(packets,word):
    mask=(1<<word)-1
    half=1<<(word-1)
    pairs=[]
    for packed in packets:
        a,b=packed>>word,packed&mask
        assert 0<=a<=mask
        if a==0 or b==0:
            return None
        pairs.append((a-half,b-half))
    while len(pairs)>1:
        if len(pairs)%2:
            pairs.append((0,0))
        pairs=[(a+c,b+d) for (a,b),(c,d) in zip(pairs[::2],pairs[1::2])]
        assert all(max(abs(a),abs(b))<2**51 for a,b in pairs)
    return pairs[0]


def packet_test(count,power):
    # Artificial test vectors, including near-range cancellation and saturation.
    # These are checks of data handling, not samples of a Gaussian state.
    word=power+17
    half=1<<(word-1)
    assert encode(0,0,word)==half
    for sign in (-1,1):
        assert encode(sign*8*(half-1),0,word)==half+sign*(half-1)
        assert encode(sign*8*half,0,word)==0
    for fraction in range(-16,17):
        for gain in range(-4,5):
            code=encode(fraction,gain,word)
            assert abs((code-half)*8-fraction)<=8
    rng=Random(50+power)
    packets=[]
    totals=[0,0]
    for i in range(count):
        if i==count-1:
            vals=[331*8*(1<<power),-331*8*(1<<power)]
        elif i%2==0:
            vals=[rng.randrange(-8*half+16,8*half-16) for _ in range(2)]
        else:
            vals=[-r for r in vals]
        cs=[encode(v,rng.randrange(-4,5),word) for v in vals]
        assert all(cs)
        packets.append((cs[0]<<word)|cs[1])
        totals=[s+v for s,v in zip(totals,vals)]
    out=reduce_words(packets,word)
    assert out[0]>0>out[1]
    assert max(abs(8*v-t) for v,t in zip(out,totals))<=8*count
    packets[-1]&=(1<<word)-1
    assert reduce_words(packets,word) is None
    # Fully coherent rounding bias hits the certified worst case.
    a=encode(0,4,word)
    assert reduce_words([(a<<word)|a]*count,word)==(count,count)
    print("Both %d-bit streams, exact addition, range edges, tied rounding and overflow flag passed."%word)


if __name__=='__main__':
    radial()
    M,risk=cells()
    for bits in (13,20):
        bound(M,risk,bits)
        packet_test(M,bits)
