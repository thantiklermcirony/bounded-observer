"""Exact probe moments. Counts are over ordered coordinates, with no random sampling."""
from fractions import Fraction as F
from math import factorial as fac,prod,comb
from itertools import combinations_with_replacement,product
from collections import Counter
if not __debug__:raise RuntimeError('Enable assertions')
weights={0:9,1:15,2:5,5:1}
def radial(k):
    return F(sum(w*a**k for a,w in weights.items()),30)
assert [radial(k) for k in range(5)]==[fac(k) for k in range(5)]
print('Integer radial moments:',*[radial(k) for k in range(6)],'target fifth',fac(5))
assert radial(5)!=fac(5)
def rising(q,k):return prod(range(q,q+k))
for q,p in [(2,3),(3,3),(4,5),(6,7),(8,11),(15,17),(17,17),(31,31)]:
    # Checking all unordered pairs is equivalent to checking all four indices.
    keys={((a+b)%p,(a*a+b*b)%p) for a,b in combinations_with_replacement(range(q),2)}
    assert len(keys)==q*(q+1)//2
print('Two-phase key injectivity passed in eight dimensions including 6, 8 and 15.')
for q in (2,3,5,8,13):
    counts=list(combinations_with_replacement(range(q),4))
    states=[Counter(t) for t in counts]
    # Fifth roots annihilate off-diagonal terms. The residue vector certifies this
    # for every pair of distinct occupation lists at once.
    assert len({tuple(c[i]%5 for i in range(q)) for c in states})==len(states)
    normal=F(0)
    for c in states:
        t=prod(radial(j) for j in c.values())
        mult=fac(4)//prod(fac(j) for j in c.values())
        assert t*mult==24
        normal+=t*mult
    assert normal==rising(q,4)
    assert F(normal,(5*q)**4)>=F(1,625)
    print('q',q,'occupation matrix entries',len(states)**2,'accepted',F(normal,(5*q)**4))
# Independently sum every radial assignment, with the actual acceptance probability.
for q in (2,3,4,6):
    C=list(combinations_with_replacement(range(q),4))
    acc=[0]*len(C);den=0
    for xs in product(weights,repeat=q):
        mass=prod(weights[x] for x in xs)
        s=sum(xs)
        if not s:continue
        den+=mass*s**4
        for i,c in enumerate(C):
            acc[i]+=mass*prod(xs[j] for j in c)
    assert den==30**q*rising(q,4)
    for i,c in enumerate(C):
        assert F(acc[i],den)==F(prod(fac(j) for j in Counter(c).values()),rising(q,4))
    print('Exhaustive radial assignments',4**q,'dimension',q,'checked')
# Exact MUB counterexample for M with balanced +/-1 entries and one zero.
for q in (3,17,31,97,997):
    t=q-1;v=F(t,q*(q+1))
    haar=F(3*t*t+6*t,rising(q,4))
    assert haar==F(3*(q-1),(q+2)*(q+3)*q)
    print('q',q,'relative variance: two-design',v/v**2-1,'Haar and four-design',haar/v**2-1)
# One independent fixed basis in a uniformly random orientation.
# Conditional on u, the next vector lies in the orthogonal complement.
for q in range(2,60):
    t=q-1 if q%2 else q
    mu=F(t,q*(q+1))
    fourth=F(3*t*t+6*t,rising(q,4))
    third=F(t*t+2*t,rising(q,3))
    cross=(t*mu-2*third+2*fourth)/(q*(q-1))
    var=(fourth+(q-1)*cross)/q-mu*mu
    assert var==F(q+2,q*q)*fourth-2*third/(q*q)+mu**2/q
    assert 0<=var<=F(19,q)*mu**2
print('58 random-basis variance identities checked.')
