"""Small partition and rare-position bound checks, with integer comparisons."""
from math import comb
from fractions import Fraction as F

def partitions(n, bound):
    if not n:
        yield ()
    for j in range(1,min(n,bound)+1):
        for tail in partitions(n-j,j):
            yield (j,)+tail

def fits(small,large):
    return len(small)<=len(large) and all(i<=j for i,j in zip(small,large))

allshapes=[]
total=0
for n in range(13):
    group=list(partitions(n,n))
    allshapes+=group
    for shape in group:
        selected=[s for s in allshapes if fits(s,shape)]
        for r in range(1,9):
            cost=sum(min(r,a) for a in shape)
            assert cost==max(sum(s) for s in selected if not s or s[0]<=r)
            short=sum(j for j in shape if j<r)
            long=r*sum(j>=r for j in shape)
            assert short+long==cost
            if cost<n:
                assert 0<long and short<cost
            total+=1
print('partitions and degree pairs',total)

count=0
for N in range(2,41):
    for d in range(1,N):
        for e in range(d):
            m,D=N-e,d-e
            slack=m*(m-1)-(N-d+1)*(N-d)
            assert slack>=0 and (2*slack)**2>=m*m*(D*D-1)
            # e + 4 sqrt(D^2-1) <= 4 sqrt(d^2-1)
            diff=16*(d*d-D*D)-e*e
            assert diff>=0 and diff**2>=64*e*e*(D*D-1)
            for k in range(1,N+1):
                p=comb(m,k)
                den=comb(N,k)
                assert p>=comb(N-d+1,k)
                assert N*(den-p)<=k*e*den and N*p<=m*den
                count+=1
print('N,d,e,k cases',count)
def loss(n,d,k):
    return 1-F(comb(n-d+1,k),comb(n,k))

for k in (1,2,5,10,20,50,98):
    v=loss(100,4,k)
    print('N=100 d=4 k=',k,'loss',v,round(float(v),6))
