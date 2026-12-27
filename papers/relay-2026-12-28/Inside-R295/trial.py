"""R295. Rational schedule. Certified conservative bounds."""
from fractions import Fraction as F
from decimal import Decimal,localcontext
from math import comb

def cutoff(n,p):
    # The exact low tail has common denominator denom**n.
    a,b=p.numerator,p.denominator
    den=b**n
    term=(b-a)**n
    s=0
    k=0
    while 100*(s+term)<=den:
        s+=term
        term=term*(n-k)*a//((k+1)*(b-a))
        k+=1
    assert 100*s<=den<100*(s+term)
    return k-1,F(s,den),F(s+term,den)

def power(n,k,p):
    with localcontext() as ctx:
        ctx.prec=34
        p=Decimal(str(p))
        return sum(Decimal(comb(n,j))*p**j*(1-p)**(n-j) for j in range(k+1))
def floor():
    # Use the t=0 certificate and an exact bound on sqrt(2).
    a,b=F(141421356,10**8),F(141421357,10**8)
    assert a*a<2<b*b
    weights=[F(v,100) for v in (27,42,25,6)]
    assert sum(weights)==1
    c=[F(3,8)+3*b/16,F(1),(1+b)/4,3*b/16-F(1,8)]
    R=sum(y*y/w for y,w in zip(c,weights))
    low=((a-1)/4)**2/R
    print("Guaranteed flag probability before rounding %.11f"%float(low))
    p=F(1886,10**6)
    assert low>p
    return p

if __name__=="__main__":
    p=floor()
    for n in (2500,5000,10000):
        k,a,b=cutoff(n,p)
        print("n",n,"reject through",k,"tail %.9f next %.9f"%(float(a),float(b)))
    calibrated=(F(434,10000)-F(22,7000))**2-F(1,10000)
    assert F(434,10000)**2<=p and calibrated>=F(152,100000)
    k,a,b=cutoff(5000,F(152,100000))
    print("Timing and readout allowance. n 5000 reject through",k,"tail %.9f next %.9f"%(float(a),float(b)))

    for n,q in [(2500,4291),(5000,3035),(10000,2146)]:
        # q / 100000 is a strict upper confidence bound on sqrt(f)
        # after no returns for this fixed sample size.
        f=F(q,100000)**2
        assert (1-f)**n<F(1,100)
        tail=F(54983,1000000)-F(127,100)*F(q,100000)
        print("No returns at",n,"lower confidence bound on outside weight %.8f"%float(tail))
