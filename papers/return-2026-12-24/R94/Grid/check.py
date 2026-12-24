"""Exact reconstruction from single counts, sums and long pairs.
All cells represent UNORDERED pairs. Row counts include the diagonal twice."""
from fractions import Fraction as F
from itertools import combinations_with_replacement as cr
from random import Random
import sympy as sy
def generate(n):return list(cr(range(n),2))
def records(w,n):
    a=[0]*n; s=[0]*(2*n-1)
    for (i,j),x in w.items():
        a[i]+=x;a[j]+=x;s[i+j]+=x
    return a,s,{(i,j):x for (i,j),x in w.items() if j-i>=3}
def recover(a,s,far):
    n=len(a);w=far.copy()
    for i in range(n):
        w[i,i]=s[2*i]-sum(w[j,2*i-j] for j in range(i) if 2*i-j<n)
        if i+1<n:
            w[i,i+1]=s[2*i+1]-sum(w[j,2*i+1-j] for j in range(i) if 2*i+1-j<n)
        if i+2<n:
            w[i,i+2]=a[i]-2*w[i,i]-sum(w[j,i] for j in range(i))-w[i,i+1]-sum(w[i,j] for j in range(i+3,n))
    assert records(w,n)==(a,s,far)
    return w
def rank(energies,extra=False):
    n=len(energies);cells=generate(n)
    sums=[energies[i]+energies[j] for i,j in cells]
    rows=[[int(k==i)+int(k==j) for i,j in cells] for k in range(n)]
    rows+=[[int(v==s) for s in sums] for v in sorted(set(sums))]
    if extra:rows+=[[int(pair==c) for c in cells] for pair in cells if pair[1]-pair[0]>=3]
    A=sy.Matrix(rows)
    return len(cells)-A.rank(),len(set(sums))
rng=Random(943)
for n in range(2,13):
    defic=(n-2)*(n-3)//2
    assert rank(range(n))==(defic,2*n-1)
    assert rank(range(n),True)[0]==0
    assert rank([i*1000+i*i for i in range(n)])[0]==0
    for i,j in generate(n):
        if j-i>=3:
            w=recover([0]*n,[0]*(2*n-1),
                      {p:int(p==(i,j)) for p in generate(n) if p[1]-p[0]>=3})
            assert w[i,j]==1
    print('%2d levels, %2d cells, %2d missing directions, zero with long pairs or curved grid.'%(n,len(generate(n)),defic))
for n in range(2,35):
    for rep in range(5):
        w={p:F(rng.randrange(500),rng.randint(1,21)) for p in generate(n)}
        assert recover(*records(w,n))==w
print('PASS 165 exact rational reconstructions, rank checks and basis directions')
