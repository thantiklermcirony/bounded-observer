"""Support memory, echo thresholds, and the budget of a boosted massive lab."""
from fractions import Fraction as Q
from itertools import product
import csv
import math

def z(v):return (1+v)/(1-v)
def speed(t): return (t-1)/(t+1)
def possible(v,r):
    return max(Q(0),1-speed(r*z(v))/Q(4,5))

def check():
    rows=[]
    for j in range(4):
        v=speed(Q(2**j))
        B=9/z(v)
        prob=[possible(v,r) for r in (6,3,Q(3,2))]+[Q(1)]
        assert all((p>0)==(j<=i) for i,p in enumerate(prob))
        assert all((p>0)==(r<B) for r,p in zip([6,3,Q(3,2)],prob))
        rows.append([j,v,B,*prob])
    with open('thresholds.csv','w',newline='') as o:
        w=csv.writer(o)
        w.writerow(['cut','v','sup_ratio','P6','P3','P1.5','always'])
        w.writerows(rows)
    assert possible(Q(7,11),2)==0 and possible(Q(0),2)==Q(7,12)
    # All directed graphs up to four vertices, start vertex zero.
    # A reachable directed cycle permits arbitrary finite paths.
    total=0
    for d in range(1,5):
        longest=-1
        for code in range(1<<(d*d)):
            adj=[(code>>(i*d))&((1<<d)-1) for i in range(d)]
            reachable={0}
            layers=[reachable]
            for _ in range(d):
                reachable={j for i in reachable for j in range(d) if adj[i]&(1<<j)}
                layers.append(reachable)
            closure=adj[:]
            for k,i in product(range(d),repeat=2):
                if closure[i]&(1<<k): closure[i]|=closure[k]
            cycle=any((i==0 or closure[0]&(1<<i)) and closure[i]&(1<<i) for i in range(d))
            assert bool(layers[d])==cycle
            if not cycle: longest=max(longest,max(i for i,L in enumerate(layers) if L))
            total+=1
        assert longest==d-1
    print('PASS',total,'directed graphs, four exact threshold patterns')
    # Supply costs at successive doublings are minima for a fixed species.
    with open('costs.csv','w',newline='') as o:
        w=csv.writer(o)
        w.writerow(['doublings','v','minimum_E_over_m','below_protected_limit_4of5'])
        for n in range(21):
            t=Q(2**n)
            v=speed(t)
            cost=(math.sqrt(t)+1/math.sqrt(t))/2
            assert 1/(1-v*v)==(t+1)**2/(4*t)
            assert (v<Q(4,5))==(n<4)
            w.writerow([n,v,f'{cost:.9f}',int(n<4)])
    print('PASS energy and speed checks, n=0 through 20')

if __name__=='__main__':check()
