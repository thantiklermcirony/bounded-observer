"""Exact integer examples of calibration by one cycle. No assumed data files."""
from fractions import Fraction as F
from itertools import product


def labels(ranks):
    return [a for a,n in enumerate(ranks) for _ in range(n)]


def calibrate(ranks):
    a=labels(ranks)
    d=len(a)
    for i,j in product(range(d),repeat=2):
        for b,n in enumerate(ranks):
            q=sum(i==j and a[(i+k)%d]==b for k in range(d))
            assert F(q,d)==F(n,d)*(i==j)
    return d*d*len(ranks)


def blocks(ranks,step):
    a=labels(ranks)
    d=len(a)
    expected=[F(n,d) for n in ranks]
    # A step of 2 can preserve separate even and odd populations.
    hist=[[F(sum(a[(i+step*k)%d]==b for k in range(d)),d)
           for b in range(len(ranks))] for i in range(d)]
    return max(abs(x-y) for row in hist for x,y in zip(row,expected))


if __name__=="__main__":
    if not __debug__:
        raise RuntimeError("require assertions")
    count=0
    for ranks in product(range(1,5),repeat=4):
        count+=calibrate(ranks)
        assert blocks(ranks,1)==0
    print("256 four-label tables. Matrix entries checked:",count)
    for ranks in ((2,2,2,2),(1,3,3,1)):
        one=blocks(ranks,1)
        two=blocks(ranks,2)
        kernel=max((F(n,sum(ranks)) for n in ranks if n<max(ranks)),default=0)
        print(ranks,"cycle errors",one,two,"one-wait lower bound",kernel)
        assert (one,two,kernel)==((0,0,0) if ranks[0]==2 else (0,F(1,8),F(1,8)))
