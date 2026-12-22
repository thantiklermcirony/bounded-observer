"""Two independent counts of preserved accuracy. Standard library, no data files."""
from collections import defaultdict
from fractions import Fraction as F
from itertools import product, combinations
from math import gcd
from functools import reduce

def joined(a,b):
    return (a+b)/(1+a*b)

def filters():
    cap = F(0)
    for k in range(1,5):
        cap=joined(cap,F(4,5))
        x=F(1,1+9**k)
        y=x*81**k/(1-x+x*81**k)
        assert y-x==cap
        fixed=F(81**k,9+81**k)-F(1,10)
        print('steps',k,'best',cap,'start',x,'fixed 1/10 gain',fixed)
    assert F(81)*F(1,81)==1

def count(v,show=False):
    k=len(v)
    n=2**k
    levels={b:sum(a*d for a,d in zip(b,v)) for b in product(range(2),repeat=k)}
    assert {a%n for a in levels.values()}==set(range(n))
    # First route. Work only with residue labels and equal-energy shifts.
    groups=defaultdict(set)
    for a,b in product(levels.values(),repeat=2):
        groups[a+b].add(b%n)
    stabilizers={s:sum({(x+t)%n for x in g}==g for t in range(n)) for s,g in groups.items()}
    score=F(sum(len(g)*stabilizers[s] for s,g in groups.items()),n**3)
    info=sum(F(len(g),n*n)*(stabilizers[s].bit_length()-1) for s,g in groups.items())
    limit=F(sum(gcd(t,n) for t in range(n)),n*n)
    assert limit==F(k+2,2*n)
    # Second route. Work only with signs of the digit pairs within each energy.
    packets=defaultdict(list)
    for a,b in product(levels,repeat=2):
        packets[levels[a]+levels[b]].append(tuple(i^j for i,j in zip(a,b)))
    lost=[]
    for j in range(k):
        good=bad=0
        for s,rows in packets.items():
            ok=sum(all(row[j:]) for row in rows)
            if ok==len(rows):good+=ok
            elif ok:bad+=ok
            assert (ok==len(rows))==(stabilizers[s]%(2**(k-j))==0)
        assert good+bad==n*n//2**(k-j)
        lost.append(F(bad,good+bad))
    assert score==limit-sum(lost)/(2*n)
    assert info==1-F(1,n)-sum(f*F(1,2**(k-j)) for j,f in enumerate(lost))
    # Third route. Actually scan prefixes for opposite signs at equal energy.
    dangerous=[]
    for j,w in enumerate(v):
        prior=defaultdict(set)
        for bits in product(range(2),repeat=2*(j+1)):
            base=sum((bits[2*i]+bits[2*i+1])*v[i] for i in range(j+1))
            prior[base].add((-1)**(bits[-2]+bits[-1]))
        fail=any(len(row)==2 for row in prior.values())
        forbidden=any(sum(a*b for a,b in zip(c,v))==w for c in product(range(-2,3),repeat=j))
        assert fail==forbidden
        if fail:dangerous.append(j)
    assert (score==limit)==(not dangerous)
    if show:
        print('rates',v,'loss fractions',','.join(map(str,lost)),'P',score,'bits',info,'unsafe prefixes',dangerous)
    return score==limit

def witness(v,x,y,flip):
    # Normalized state on signs + and - of the same two energy states.
    assert len(x)==len(y)==len(v) and x!=y
    E=lambda z:sum(t*b for t,b in zip(v,z))
    assert E(x)==E(y)
    N=2**len(v)
    prob={}
    for h in product(range(2),repeat=len(v)):
        def character(z):return (-1)**sum(i*j for i,j in zip(h,z))
        for s in [1,-1]:
            prob[h,s]=F((character(x)+s*character(y))**2,4*N)
        assert prob[h,1]+prob[h,-1]==F(1,N)
    assert sum(prob.values())==1
    assert prob[(0,)*len(v),1]==prob[flip,-1]==F(1,N)
    assert prob[(0,)*len(v),-1]==prob[flip,1]==0
    for i,(a,b) in enumerate(zip(x,y)):
        if a!=b:
            marginal=defaultdict(F)
            for (h,s),p in prob.items():
                marginal[h[:i]+h[i+1:],s]+=p
            assert set(marginal.values())=={F(1,N)}
    print('witness',v,'energy',E(x),'endpoint rates',F(1,N),'conditional 1 -> 0')

if __name__=='__main__':
    if not __debug__:raise RuntimeError('Enable assertions')
    filters()
    witness((1,1,2),(1,1,0),(0,0,1),(1,1,1))
    witness((1,1,2,2),(1,1,0,0),(0,0,1,0),(0,0,1,1))
    witness((7,7,6,4,4),(1,1,0,0,0),(0,0,1,1,1),(1,1,1,1,1))
    for v in [(1,2,4),(7,6,4),(3,2,4),(19,14,12,8),(15,14,12,8)]:
        count(v,True)
    for k in range(1,5):
        passed=0
        for z in product((1,3,5,7),repeat=k):
            passed+=count(tuple(a*2**j for j,a in enumerate(z)))
        print('ticks',2**k,'tested',4**k,'saturated',passed)
    print('All 340 binary lists agree on both scores, the loss identities and the prefix criterion.')
