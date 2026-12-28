"""A nonzero error allowance for R329. Integer and rational arithmetic."""
from fractions import Fraction as F
from math import comb
from rational import root_hi
def tail(q):
    n=700
    return F(sum(comb(n,i)*q.numerator**i*(q.denominator-q.numerator)**(n-i)
                 for i in range(360,n+1)),q.denominator**n)
def check(j):
    r=root_hi((1-F(j,200))/2)
    Q=F(j+1,200)
    k1=abs(F(885,10000)-r/2)+F(1,5000)
    k2=F(19,10000)
    s=root_hi(Q)/2
    M2=(s+k2)**2+(s+k1)**2+(k1+k2)**2
    B=max(0,F(66,100)-r)**2/M2
    E=F(int(100000*B),100000)
    if 800*E<=34:
        screen=F(1)
    else:
        z=34/(800*E)
        screen=(1-(1-z)*E/3)**2400/z**34
    return screen*tail(Q)
risk,j=max((check(j),j) for j in range(200))
power=tail(F(55,100))*F(sum(comb(2400,i)*99**(2400-i) for i in range(35)),100**2400)
assert risk<F(293,10000) and power>F(93,100)
print("At most 34 errors in 2400 and at least 360 on in 700 half-tick trials.")
print("Largest rational risk bound %.9f at bin %d/200 to %d/200."%(risk,j,j+1))
print("1 percent integer errors and .55 on at half time. Power %.9f."%power)
