"""Evaluate a frozen invitation rule on independent randomized aggregates.
No personal data or signal input. Demonstration uses invented counts."""
from fractions import Fraction as F
from math import sqrt, log, floor

def evaluate(frozen,comparison,offer,quiet):
    """Rows hold (yes,no,unknown) counts. Rules have exact rational entries."""
    n1,n0=sum(map(sum,offer)),sum(map(sum,quiet))
    if n1<=0 or n0<=0 or not len(frozen)==len(comparison)==len(offer)==len(quiet):
        raise ValueError("Both arms must be populated and use the same categories")
    lo,hi=F(0),F(0)
    diffs=[F(0)]
    for p,q,x,y in zip(frozen,comparison,offer,quiet,strict=True):
        if not (0<=p<=1 and 0<=q<=1): raise ValueError("Invalid chance")
        if any(type(c)!=int or c<0 for c in (*x,*y)):raise ValueError("Invalid count")
        a,_,u=x
        b,_,v=y
        l=F(a,n1)-F(b+v,n0)
        h=F(a+u,n1)-F(b,n0)
        d=F(p)-F(q)
        diffs.append(d)
        lo+=min(d*l,d*h)
        hi+=max(d*l,d*h)
    return lo,hi,max(diffs)-min(diffs),n1,n0

def radius(row,alpha):
    _,_,w,n1,n0=row
    return float(w)*sqrt(.5*(1/n1+1/n0)*log(1/alpha))

def lower(rows,alpha=.05):
    return min(float(z[0])-radius(z,alpha) for z in rows)

def upper(rows,alpha=.05):
    return min(float(z[1])+radius(z,alpha/len(rows)) for z in rows)

def main():
    A=[(20,10,0),(10,20,0),(15,10,15)]
    Q=[(10,20,0),(20,10,0),(15,10,15)]
    p=[1,0,F(1,2)]
    basic=[[0]*3,[1]*3]
    rows=[evaluate(p,q,A,Q) for q in basic]
    assert rows==[(F(1,40),F(7,40),F(1),100,100)]*2
    print("Invented counts, 100 per arm. L and U each have one-sided 95% coverage.")
    print("Two lower endpoints 2.5 points. Lower confidence limit %.4f points."%(100*lower(rows)))
    print("Two upper endpoints 17.5 points. Conservative upper limit %.4f points."%(100*upper(rows)))
    mid=evaluate(p,[F(1,2)]*3,A,Q)
    assert mid[:3]==(F(1,10),F(1,10),F(1))
    print("Prespecified 50/50 baseline mixture. Upper endpoint 10 points.")
    print("Prespecified mixture upper confidence limit %.4f points."%(100*upper([mid])))
    print("Minimum equal arm sizes for specified one-sided Hoeffding error < margin")
    for x in [.10,.05,.025,.015,.01]:
        n=floor(log(20)/x**2)+1
        assert sqrt(log(20)/n)<x<=sqrt(log(20)/(n-1))
        print("%4.1f points  %5d per arm"%(100*x,n))
    # Unequal category counts in the two arms. Check extrema at all corners.
    from itertools import product
    Q=[(8,21,5),(22,11,2),(10,9,5)]
    for rule in product([0,F(1,2),1],repeat=3):
        lo,hi,w,_,_=evaluate(p,rule,A,Q)
        scores=[]
        for k in product([0,1], repeat=6):
            def fill(z,shift):
                return [(a+k[i+shift]*c,b+(1-k[i+shift])*c,0) for i,(a,b,c) in enumerate(z)]
            x,y,W,_,_=evaluate(p,rule,fill(A,0),fill(Q,3))
            assert x==y and W==w
            scores.append(x)
        assert (lo,hi)==(min(scores),max(scores))
    print("1728 corner comparisons verified. Counts are invented. No power calculation.")
if __name__=='__main__':main()
