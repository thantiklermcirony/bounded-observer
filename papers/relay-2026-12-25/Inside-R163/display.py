"""Independent dense matrix reconstruction of both slider models."""
from math import pi,sin,cos,sqrt
from cmath import exp
from itertools import permutations
orders=['AABA','ABAA','BABB','BBAB'] # algebraic products
low=2*pi/3
high=2*pi
def mul(A,B):
    return [[sum(a*b for a,b in zip(row,col)) for col in zip(*B)] for row in A]
def hs(A,B):
    return sum(x.conjugate()*y for p,q in zip(A,B) for x,y in zip(p,q))/len(A)
def overlaps(A,B):
    M={'A':A,'B':B}
    W=[mul(mul(M[a],M[b]),mul(M[c],M[d])) for a,b,c,d in orders]
    assert all(abs(hs(x,x)-1)<1e-12 for x in W)
    return [hs(W[0],x) for x in W]
def pauli(t,E):
    c=cos(E*t)
    s=-1j*sin(E*t)/E
    d=s*sqrt(E*E-1)
    return overlaps([[c+d,s],[s,c-d]],[[c+d,-1j*s],[1j*s,c-d]])
A,B=(0,2,3,1),(1,2,0,3)
def act(a,p):return tuple(a[i] for i in p)
group=[(0,1,2,3)]
for v in group:
    for g in (A,B):
        if act(g,v) not in group:group.append(act(g,v))
assert len(group)==12
assert set(group)=={v for v in permutations(range(4)) if
    sum(x>y for i,x in enumerate(v) for y in v[i+1:])%2==0}
def basis(g):
    seen=set()
    for x in group:
        if x in seen:continue
        orb=(x,act(g,x),act(g,act(g,x)))
        seen.update(orb)
        for k in (-1,0,1):
            v={group.index(y):exp(1j*k*j*low)/sqrt(3) for j,y in enumerate(orb)}
            yield (low*k if k else (high if len(seen)<=6 else -high)),v
ba,bb=list(basis(A)),list(basis(B))
def evolve(t,family):
    M=[[0j]*12 for _ in range(12)]
    for energy,v in family:
        for i,u in v.items():
            for j,z in v.items():M[i][j]+=exp(-1j*t*energy)*u*z.conjugate()
    return M
def paths(t):
    a,b=pauli(t,low),pauli(t,high)
    I=[abs((2*x+y)/3)**2 for x,y in zip(a,b)]
    II=[abs(y)**2 for y in overlaps(evolve(t,ba),evolve(t,bb))]
    assert sum(I[1:])>=1/3-1e-12
    return I,II
if __name__=='__main__':
    for g,e in zip((A,B),(ba,bb)):
        M=evolve(1,e)
        for i,v in enumerate(group):
            for j,w in enumerate(group):
                assert abs(M[i][j]-int(v==act(g,w)))<1e-13
    for j in range(151):
        x,y=paths(j/100)
        if j in (0,50,100,150):
            print('Tick %.2f averages %.9f %.9f'%(j/100,sum(x[1:])/3,sum(y[1:])/3))
    print('151 settings, unitary word norms and both permutation endpoints. PASS.')
