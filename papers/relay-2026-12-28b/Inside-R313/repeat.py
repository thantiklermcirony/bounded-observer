"""R313. One reusable block. Python 3, integers and fractions only.

The listed designs were selected numerically. All checks here use exact
rational bounds. No search claim is made for the short prefix designs.
"""
from fractions import Fraction as F

if not __debug__:
    raise RuntimeError("Enable assertions")

A = F(1489,27000)
WEIGHTS = [1+j*A for j in range(9)]


def chance(q,j):
    return q/(q+WEIGHTS[j])


def prefix(q_left,q_right,eps,m,v):
    """Test weighted column dominance. Row 4 is the certain event."""
    assert len(v)==9 and len(m)==8 and all(d>0 and d%4==0 for d in m)
    worst = F(0)
    for j in range(9):
        odds = []
        for r,steps in enumerate(m):
            left = r<4
            def prob(label):
                return chance(q_left,label) if left else 1-chance(q_right,label)
            lo = prob(r if left else r+1) - eps
            hi = prob(r+1 if left else r) + eps
            assert 0 < eps+eps < 1 or eps == 0
            assert lo > hi > 0 and eps < prob(j) < 1-eps
            # Bound adjacent weighted amplitude ratios toward each endpoint.
            if left == (r<j):
                ratio = (prob(j)+eps)**2/(lo*hi)
            else:
                ratio = lo*hi/(prob(j)-eps)**2
            odds.append(ratio**(steps//4))
        total = F(0)
        for side in (-1,1):
            rel = F(1)
            for i in range(j+side,9 if side==1 else -1,side):
                rel *= odds[min(i,i-side)]
                total += rel*F(v[i],v[j])
        worst = max(worst,total)
    assert worst < 1
    upper = -(-worst*10**7//1)
    print("q",q_left,q_right,"error",eps,"horizon",max(sum(m[:4]),sum(m[4:])),
          "largest off-diagonal sum at most",str(upper)+"/10000000")


def binomial_interval(n,p,k):
    """Bounds for Pr[Y<k]. Sum integer enclosures relative to the mode."""
    a,b = p.numerator,p.denominator-p.numerator
    assert a>0 and b>0 and 0<k<=n
    mode = (n+1)*a//(a+b)
    unit = 10**26
    den_lo = den_hi = unit
    num_lo = num_hi = unit if mode<k else 0
    for sign in (-1,1):
        lo = hi = unit
        for i in range(mode+sign,n+1 if sign==1 else -1,sign):
            if sign==1:
                top,bot = (n-i+1)*a, i*b
            else:
                top,bot = (i+1)*b, (n-i)*a
            assert top<=bot
            lo = lo*top//bot
            hi = (hi*top+bot-1)//bot
            den_lo += lo
            den_hi += hi
            if i<k:
                num_lo += lo
                num_hi += hi
            if hi==1:
                # All remaining weights on this side are at most one unit.
                rest = n-i if sign==1 else i
                den_hi += rest
                num_hi += rest
                break
    return F(num_lo,den_hi),F(num_hi,den_lo)


def count(n,eps,thresholds):
    q = F(5,4)
    assert len(thresholds)==8 and all(x>y for x,y in zip(thresholds,thresholds[1:]))
    lo=hi=F(0)
    for j,k in enumerate(thresholds):
        p,r = chance(q,j)-eps,chance(q,j+1)+eps
        assert 0<r<p<1
        if not eps:
            # Adjacent likelihood ratio is increasing. Check its exact crossing.
            f,g = p/r,(1-p)/(1-r)
            u = f.numerator**k * g.numerator**(n-k)
            v = f.denominator**k * g.denominator**(n-k)
            assert u>=v and u*f.denominator*g.numerator <= v*f.numerator*g.denominator
        al,ah = binomial_interval(n,p,k)
        bl,bh = binomial_interval(n,r,k)
        lo += al+1-bh
        hi += ah+1-bl
    scale=10**9
    print("horizon",n,"error",eps,"sum of bounding tails, units 1e-9",
          (lo*scale)//1, -((-hi*scale)//1))
    return lo,hi


def main():
    x=F(1,4)
    assert A == ((1-x)**-3+(1+x)**-3-2)/16
    assert chance(F(1,16),0)**272 < F(1,10**330)
    prefix(F(1,16),F(16),F(0),[36,68,68,100,60,80,88,44],
           [29029,41717,47614,53240,73951,91181,100000,97379,72261])
    prefix(F(1),F(1),F(0),[64,120,124,252,100,176,188,100],
           [19997,28060,30367,32950,67635,90141,100000,96880,71572])
    prefix(F(3,8),F(5),F(1,1000),[52,104,108,160,92,124,136,76],
           [35469,50142,54324,56775,76638,93964,100000,94907,67558])
    prefix(F(1),F(2),F(1,250),[152,288,328,1004,272,520,632,348],
           [8287,12432,14018,15314,55264,81668,91715,100000,73596])
    assert count(18567,F(0),[10192,9951,9721,9502,9292,9091,8899,8715])[0]>1
    assert count(18568,F(0),[10193,9952,9722,9502,9292,9092,8899,8715])[1]<1
    assert count(27656,F(1,1000),[15181,14822,14480,14153,13840,13541,13255,12980])[1]<1
    cuts=[65870,64312,62827,61408,60052,58754,57512,56321]
    tail=count(120000,F(1,1000),cuts)[1]
    assert tail/9<F(207,100000)
    # Independent uniform challenges. At most one failure in 57.
    accept=lambda p: p**57+57*(1-p)*p**56
    assert accept(F(8,9)) < F(987,100000)
    assert 1-accept(1-F(207,100000)) < F(64,10000)
    print("57 fresh trials, 56 correct required. False pass below 0.00987, miss below 0.0064.")


if __name__=="__main__":
    main()
