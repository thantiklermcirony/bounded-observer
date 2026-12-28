"""R347. Exact normalized-trace tests on finite block data with diagonal states."""
from fractions import Fraction as F
from math import lcm
from itertools import product
if not __debug__: raise RuntimeError("Assertions required.")

def audit(blocks,cycle):
    assert sorted(cycle)==list(range(len(blocks)))
    q=list(map(len,blocks))
    p=list(map(sum,blocks))
    assert all(q[i]==q[j] for i,j in enumerate(cycle))
    assert sum(p)==1 and min(min(row) for row in blocks)>0
    # For diagonal states the only nontrivial matrix-unit commutators
    # in expectation come from E_ab E_ba versus E_ba E_ab.
    central=all(u==v for row in blocks for u,v in product(row,repeat=2))
    transport=all(p[i]==p[j] for i,j in enumerate(cycle))
    if not central:return 'biased within a block'
    if not transport:return 'unequal around the cycle'
    # Rationality is exact by construction for Fraction inputs.
    r=[F(x,n) for n,x in zip(q,p)]
    d=lcm(*(x.denominator for x in r))
    counts=[int(d*x) for x in r]
    assert all(c>0 and c==counts[cycle[i]] for i,c in enumerate(counts))
    assert sum(c*n for n,c in zip(q,counts))==d
    assert all(F(c,d)==x for c,x in zip(counts,r))
    return d

def example(tag,blocks,cycle,expected):
    val=audit(blocks,cycle)
    assert val==expected
    print(tag, 'Q',max(map(len,blocks)), 'D',sum(map(len,blocks)), 'trace',val)

example("scalar pair",[[F(1,3)],[F(2,3)]],[0,1],3)
example("alternating",[[F(1,3)],[F(2,3)]],[1,0],'unequal around the cycle')
example("swap",[[F(7,10),F(3,10)]],[0],'biased within a block')
example("two qubits+scalar",[[F(1,8)]*2,[F(1,8)]*2,[F(1,2)]],[1,0,2],8)
count=0
for q1,q2 in product(range(1,5),repeat=2):
    for a,b in product(range(1,9),repeat=2):
        orig=a*q1+b*q2
        dim=audit([[F(a,orig)]*q1,[F(b,orig)]*q2],[0,1])
        assert orig%dim==0
        for h in range(1,orig+1):
            feasible= h*a%orig==0 and h*b%orig==0
            assert feasible==(h%dim==0)
        count+=1
print(count,'rational fixtures compared with every positive dimension through the supplied size.')
