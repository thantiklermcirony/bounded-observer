"""Exact R516 sampling radii. No LP solver or external input required."""
if not __debug__:
    raise RuntimeError("Enable assertions.")
from fractions import Fraction as Q
from itertools import product,combinations
rows=[(1,0,0),(0,1,0),(0,0,1),(-12,3,4),(-3,-4,0),(3,0,-4)]
u=[tuple(Q(v,d) for v in row) for row,d in zip(rows,[1,1,1,13,5,5])]
H=[[(1+sum(x*y for x,y in zip(r,s)))/2 for s in u] for r in u]
edges=list(combinations(range(6),2))

# Distributions found by linear programming. Only the rational certificates matter.
binary={"000011":14,"000110":20,"000111":3,"001110":36,"010101":18,
        "010110":2,"011100":17,"011110":20}
ternary={"000000":244,"000011":85,"000111":373,"001010":163,"001110":1163,
         "010102":68,"010112":146,"010120":536,"010221":576,"011100":936,"011110":390}
def triangle(A):
    return A[1][3]+A[3][4]-A[1][4]-1
def binarycycle(A):
    return A[1][3]-A[0][3]-A[0][4]-A[1][4]
def observed(s):
    return [[int(x==y) for y in s] for x in s]
assert all(triangle(observed(v))<=0 for v in product(range(6),repeat=6))
assert all(binarycycle(observed(v))<=0 for v in product(range(2),repeat=6))
assert triangle(H)/3==Q(1,15) and binarycycle(H)/4==Q(9,130)
for counts,k,low in [(binary,2,Q(9,130)),(ternary,3,Q(1,15))]:
    total=sum(counts.values())
    p={s:Q(n,total) for s,n in counts.items()}
    assert all(len(s)==6 and max(map(int,s))<k for s in p)
    print(k,"labels. Reference denominator",total)
    print(" ".join(s+"="+str(n) for s,n in counts.items()))
    maxerr=Q(0)
    for i,j in edges+[(i,i) for i in range(6)]:
        g={s:int(s[i]==s[j]) for s in p}
        m=sum(p[s]*g[s] for s in p)
        h=H[i][j]
        if i==j:
            assert h==m==1
            q=p
        else:
            assert 0<m<1
            q={s:p[s]*(h/m if g[s] else (1-h)/(1-m)) for s in p}
        assert min(q.values())>=0 and sum(q.values())==1
        assert sum(q[s]*g[s] for s in p)==h
        tv=sum(abs(q[s]-p[s]) for s in p)/2
        assert tv==abs(h-m)<=low
        maxerr=max(maxerr,tv)
        if (i,j)==(1,2):
            assert sum(q[s]*Q(1+g[s]**2,2) for s in p)==Q(3,4)
    assert maxerr==low
    print("All 21 targets matched. Maximum total variation =",maxerr)
print("Sharp binary and general sampling radii verified.")

# Fixed-horizon test. Exact integer tails for the first feasible single cutoff.
lo=hi=1
p0=p1=1
k=1
# Keep the smallest cutoff k with null upper tail <= 5%.
# lo,hi are upper-tail numerators at k. p0,p1 are mass numerators at k-1.
lo=hi=0
den0=den1=1
for n in range(1,5001):
    den0*=3
    den1*=10
    lo=3*lo+2*p0
    hi=10*hi+7*p1
    # update masses at k-1 for bin(n,p)
    p0=p0*n//(n+1-k)
    p1=p1*n*3//(n+1-k)
    if 20*lo>den0:
        p0=p0*2*(n+1-k)//k
        p1=p1*7*(n+1-k)//(3*k)
        lo-=p0
        hi-=p1
        k+=1
    assert 20*lo<=den0<20*(lo+p0)
    if 20*(den1-hi)<=den1:
        break
else:
    raise AssertionError("Increase search range")
from math import comb
assert lo==sum(comb(n,j)*2**j for j in range(k,n+1))
assert hi==sum(comb(n,j)*7**j*3**(n-j) for j in range(k,n+1))
print("First nonrandomized count cutoff with both bounds at most 5%:",k,"of",n)
print("Null upper tail %.10f. Target lower tail %.10f."%(lo/den0,(den1-hi)/den1))
