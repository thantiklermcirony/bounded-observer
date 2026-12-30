"""Test Count.md using exact finite event tables and a stopped tree."""
from fractions import Fraction as F
from math import ceil,log,log1p

def verify():
    cases=0
    for nr in range(13):
        for ng in range(13):
            for nc in range(max(0,nr+ng-12),min(nr,ng)+1):
                red,green,both=F(nr,12),F(ng,12),F(nc,12)
                for lam in [F(1,4),F(1),F(7,3)]:
                    d=max(lam*green-red,F(0))
                    for a in [F(0),F(1,4),F(3,4)]:
                        b=1+(1-a)*lam
                        mean=(1-red-green+both)+(red-both)*a+(green-both)*b+both*a*b
                        assert mean<=1+(1-a)*d
                        cases+=1
    print("Exact checks of conditional trial factors",cases)

    # A changing schedule. On each live branch the no-red rule uses lambda=1/2.
    # Event rows give (red only, green only, both, neither).
    rows=[(1,2,0,3),(1,3,1,1),(1,1,0,4),(0,0,0,6)]
    m=6
    live={0:F(1)}
    risk=F(0)
    for step in range(1,33):
        nxt={}
        for g,prob in live.items():
            r,u,c,w=rows[(step+2*g)%4]
            assert 2*(r+c)>=u+c
            nxt[g]=nxt.get(g,F(0))+prob*F(w,6)
            if g+1==m:
                risk+=prob*F(u,6)
            else:
                nxt[g+1]=nxt.get(g+1,F(0))+prob*F(u,6)
        live=nxt
        assert risk*(F(3,2)**m)+sum(prob*(F(3,2)**g) for g,prob in live.items())<=1
    assert 0<risk<=F(2,3)**m
    print(f"Adaptive 32-trial example, acceptance risk {float(risk):.8f}, upper bound {float(F(2,3)**m):.8f}")
    # At p=lambda*r with mutually exclusive events and no blank, the risk is exact.
    assert F(2,3)**m==1/(1+F(1,2))**m
    lam=1/32000
    threshold=ceil(log(20)/log1p(lam))
    assert threshold==95865 and (1+lam)**(-threshold)<.05<(1+lam)**(1-threshold)
    print("Green threshold for the swap example",threshold)
    print("Upper risk at threshold",round((1+lam)**(-threshold),9))
    print("Trial cap can leave an inconclusive result. No observations were used.")
if __name__=="__main__":
    verify()
