"""Exact small instances for copy cost, preparation audit and the two-pointer classification."""
from itertools import combinations, product, permutations
from math import comb
from fractions import Fraction as F
import numpy as np

def partitions(n,m):
    if n==0:
        yield ()
    else:
        for k in range(1,min(n,m)+1):
            for t in partitions(n-k,k):
                yield (k,)+t

checked=0
for n in range(4,31,2):
    m=n//2
    for sizes in partitions(n,n):
        # Uniform ordered sample without replacement. One selected label and r-1 others.
        p=sum(F(k,n)*F(comb(n-k,m+1),comb(n-1,m+1)) for k in sizes)
        assert (p==0)==(sizes in ((n,),(m,m)))
        checked+=1
    for c in range(1,m+2):
        for d in range(m):
            if c+d<=m+1 and d:assert c<=m and d<=m
print(checked,'even-dimension multiplicity partitions through D=30 passed the copy-threshold test.')
def signs(n):
    for group in combinations(range(n),n//2):
        yield [2*int(i in group)-1 for i in range(n)]
def rank_gram(n):
    # Matrix rows are upper triangles of ss^T, with kernel from restricted centered forms.
    # Span dimension is 1 + n(n-3)/2, by the diagonal reduction.
    S=np.array(list(signs(n)),np.int64)
    Q=np.column_stack([S[:,i]*S[:,j] for i in range(n) for j in range(i,n)])
    return np.linalg.matrix_rank(Q.astype(float))
for n in range(4,13,2):assert rank_gram(n)==1+n*(n-3)//2
print('Balanced sign evaluations at D=4,6,8,10,12 match the predicted ranks numerically.')
for n in (4,6):
    x=np.arange(n)**2
    x=n*x-sum(x)
    S=list(signs(n))
    a=np.array([1,-1]+[0]*(n-2))
    b=np.array([n-2,n-2]+[-2]*(n-2))
    tests=[(a,b)]
    if n==4:tests.extend([(b,np.array([3,-3,2,-2])),(b,np.array([1,-1,1,-1]))])
    for u,v in tests:
        assert all((u@s)*(v@s)==0 for s in S)
        h=[int(u@p)*int(v@p) for p in permutations(x)]
        lhs=F(sum(z*z for z in h),len(h))
        V=F(int(np.sum(x**4)),n)-F(int(x@x),n)**2
        rhs=F(n*n*int(u@u)*int(v@v),2*(n-1)*(n-2))*V
        assert lhs==rhs
print('Exact permutation means match the universal leading coefficient for four probe choices.')

# Check L on the space of permutations of n distinct indices.
for n in (3,4,5):
    basis=list(permutations(range(n)))
    idx={x:i for i,x in enumerate(basis)}
    L=np.eye(len(basis))*comb(n,2)/2
    for ii,x in enumerate(basis):
        for i,j in combinations(range(n),2):
            y=list(x)
            y[i],y[j]=x[j],x[i]
            L[ii,idx[tuple(y)]]+=.5
    spec=np.linalg.eigvalsh(L)
    assert abs(spec[0])<1e-12 and abs(spec[1]-n/2)<1e-12
    print('D=%d. Permutation block, first positive eigenvalue %.2f. Leakage multiplier %d.'%(n,spec[1],n-1))
