"""Cross-check the small orbit tables by constructing all ordered weights explicitly."""
from collections import Counter,defaultdict
from itertools import product
from orbit import rev,candidates,restrict
def main():
    for L in (4,5):
        cost=Counter()
        residues=defaultdict(Counter)
        for w in product(range(5),repeat=L):
            if min(w)!=0:continue
            x=tuple(sorted(w))
            if x>=rev(x):continue
            cost[x]+=(w[0]-w[1])**2
            tail=w[:-1]
            y=tuple(i-min(tail) for i in tail)
            # Count one fixed ordered representative per residual orbit.
            if y!=tuple(sorted(y)):continue
            if y<rev(y):residues[x][y]+=1
            if y>rev(y):residues[x][rev(y)]-=1
        actual={x:v//2 for x,v in cost.items() if v<44}
        assert all(v%2==0 for v in cost.values())
        assert actual==dict(candidates(L))
        for x in actual:assert {k:v for k,v in residues[x].items() if v}==restrict(x)
        print('checked',5**L,'ordered tuples and',len(actual),'orbit rows for',L,'axes')
if __name__=='__main__':main()
