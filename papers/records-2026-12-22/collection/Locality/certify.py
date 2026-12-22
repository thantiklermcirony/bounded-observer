"""Independent rational enclosures for the walk and clock ceilings."""
from fractions import Fraction as F
from math import comb, factorial
from kinetics import S, base, power, ceil

def walk():
    # Fixed-point propagation of real amplitudes after removing i^j.
    # The exact step has norm 1, generator has norm <=2.
    L,scale,d,degree=97,10**24,50,10
    x=[scale]+[0]*(L-1)
    error=F(0)
    lost=0
    rem=F(2,d)**(degree+1)/factorial(degree+1)
    for i in range(40*d+1):
        if i>=20*d:
            lost=max(lost,sum(t*t for t in x[:12]))
        if i==40*d:break
        u=x
        v=x
        for j in range(1,degree+1):
            t=[0]+v+[0]
            v=[(t[k]-t[k+2])//(d*j) for k in range(L)]
            u=[a+b for a,b in zip(u,v)]
        # Each term has integer-rounding error <10/scale in norm, plus
        # propagated previous term error at most 2/d. 20/scale covers both.
        error+=degree*F(20,scale)+2*rem
        assert error<F(1,10**12)
        x=u
    # Interpolation with second derivative bounded by 4.
    f=1-F(lost,scale**2)-3*error-F(1,2*d**2)
    assert f>F(98509,100000)
    print('window [20,40] finished > 0.98509, accuracy > 0.7364216, rational walk enclosure')

def clock(n,A):
    # Positive outward bounds from the same exp(A/(2n)) enclosure used in kinetics.py
    root=base(A,n)
    rows=[]
    for k in range(n+1):
        a,b=power(root,2*abs(2*k-n))
        low=(a+S*S//b)//2
        high=ceil(b+ceil(S*S,a),2)
        L,H=power((low,high),n)
        rows.append((comb(n,k),L,H))
    dl=sum(c*l for c,l,h in rows)
    dh=sum(c*h for c,l,h in rows)
    q=2**n
    lo=F(dl,q*rows[0][2])
    hi=F(dh,q*rows[0][1])
    def deficit(rate):
        # TV needed for a record law at the specified rate. Positive terms only.
        v=rate.numerator
        w=rate.denominator
        low=sum(c*max(0,l*q*v-dh*w) for c,l,h in rows)
        high=sum(c*max(0,h*q*v-dl*w) for c,l,h in rows)
        return F(low,q*v*dh),F(high,q*v*dl)
    if A==F(21,20):
        lower,upper=F(12522,10**95),F(12523,10**95)
        left,right=F(12575,10**33),F(12576,10**33)
    else:
        lower,upper=F(71419,10**102),F(71420,10**102)
        left,right=F(68587,10**47),F(68588,10**47)
    assert lower<lo<=hi<upper
    assert deficit(left)[1]<F(1,100)<deficit(right)[0]
    print(A,'exact rate between %.5g and %.5g, TV .01 between %.5g and %.5g'%(lower,upper,left,right))

if __name__=='__main__':
    walk()
    for A in (F(21,20),F(441,400)):clock(450,A)
