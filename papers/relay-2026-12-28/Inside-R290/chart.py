from angles import allowed,witness
from weight import leakage
from fractions import Fraction
def samples():
    cases=[]
    for m in range(3,41):
        p=witness(m)
        assert allowed(m)==(p[0]==1)
        calls=2*sum(abs(j) for j in p[1:])+2*len(p)-4 if allowed(m) else 0
        cases.append([m,180/m,len(p)-1,int(allowed(m)),calls])
    rows=[]
    for j in range(-20,21):
        b=Fraction(750+j,1000)
        rows.append([float(b),float(leakage(4,b)*10**6),int((b/(1-b)).denominator==1)])
    return dict(cases=cases,rows=rows)
