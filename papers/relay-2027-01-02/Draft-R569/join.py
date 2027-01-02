"""Walk actual darts, then test the normalized sector inequalities exactly."""
from math import comb
from itertools import combinations
from fractions import Fraction as F
if not __debug__:raise RuntimeError('Enable assertions')
def faces(U):
    N=len(U[0])
    inv=[[0]*N for _ in U]
    for j,row in enumerate(U):
        for a,b in enumerate(row):inv[j][b]=a
    maps=U+inv
    # Dart type k carries color k mod 3. Switch sides at every step.
    tours=[maps[j] for j in (0,4,2,3,1,5)]
    seen=[bytearray(N) for _ in range(6)]
    nontrivial=[]
    count=0
    for a in range(N):
        if seen[0][a]: continue
        k,x,size=0,a,0
        while not seen[k][x]:
            seen[k][x]=1
            x=tours[k][x];k=(k+1)%6;size+=1
        assert k==0 and x==a and size%6==0
        count+=1
        if size!=6:nontrivial.append(size)
    assert sum(map(sum,seen))==6*N
    assert count==N-(2 if nontrivial else 0)
    return tuple(nontrivial)
def check(d,N):
    shifts=[2**j-1 for j in range(d)]
    assert len({(x-y)%N for x in shifts for y in shifts if x!=y})==d*(d-1)
    U=[[(a+t)%N for a in range(N)] for t in shifts]
    groups=list(combinations(range(d),3))
    for g in groups:assert not faces([U[j] for j in g])
    R=comb(d-1,2);near=far=0
    for i in range(d):
        diffs={(shifts[j]-shifts[k])%N for j in range(d) for k in range(d)
               if i!=j and i!=k and j!=k}
        active=[g for g in groups if i in g]
        for a,b in combinations(range(N),2):
            U[i][a],U[i][b]=U[i][b],U[i][a]
            rows=[faces([U[j] for j in g]) for g in active]
            U[i][a],U[i][b]=U[i][b],U[i][a]
            hit=int((b-a)%N in diffs)
            assert rows.count((18,))==hit and rows.count((12,12))==R-hit
            near+=hit;far+=1-hit
    assert near==d*N*R and far==d*(comb(N,2)-N*R)
    print('N',N,'d',d,'adjacent',near,'other',far,'face deficit',2*R)
for d in (3,4,5):check(d,31)
cases=0
for b in range(1,8):
    for x in range(1,8):
        for y in range(1,8):
            # Raw weights 1, x, y with multiplicities 1, 2 and 3.
            Z=lambda k:1+2*x**(b*k)+3*y**(b*k)
            p=F(Z(2),Z(1)**2);q=F(Z(3),Z(1)**3)
            assert p*p<=q and q*q<=p**3 and p<=1
            for R in (1,3,6):
                f=p**(2*R);a=q*p**(2*R-2)
                assert f<=a and a**(4*R)<=f**(4*R-1)
                cases+=1
print(cases,'exact weighted comparisons')
# A positive rank-one moment sequence need not be an ordinary trace.
p=lambda k:F(2)**(k-1)
assert p(1)*p(3)==p(2)**2 and p(3)**2>p(2)**3
# R567 diagnostic b = .3 log N and c = 59/30 log N.
assert 3*(F(59,30)-F(3,10))==5
print('The tuned three-cycle factor is N^5. Its normalized two-by-two minor is negative.')
