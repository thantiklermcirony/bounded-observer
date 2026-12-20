"""Exact beam counts for MatterInput. Coordinates are energy then spatial momentum."""
from JointLaw import Q, S, D, reduce_rows, product, sg
def beam_rows(data):
    for u,q in data:
        b=[u[i]*u[j] for i,j in S]+[q*x for x in u]
        for r in [1,2,3]:
            yield {4*j+k: a*z for j,a in enumerate(b) for k,z in [(0,-u[r]),(r,u[0])] if a*z}
def beam(s):
 x,y,z=s
 p=x*x+y*y+z*z
 return [Q(16+p,16-p)]+[Q(8*a,16-p) for a in s]
def beamval(data):
 for u,q in data:
    yield dict(enumerate([u[i]*u[j] for i,j in S]+[q*x for x in u]))

vel=[(0,1,-2),(0,2,-2),(-1,-2,2),(1,2,-1),(1,-2,-2),(2,2,1),(1,2,2),(1,0,-2),
     (2,0,0),(-2,1,1),(-2,-1,-2),(1,0,0),(2,-2,0),(0,1,-1),(-1,1,-1),(0,-2,1),(-1,-1,0)]
data=[(beam(s),(-1)**i) for i,s in enumerate(vel)]
for u,q in data:
    assert sum(x*x*a for x,a in zip(u,sg))==1 and u[0]>0
arr=list(beam_rows(data))
for row in arr:
    for a in D:
        assert sum(row.get(4*S.index(tuple(sorted([a,b])))+b,0) for b in D)==0
    assert sum(row.get(4*(10+i)+i,0) for i in D)==0
def rank(A):return len(reduce_rows(A))
def restrict(A,n):return [{i:v for i,v in row.items() if i<n} for row in A]
T=rank(restrict(arr,40))
L=rank(arr)
M=rank(beamval(data))
assert (M,T,L)==(14,36,51)
print('Unit future velocities and both homogeneous balances verified.')
print('Value rank',M,'stress gradients',T,'joint gradients',L)
print('Delete one beam: ranks',sorted(set(rank(arr[:3*i]+arr[3*i+3:]) for i in range(17))))
print('A zero charge catalogue gives',rank(beamval([(x,0) for x,q in data])),'value slots.')
# A nonrelativistic projection is not being used. Verify forced acceleration
# for six independent constant fields on all seventeen velocities.
def force(u,q,a,b):
    v=[Q(0)]*4
    v[a]=q*sg[a]*u[b]
    v[b]=-q*sg[b]*u[a]
    return v
for (u,q),(a,b) in product(data,[(a,b) for a in D for b in D if a<b]):
    v=force(u,q,a,b)
    assert sum(sg[i]*u[i]*v[i] for i in D)==0
    # Normal coordinates: only time derivatives of velocity need be nonzero.
    ut=[x/u[0] for x in v]
    nt=-ut[0]/u[0]
    assert nt*u[0]+ut[0]==0
    for i in D:
        assert nt*u[0]*u[i]+ut[0]*u[i]+u[0]*ut[i]==v[i]
print('102 local force and continuity solutions. Finite tangent tests only.')

# Highest metric derivative written as a cube times a symmetric amplitude.
# Each test below is gauge insensitive since the input is algebraic curvature.
from JointLaw import ks,gravity_jet,ein,S
def grad_rows(mapping):
    for k,h in product(ks,S):
        V=mapping(gravity_jet(k,h))
        yield {4*i+j:a*b for i,a in enumerate(V) for j,b in enumerate(k) if a*b}
import random
rng=random.Random(43)
trial=[[rng.randrange(-2,3) for _ in range(20)] for j in S]
def extra(R):return [sum(a*b for a,b in zip(z,R)) for z in trial]
assert rank(grad_rows(ein))==36 and rank(grad_rows(extra))==40
print('Gradient ranks from cubics: Einstein 36, trial linear map of curvature 40.')
