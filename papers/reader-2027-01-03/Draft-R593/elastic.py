"""Exact one-mass bank and reversible periodic controller. No dependencies."""
from fractions import Fraction as F
from itertools import combinations, combinations_with_replacement as cr, product
from math import prod
from collections import Counter

P=((3,-2,0,-2),(2,-1,-1,-1),(2,-1,-1,1),(2,-1,1,-1),
   (2,-1,1,1),(3,0,-2,2),(1,0,0,0),(2,1,-1,1),(2,1,1,-1),
   (2,1,1,1),(3,2,2,0))
B=((0,6,7,9),(1,2,6,10),(1,2,8,9),(1,3,7,9),(1,4,7,8),
   (2,3,7,8),(3,5,6,8))
paths=((2,3,0),(2,1),(2,),(2,3),(2,4),(2,5),(2,5,6))
axes=((1,1),(2,2),(3,3),(1,2),(1,3),(2,3))
zero=(1,0,0,0)
def dot(x,y):
    return sum(a*b for a,b in zip(x,y))
def det(A):
    A=[list(map(F,r)) for r in A]
    ans=F(1)
    for i in range(len(A)):
        k=next((k for k in range(i,len(A)) if A[k][i]),None)
        if k is None:return F(0)
        if i!=k:
            A[k],A[i]=A[i],A[k]
            ans=-ans
        ans*=A[i][i]
        for j in range(i+1,len(A)):
            z=A[j][i]/A[i][i]
            A[j]=[b-z*a for a,b in zip(A[i],A[j])]
    return ans
def inverse(A):
    d=det(A)
    return [[(-1)**(i+j)*det([r[:j]+r[j+1:] for r in A[:i]+A[i+1:]])/d
             for i in range(6)] for j in range(6)]
def tensor(u,n):
    return [sum(F(P[i][a]*P[i][b],dot(n,P[i])) for i in u) for a,b in axes]
def contrast(n):
    ref=tensor(B[0],n)
    return [[q-b for q,b in zip(tensor(u,n),ref)] for u in B[1:]]
def charge(u):
    return tuple(map(sum,zip(*(P[i] for i in u))))
def sq(v):
    return v[0]**2-dot(v[1:],v[1:])
def check_bank():
    assert all(sq(v)==1 for v in P)
    assert all((6*x)%p[0]==0 for p in P for x in p[1:])
    assert all(charge(u)==(8,0,0,0) for u in B)
    allB=[u for u in combinations(range(11),4) if charge(u)==(8,0,0,0)]
    assert set(B)==set(allB)
    print('Exactly 7 binary states with four carriers and charge (8,0,0,0)')
    for u in B:print(u,'6S',list(map(int,[6*v for v in tensor(u,zero)])))
    mult=[-1,1,2,2,-1,-1,-5,1,1,2,-1]
    A=[[p[i]*p[j] for i,j in cr(range(4),2)] for p in P]
    assert [dot(mult,c) for c in zip(*A)]==[0]*10
    assert [dot(mult,c) for c in zip(*P)]==[2,0,0,0]
    assert [det([row+[p[j]] for row,p in zip(A,P)]) for j in range(4)]==[2**17,0,0,0]
    D=contrast(zero)
    assert det(D)==-F(128,27)
    print('det D',det(D),'augmented drifts',2**17,0,0,0)
    I=inverse(D)
    assert all(dot(r,c)==int(i==j) for i,r in enumerate(D) for j,c in enumerate(zip(*I)))
    K=[[-sum(r)]+r for r in I]
    norms=[sum(map(abs,c)) for c in zip(*K)]
    assert norms==[3,3,4,4,3,4,3]
    assert all(sum(x for x in row)==0 for row in K)
    print('Allocation gains',list(map(int,norms)),'centred box radius',1/(7*max(norms)))
    x=[1,1,1,1,1,-1]
    u=[dot(x,c) for c in zip(*K)]
    assert sum(map(abs,u))==sum(norms)==24
    noise=[[-(1 if v>0 else -1)*F(w,24) for w in x] for v in u]
    perturbed=[[a+b for a,b in zip(tensor(br,zero),err)] for br,err in zip(B,noise)]
    assert all(dot(u,c)==0 for c in zip(*perturbed))
    assert det([[a-b for a,b in zip(r,perturbed[0])] for r in perturbed[1:]])==0
    print('Sharp independent pressure error threshold',F(1,24),'with exact rank-loss witness')
    count=0
    for tilt in product(range(-2,3),repeat=3):
        s=sum(t*t for t in tilt)
        n=tuple(F(x,16-s) for x in (16+s,*(8*t for t in tilt)))
        assert sq(n)==1
        A0=[[v[i]+tilt[i-1]*F(8*v[0]+2*dot(tilt,v[1:]),16-s)
            for i in range(1,4)] for v in P]
        PP=[(dot(n,v),*u) for v,u in zip(P,A0)]
        assert all(sq(v)==1 for v in PP)
        def row(t):
            return [sum(F(PP[i][a]*PP[i][b],PP[i][0]) for i in t) for a,b in axes]
        Dn=[[x-y for x,y in zip(row(t),row(B[0]))] for t in B[1:]]
        assert det(Dn)==-(2**14)*n[0]/prod(v[0] for v in PP)
        count+=1
    print('Proper boosts checked',count)
    for Q in range(1,6):
        values=[F(1,u)+F(1,v) for u,v in cr(range(1,Q+1),2)]
        assert len(set(values))==len(values)
    print('No reciprocal pair exchange for ticks 1 through 5')
def mask(u):
    return sum(1<<i for i in u)
def route(x,j,rev=False):
    path=paths[j][::-1] if rev else paths[j]
    for r,s in zip(path,path[1:]):
        v=mask(set(B[r])-set(B[s]))
        w=mask(set(B[s])-set(B[r]))
        assert v.bit_count()==w.bit_count()==2
        if (x&(v|w)) in (v,w):
            x^=v|w
    return x
def inventory(x):
    return tuple(i for i in range(11) if (x>>i)&1)
def transport():
    for j in range(7):
        assert route(mask(B[2]),j)==mask(B[j])
        for x in range(2048):
            y=route(x,j)
            assert route(y,j,True)==x and x.bit_count()==y.bit_count()
            assert charge(inventory(y))==charge(inventory(x))
    print('Local gate, 14336 cases conserved and reversed')
    L=11
    points=list(product(range(L),repeat=3))
    def move(x,i):
        return tuple((a+6*b//P[i][0])%L for a,b in zip(x,P[i][1:]))
    commands={x:(x[0]**2+2*x[1]+3*x[2])%7 for x in points}
    initial={x:mask(B[2]) for x in points}
    h=initial.copy()
    for tick in range(4*L):
        if tick%L==0:
            reverse=(tick//L)%2==1
            for x in points:
                h[x]=route(h[x],commands[x],reverse)
                assert h[x]==mask(B[2 if reverse else commands[x]])
                # The extra packet carries the local clock and command.
                assert charge(inventory(h[x])+(6,))==(9,0,0,0)
        g=dict.fromkeys(points,0)
        counts=Counter()
        for x,m in h.items():
            for i in inventory(m):
                g[move(x,i)]|=1<<i
                counts[i]+=1
        assert sum(counts.values())==4*L**3
        assert [sum(counts[i]*P[i][k] for i in counts) for k in range(4)]==[8*L**3,0,0,0]
        h=g
    assert h==initial and len(set(commands.values()))==7
    print('11^3 sites, 44 ticks, 2 cycles, 7 commands, reset exactly')
if __name__=='__main__':
    check_bank()
    transport()
