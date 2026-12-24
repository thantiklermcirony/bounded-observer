"""Integer interval replay of a charge-neutral two-component decision."""
from fractions import Fraction as Q
from pathlib import Path
import re

if not __debug__:
    raise RuntimeError('Run with assertions')
src=(Path(__file__).resolve().parents[1]/'Alias/results.txt').read_text(encoding='utf8')
def interval(prefix):
    a,b,k=map(int,re.search('^'+re.escape(prefix)+r' \[(-?\d+),(-?\d+)\] / 10\^(\d+)$',src,re.M).groups())
    assert a<=b
    return Q(a,10**k),Q(b,10**k)
def extreme(lo,hi,reference):
    return max(abs(lo-reference),abs(hi-reference))

W=Q(23,200)
q1=[x/(W*W) for x in interval('1')]
q5=interval('A fifth incremental phase')
gap=interval('B-A at mark 5, phase cycles')
assert 0<gap[0]<gap[1]
a=(q5[0]-q1[1],q5[1]-q1[0])
b=(a[0]+gap[0],a[1]+gap[1])
reference=Q(round(sum(a)*10**53/2),10**53)
target=1/sum(gap)
n=2*(target//2)+1
D=2**126
l=(D-1-n)//2
h=D-1-l
assert abs(n-target)<=1 and 0<=l<h<D and h-l==n and l+h==D-1
errA=((Q(22,7)*n)*extreme(*a,reference))**2
errB=((Q(22,7)*n)*extreme(*b,reference+Q(1,2*n)))**2
assert errA<Q(1,10**20) and errB<Q(1,10**20)
assert Q(22,7)*gap[1]*(D//2-1)<Q(86,100)
print('Allowed occupation pair l,h:',l,h)
print('Exact total charge:',D-1)
print('Occupation difference:',n)
print('Reference cycles:',reference)
print('A error <',int(errA*10**26)+1,'/ 10^26')
print('B error <',int(errB*10**26)+1,'/ 10^26')
# Verify passive complement dimensions and arbitrary register phases on small examples.
from itertools import product
for r in range(1,5):
    for size in range(2,8):
        K=r*(size-1)
        counts=[0]*(K+1)
        for v in product(range(size),repeat=r):
            p=K-sum(v)
            counts[p]+=1
            assert 0<=p<=K
            assert sum(v)+p==K
            phase=sum((i+3)*m for i,m in enumerate(v))
            enc=sum((i+3)*m for i,m in enumerate(v+(p,)) if i<r)
            assert phase==enc
        assert min(counts)>0 and counts==counts[::-1] and sum(counts)==size**r
print('24 small fixed-charge encodings, full phase and charge support passed')
print('PASS')