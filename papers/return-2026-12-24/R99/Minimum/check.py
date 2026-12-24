"""Exact 5 by 5 projected rank certificate and one fixed six-coordinate readout.
Python 3.9+, standard library. No network, no randomization.
"""
from pathlib import Path
from fractions import Fraction as Q
from math import factorial,sqrt
import re, runpy
if not __debug__: raise RuntimeError("Please enable assertions")
here=Path(__file__).resolve().parent
hw=runpy.run_path(str(here.parent/'Earlier/R98/Hardware/check.py'))
r=hw['load']()
f=hw['F']
N=1024
keys=[x+g+y for g in ('Gi','Iz') for x in f for y in f]
assert len(keys)==len(set(keys))==72
C={t:[[v[x+g+y] for y in f] for g in ('Gi','Iz') for x in f] for t,v in r.items()}
def dot(x,y):
    assert len(x)==len(y)
    return sum(a*b for a,b in zip(x,y))
def prod(A,B):
    return [[dot(x,y) for y in zip(*B)] for x in A]
def diff(n,k):
    return [int(i==k)-int(i==k+3) for i in range(n)]
L=[diff(12,k) for k in (0,1,2,6)]+[[1]*6+[-1]*6]
R=[diff(6,k) for k in (0,1,2)]+[[1,0,0,1,0,0],[0,1,1,0,1,1]]
def diag(Q):
    return [[s*(i==j) for i,s in enumerate(Q)] for j in range(len(Q))]
dr=[2,2,2,2,4]
assert prod(L,list(zip(*L)))==diag([2,2,2,2,12]) and all(sum(row)==0 for row in L)
assert prod(R,list(zip(*R)))==diag(dr)
def A(t):
    return prod(prod(L,C[t]),list(zip(*R)))
lean=(here/'Minimum.lean').read_text(encoding='utf8')
literal=lean.split('!![',1)[1].split(']',1)[0]
assert A(500)==[[int(n) for n in row.split(',')] for row in literal.split(';')]
assert '98304*(2*(v 0^2+v 1^2+v 2^2+v 3^2)+4*v 4^2)' in lean
assert '6*(x 0^2+x 1^2+x 2^2+x 3^2)+x 4^2' in lean
assert 98304==32*3*N
print("500 ns projected counts, match Lean")
for row in A(500): print(*row)
def positive(B):
    # Fraction-free elimination. All strict positive leading minors iff positive definite.
    last=1
    while B:
        p=B[0][0]
        if p<=0:return False
        def cell(i,j):
            q,m=divmod(p*B[i][j]-B[i][0]*B[0][j],last)
            assert not m
            return q
        idx=range(1,len(B))
        B=[[cell(i,j) for j in idx] for i in idx]
        last=p
    return True
def score(t):
    a=A(t)
    G=prod(prod(list(zip(*a)),diag([6,6,6,6,1])),a)
    def exceeds(k):
        return positive([[100000*x-3*N*dr[j]*k*(i==j) for j,x in enumerate(row)]
                         for i,row in enumerate(G)])
    lo,hi=-1,10**10
    assert exceeds(lo) and not exceeds(hi)
    while hi-lo>1:
        m=(lo+hi)//2
        if exceeds(m):lo=m
        else:hi=m
    return lo
def upper_squared(dim,cut,tests):
    # Upper bound by truncating the positive exponential in the denominator.
    assert cut>dim
    return tests**2*Q(cut,dim)**dim / sum(Q((cut-dim)**j,factorial(j)) for j in range(240))
print('39 tables, simultaneous bounds')
for d,z,m,b in [(5,32,39,5541),(72,152,39,80),(20,85,36,1),(72,152,1,3)]:
    h=upper_squared(d,z,m)
    assert h<Q(b,10**6)**2
    print(f'd={d:2d} threshold {z:3d} x{m:2d}  risk < {b/10**6:.6f}')
print("ns   T lower (upper = lower + .00001)     common-model scaled squared residual")
# w(h) enforces one shared relation for every row across all 39 times.
# Learn h on the first four delays by minimum unweighted residual.
v=[0,-1,1,0,-1,1]
u=[1,0,0,1,-1,-1]
train=[row for t in sorted(C)[:4] for row in C[t]]
h=-Q(sum(dot(row,v)*dot(row,u) for row in train),sum(dot(row,u)**2 for row in train))
k=round(1/h)
assert k==30
w=[a*k+b for a,b in zip(v,u)]
den=dot(w,w)
s={}
finite=[]
pool=[0]*12
for t in sorted(C):
    e=[dot(row,w) for row in C[t]]
    pool=[a+b for a,b in zip(e,pool)]
    H=[[x*den-ew*j for x,j in zip(row,w)] for row,ew in zip(C[t],e)]
    assert all(dot(row,w)==0 for row in H)
    finite.extend([Q(x,N*den) for row in H for x in row])
    # A single effect per column. Reconstruct column 4 using the other five.
    for row in H:
        assert sum(row[j]*w[j] for j in (0,1,2,3,5))==-w[4]*row[4]
    r2=Q(4*dot(e,e),N*den)
    assert r2<17
    s[t]=score(t)
    print(f'{t:4d} {s[t]/100000:14.5f}                           {float(r2):7.4f}')
assert min(finite)>0 and max(finite)<1
assert [t for t in sorted(s) if s[t]>=3200000]==[500]
assert 85*100000<sum(list(s.values())[:4])
print('T first 4 sum above',sum(list(s.values())[:4])/1e5)
print(f'h={h}, inverse rounded to {k}, common normal',w)
print('Projected range',float(min(finite)),float(max(finite)))
pooled=Q(4*dot(pool,pool),len(C)*N*den)
assert pooled<13
print(f'Scaled pooled squared residual {float(pooled):.6f}')
# A retrospective missing-column test, distinct from the full projection.
def assess(w):
    target=4
    u=-w[target]
    ss=[]
    clipped=0
    for t in sorted(C)[4:]:
        for row in C[t]:
            v=dot(w,row)+u*row[target]
            clipped+=int(not 0<=v<=N*u)
            ss.append((min(N*u,max(0,v))-u*row[target])**2)
    return sqrt(sum(ss)/len(ss))/(N*u),clipped
print('420 missing-column forecasts, clipped RMS and clipping count')
for label,norm in [('trained',w),('symmetric',v)]:
    err,n=assess(norm)
    print(label,f'{err:.7f}',n)
print('Bounds apply to fixed designs. The hyperplane choice is exploratory.')
