"""Exact nonvanishing checks of the first moment variations for R593."""
from fractions import Fraction as Q
from itertools import combinations_with_replacement, permutations
from pathlib import Path
from random import Random
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent.parent/'Draft-R592'))
from orientations import POINTS
pairs=list(combinations_with_replacement(range(4),2))
normals=[(1,0,0,0)]+[(16,*p) for p in POINTS]
def generate(seed):
    rng=Random(seed)
    for i in range(13):
        g=i%2
        nums=[rng.randint(-4,4)+(60 if j==g else 0) for j in range(3)]
        a=sum(x*x for x in nums)
        p=[Q(10000+a,10000-a)]+[Q(200*x,10000-a) for x in nums]
        assert p[0]**2-sum(x*x for x in p[1:])==1
        assert sum((p[1+j]-int(g==j)*Q(15,8))**2 for j in range(3))<Q(3,5)**2
        j=rng.choice([h for h in (1,2,3) if h!=g+1])
        dp=[p[j]/p[0],int(j==1),int(j==2),int(j==3)]
        yield p,dp
def row(p,dp,n):
    e=sum(x*y for x,y in zip(p,n))
    u=sum(x*y for x,y in zip(dp,n))
    assert e>0
    def d(v,w):
        return (w*e-v*u)/e**2
    return [d(p[j],dp[j]) for j in range(1,4)]+[
        d(p[j]*p[k],dp[j]*p[k]+dp[k]*p[j]) for j,k in pairs]
def determinant(M):
    U=[list(t) for t in M]
    ans=Q(1)
    for j in range(len(U)):
        k=next((i for i in range(j,len(U)) if U[i][j]),None)
        if k is None:return 0
        if j!=k:
            U[j],U[k]=U[k],U[j]
            ans=-ans
        a=U[j][j]
        ans*=a
        for i in range(j+1,len(U)):
            f=U[i][j]/a
            U[i]=[r-f*s for r,s in zip(U[i],U[j])]
    return ans
def main():
    ds=[]
    pts=list(generate(593))
    for n in normals:
        M=[row(p,dp,n) for p,dp in pts]
        ds.append(determinant(M))
    print('13 fixed local probes. Nonzero rational determinants',sum(x!=0 for x in ds),'of',len(ds))
    assert all(ds)
    print('Rest determinant',ds[0])
    print('Sign counts over normals',sum(x>0 for x in ds),sum(x<0 for x in ds))
    # Strict energy obstruction for passive bins.
    e=[1,2,4,7,8,9,10]
    f=[8,7,6,4,3,2,1]
    energy=lambda t:sum(i*j for i,j in zip(e,t))
    diffs=[energy(t)-energy(f) for t in permutations(f)]
    assert min(diffs)==0 and diffs.count(0)==1
    print('Passive rearrangements',len(diffs),'ties at minimum',diffs.count(0))
if __name__=='__main__':main()
