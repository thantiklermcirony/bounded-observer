"""Exact counts, two-rule lower bound, and numeric circuit cross-check."""
from collections import Counter
from fractions import Fraction as F
from itertools import product, combinations
from math import comb, sqrt, isqrt
import numpy as np

rows = list(product(range(2), repeat=2))
def miss(enc, ans):
    return frozenset(2*i+j for i,x in enumerate(rows) for j in range(2)
                     if ans[enc[i]][j] != x[j])

masks = Counter(miss(e, a) for e in product(range(2),repeat=4)
                for a in product(rows, repeat=2))
pairs = sorted(tuple(sorted(s)) for s in masks if len(s)==2)
labels = {s:next(g for g in pairs if set(g)<=s) for s in masks}
assert sum(masks.values())==256 and len(masks)==88 and len(pairs)==12
assert min(map(len,masks))==2
assert all(set.intersection(*(set(s) for s in masks if labels[s]==e))==set(e)
           for e in pairs)
assert all(len(set(a)&set(b))<=1 for a,b in combinations(pairs,2))
print("256 programmes, 88 distinct profiles, 12 optimal miss pairs.")
print("Every profile dominated. A merged pair of optimal records permits 121/128 or 1.")
print("Minimum 12 records, 4 fixed binary digits. Pairs:", pairs)
b=F(3,4)
B=F(57,64)
honest=F(18769,20736)
assert (6+2*b**2)/8==B
assert (7+b*b)/8==F(121,128)>honest>B

# Use the same trial-specific rotation for each of the 66 pairs, at every
# question on which the two differ. Independently build the complete map.
def check_pair(s,t,w):
    u=np.array([1.,0.])
    v=np.array([float(w),sqrt(1-float(w)**2)])
    r=(1-b*b)*w/(1+b*b)
    delta=(2*(1-b*b)*w*r-(1+b*b)*(1-w*w)*r*r)/(2*(1+r*r))
    y=np.r_[u,v]/sqrt(2.)
    M=[]
    for i in range(8):
        a,c=(float(b) if i in j else 1.0 for j in (s,t))
        ang=float(r)*(int(a>c)-int(a<c))
        rot=np.array([[1.,-ang],[ang,1.]])/sqrt(1+ang*ang)
        M.extend([a*np.kron(rot[:,0],u),c*np.kron(rot[:,1],v)])
    A=np.column_stack(M)/sqrt(8.)
    est=B+F(len(set(s)^set(t)),8)*delta
    assert abs(float(est)-np.linalg.norm(A.T@y)**2)<2e-14
    best=np.linalg.norm(A,ord=2)**2
    assert best>=float(est)-2e-14
    assert (est>B)==(w>0)
    if not w: assert abs(best-float(B))<2e-14
    return est
for w in (F(0),F(1,100),F(1,11),F(1,2),F(1)):
    p=min(check_pair(s,t,w) for s,t in combinations(pairs,2))
    print(f"Overlap {str(w):>5}: all pairs checked, constructed return at least {float(p):.11f}")

def block_counts(n,g):
    return sum(comb(r,k)*6**k*2**(r-k) for r in range(n)
               for k in range(r+1) if g[k]!=g[k+n-r])

def recurrence(n,g):
    v=[0]*(1+n)
    for a in range(1,n+1):
        v=[(1+6*v[k+1]+2*v[k]) if g[k+a]!=g[k] else 0
           for k in range(n+1-a)]
    return v[0]

for n in range(1,11):
    for g in product(range(2),repeat=n):
        scores=[0]
        for d in g: scores.append(scores[-1]+d)
        assert block_counts(n,scores)==recurrence(n,scores)

for k in [1,2]:
    profiles=set()
    for s,t in product(pairs, repeat=2):
        profiles.add(tuple(int((i not in s)+(j not in t)>=k)
                           for i,j in product(range(8),repeat=2)))
    assert len(profiles)==144
    print("Two trials, target",k,"hit(s): 144 fixed profiles; tree profiles 12^"+
          str(block_counts(2,[int(i>=k) for i in range(3)])))

# Recompute R534's optimized hit-count filter at the stated length and pivot.
n,j=998,781
P=[comb(n,k)*29**k*7**(n-k) for k in range(n+1)]
Q=[comb(n,k)*3**k for k in range(n+1)]
tailP=F(sum(P[j+1:]),36**n)
tailQ=F(sum(Q[j+1:]),4**n)
bottomQ=F(sum(Q[k]*441**(j-k)*841**k for k in range(j+1)),841**j*4**n)
bottomP=bottomQ*F(P[j]*4**n,Q[j]*36**n)
r2=(F(1,100)-tailQ)/bottomQ
assert F(21,29)**2 < r2 < 1
low=F(isqrt((10**24*r2.numerator)//r2.denominator),10**12)
assert (tailP+low*bottomP)**2 > F(95,100)
# Strictly increasing gains up to and including j+1, constant thereafter.
g=[min(i,j+1) for i in range(n+1)]
E=recurrence(n,g)
assert 8**(n-2)<E<(8**n-1)//7
print("998 rounds, first saturated hit count", j+1, "pivot gain >=",float(low))
print("Rolling record, binary digits:",(12**n-1).bit_length())
print("Upfront storage is E log2(12) bits, E has",len(str(E)),"decimal digits.")
assert 2**358 < 12**100 < 2**359
assert 100*10**900 < 358*E < 359*E < 100*10**901
print("Upfront storage is strictly between 10^900 and 10^901 bits.")
