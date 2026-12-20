"""Sharp coherent return horizons with exact rational spatial amplitudes.
Columns are input ports; the integer in an edge is the displacement.
"""
from collections import defaultdict
from fractions import Fraction as F
from itertools import product
import csv


def delay(d,nu,balanced=False):
    assert d>=3+balanced and nu in (0,1)
    m=d-1-balanced
    R=[]
    def add(source,target,j,x):
        R.append((source,target,j,x))
    half=F(1,2)
    for j in (-1,1):
        add(0,0,j,half)
        add(0,1,j,j*half)
        add(m,0,j,j*half)
        add(m,1,j,half)
    if not balanced:
        add(1,2,nu,F(1))
    else:
        # 2 x 2 link between the first delay and the extra fast mode.
        # Rotation coefficients 3/5,4/5 give drift -7/25 before 1/m.
        a,b=(F(-7,25),F(24,25)) if nu else (F(0),F(1))
        assert a*a+b*b==1
        for j in (-1,1):
            add(1,2,j,(1+j*a)/2)
            add(d-1,2,j,j*b/2)
            add(1,d-1,j,-j*b/2)
            add(d-1,d-1,j,-(1-j*a)/2)
    for k in range(2,m): add(k,k+1,0,F(1))
    return R


def unitary(edges,d):
    # All Laurent coefficients of the exact adjoint product.
    g=defaultdict(F)
    for (i,t,k,v),(j,s,l,w) in product(edges,repeat=2):
        if s==t:g[i,j,l-k]+=v*w
    assert {k:v for k,v in g.items() if v}=={(i,i,0):1 for i in range(d)}


def returns(edges,ticks):
    state={(0,0):F(1)}
    for t in range(ticks+1):
        assert sum(v*v for v in state.values())==1
        yield {x:v for (i,x),v in state.items() if i==0 and v}
        new=defaultdict(F)
        for (i,x),v in state.items():
            for s,a,j,w in edges:
                if i==s: new[a,x+j]+=w*v
        state={k:v for k,v in new.items() if v}


def run():
    rows=[]
    for balanced in (False,True):
        for d in range(3+balanced,19):
            top=d-balanced
            series=[]
            for nu in (0,1):
                R=delay(d,nu,balanced)
                unitary(R,d)
                out=list(returns(R,top+1))
                series.append(out)
                if not balanced and d==3:
                    print("3 lanes, nu =",nu)
                    for t,line in enumerate(out[:4]):
                        print(t,sorted((x,str(a)) for x,a in line.items()))
                        for j in range(-t,t+1):
                            rows.append(dict(nu=nu,tick=t,site=j,amplitude=str(line.get(j,0))))
            first=next(i for i,(x,y) in enumerate(zip(*series)) if x!=y)
            assert first==top
            m=top-1
            for nu in (0,1):
                j=F(nu) if not balanced else -F(7,25)*nu
                assert m-1>=abs(j) # products -1/m; both speeds within the cone
                if d>3+balanced: assert m-1>abs(j)
            print("balanced" if balanced else "free",d,"first different tick",first)
    with open("third.csv","w",newline="") as f:
        w=csv.DictWriter(f,list(rows[0]))
        w.writeheader()
        w.writerows(rows)
    print("PASS  31 pairs, 62 unitary Laurent symbols checked with exact coefficients.")


if __name__=='__main__':
    if not __debug__: raise RuntimeError("Enable assertions")
    run()
