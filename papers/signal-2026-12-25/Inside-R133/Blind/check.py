"""Exact charge comparisons. No physical observations."""
from fractions import Fraction as Q
from itertools import combinations_with_replacement as multisets, product

if not __debug__:
    raise RuntimeError("Use Python with assertions enabled")

beta=(1,-4,6,-4,1)
def dot(x,y):
    assert len(x)==len(y)
    return sum(a*b for a,b in zip(x,y))

def rows(d,k):
    counts=[tuple(w.count(i) for i in range(d)) for w in multisets(range(d),k)]
    return {tuple(a-b for a,b in zip(x,y)) for x in counts for y in counts}

def mass(row):
    assert sum(row)==0
    return sum(max(0,x) for x in row)

E=(0,128,16384,2097152,8290816)
for k in [7,8]:
    tests=rows(5,k)
    for u in (-1,0,1):
        state=E[:-1]+(E[-1]+u,)
        assert dot(state,beta)==u
        hits={r for r in tests if any(r) and dot(state,r)==0}
        assert hits==({beta,tuple(-i for i in beta)} if k==8 and u==0 else set())
    print("At most",k,"pairs,",len(tests),"rows including zero.",
          "Visible on the zero model:",int(k==8))

for k in (2,3,4):
    shell=rows(6,k)
    candidates=sorted(r for r in shell if r[5]>0)
    assert beta+(0,) not in shell
    possible=False
    for r,s in product(candidates,repeat=2):
        a=r[0]*s[5]-s[0]*r[5]
        if a<=0:
            continue
        if all(r[j]*s[5]-s[j]*r[5]==a*beta[j] for j in range(1,5)):
            possible=True
            break
    assert possible==(k==4)
    print("One auxiliary,",k,"pairs,",len(candidates),
          "auxiliary-positive rows. Can isolate the stencil:",possible)

def combine(coeff,tests):
    return tuple(dot(coeff,tuple(c)) for c in zip(*tests))

two=((1,0,0,0,1,-2,0),(0,0,1,0,0,1,-2),(0,-1,1,-1,0,0,1))
one=((1,0,0,0,1,-2),(0,-2,3,-2,0,1))
assert combine((1,2,4),two)==beta+(0,0) and max(map(mass,two))==2
assert combine((1,2),one)==beta+(0,) and max(map(mass,one))==4
for errors in product(range(-1,2),repeat=3):
    assert abs(dot((1,2,4),errors))<=7
print("Two auxiliaries need two pairs. Three residuals of size 1 give at most 7.")

# A scalar represented as an integer plus an integer times sqrt(2).
squares=(0,1,4,9,16,25)
tag=(0,0,0,0,1,0)
tested=rows(6,4)
for row in tested:
    p,q=dot(row,squares),dot(row,tag)
    hit1=(p,q)==(0,0)
    hit2=(p,-q)==(0,0)
    assert hit1==hit2==(p==0 and q==0)
assert dot(beta,squares[:5])==0 and dot(beta,tag[:5])==1
print("Opposite signs, equal symbolic coincidences in",len(tested),"rows.")

def follow(j,D,length):
    v=Q(0)
    start=j
    for n in range(1,length+1):
        b=int(2*j>=D)
        j=2*j-b*D
        v+=Q(b,2**n)
        assert Q(start,D)==v+Q(j,D*2**n)
    return v,j

n=0
for D in range(1,81):
    for j in range(D+1):
        v,tail=follow(j,D,10)
        assert 0<=Q(j,D)-v<=Q(1,1024)
        n+=1
print("Ten transitions on",n,"ladder starts verified by exact fractions.")
for u in (-1,0,1):
    launches=(0,1,4,9,16+u)
    decoded=[follow(x,32,5) for x in launches]
    assert all(t==0 for _,t in decoded)
    assert dot([x for x,_ in decoded],beta)==Q(u,32)
    print("Five binary comparisons per label with endpoint tail. 4R / span =",Q(u,32))

for D in range(3,36,2):
    for k in (D-1,D):
        rset=rows(3,k)
        p={r for r in rset if dot(r,(0,1,D))==0}
        q={r for r in rset if dot(r,(0,2,D))==0}
        assert (p==q)==(k<D)
print("Three-label recovery is sharp on the 17 odd spans from 3 to 35.")

# Exhaust all pairs of independent relations of mass at most two on four labels.
from itertools import combinations
from math import gcd
pool=sorted(rows(4,2))
tested_graphs=0
span=0
for u,v in combinations(pool,2):
    w=[0]+[u[i]*v[j]-u[j]*v[i] for i,j in [(2,3),(3,1),(1,2)]]
    g=gcd(*w)
    if g==0:
        continue
    assert dot(w,u)==dot(w,v)==0
    D=(max(w)-min(w))//g
    assert 1<=D<=4
    span=max(span,D)
    left,right=w.index(min(w)),w.index(max(w))
    i,j=sorted({0,1,2,3}-{left,right})
    det=u[i]*v[j]-u[j]*v[i]
    assert abs(det)==g*D
    for a,b in product((-1,1),repeat=2):
        yi,yj=Q(a*v[j]-b*u[j],det),Q(b*u[i]-a*v[i],det)
        assert max(abs(yi),abs(yj))<=Q(4,D)
    tested_graphs+=1
assert span==4
print(tested_graphs,"independent four-label graphs. Largest primitive span =",span)
