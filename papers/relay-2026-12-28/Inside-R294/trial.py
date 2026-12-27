"""R294. Exact rational cutoff and a concrete high-width alternative.
Each fresh trial is full duration with probability 9/10 and half otherwise.
Count failures to advance on full trials and opposite hits on half trials.
"""
from fractions import Fraction as F
from math import comb
from decimal import Decimal,localcontext

def rates():
    # c=sqrt(4-2 sqrt(2)), c/4>.27, cos(pi/8)<.924
    assert F(1414,1000)**2<2<F(1415,1000)**2
    assert F(108,100)**2<4-2*F(1415,1000)
    assert 4-2*F(1414,1000)<F(109,100)**2
    assert (2+F(1415,1000))/4<F(924,1000)**2
    assert F(194,1000)**2<(1-F(924,1000))/2
    # Second coefficient in the lower bound is less than 9.
    assert F(1,2)+F(1,2)/F(194,1000)**2 < F(373,100)**2
    assert (F(109,100)+4+2*F(373,100))**2<2*9**2
    return F(27,100)**2/100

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
if __name__=='__main__':
    x=rates()
    print("Minimum pooled flag probability",x)
    print("Trials   largest reject count   tail          next tail      power if flag prob=.0001")
    for n in (6400,10000,20000,40000):
        k,a,b=cutoff(n,x)
        print("%6d   %4d                  %.9f   %.9f    %.7f"%(n,k,float(a),float(b),power(n,k,.0001)))

    # A run can miss the selected time by at most .001 ticks.
    # Half of B=2*pi times the timing error is bounded by 22/7000.
    # Disallow at most 1e-5 additive loss of pooled flag probability.
    y=(F(27,1000)-F(22,7000))**2-F(1,100000)
    assert y>F(559,1000000)
    k,a,b=cutoff(20000,F(559,1000000))
    print("Calibrated 20000-trial threshold",k,"tail %.9f, next %.9f"%(float(a),float(b)))
