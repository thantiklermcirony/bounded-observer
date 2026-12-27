"""Interactive values and independent finite-trial comparisons."""
from fractions import Fraction as F
from recover import visibility,accuracy

def samples():
    sharp=[]
    for n in range(2,13):
        for r in range(1,n//2+1):
            for h in range(1,10):
                a=visibility(n,r)**h
                sharp.append([n,r,h,float(a),float(accuracy(101,a))])
    weak=[]
    for h in range(1,11):
        a=F(9,10)**h
        weak.append([h,float(a),float(min(F(1),(1-a)/a))])
    rows=[]
    for i in range(101):
        c=F(i,100)
        rows.append([i, float(2*c-c*c), float(c*(1-c))])
    return dict(sharp=sharp, weak=weak, rows=rows)
