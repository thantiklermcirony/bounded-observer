"""R351. Exact integers. Quarter wait, trit and intervention certificate."""
from itertools import combinations, permutations, product
from math import prod
if not __debug__: raise RuntimeError("Enable assertions.")
E=list(combinations(range(4),2))
B=[[int(i==v)-int(j==v) for v in range(4)] for i,j in E]
dot=lambda a,b:sum(x*y for x,y in zip(a,b,strict=True))
G=[[dot(u,v) for v in B] for u in B]
# Coordinates are bond x and site -i y. Matrix represents 4Q.
Q=[[4*int(i==j)-G[i][j] for j in range(6)]+[-2*a for a in B[i]] for i in range(6)]
Q+=[[2*r[i] for r in B]+[1]*4 for i in range(4)]
assert all(dot(u,v)==16*(i==j) for i,u in enumerate(Q) for j,v in enumerate(Q))
def step(x):return [dot(row,x) for row in Q]
def graph(S):
    deg=sorted(sum(i in E[k] for k in S) for i in range(4))
    return {(1,1,2,2):0,(1,1,1,3):1,(0,2,2,2):2}[tuple(deg)]
T=[set(s) for s in combinations(range(6),3) if graph(s)!=2]
assert len(T)==16
def mass(s,mults):
    return sum(prod(v for k,v in zip(s,mults) if k in t) for t in T)
# Coefficients in ascending powers of delta for det(4I+delta*G_M)/4.
poly=[(16,24,10,1),(16,24,9,1),(16,24,9,0)]
def run(e,f,g):
    a,b,d=G[e][f],G[e][g],G[f][g]
    c=-a*b*d
    z=graph((e,f,g))
    assert (0,-1,1)[z]==c
    assert a*a+b*b+d*d==2+c*c
    assert (12-a*a-b*b-d*d,8-2*(a*a+b*b+d*d)-2*c)==(poly[z][2],4*poly[z][3])
    X=[[int(i==e and col==0) for i in range(10)] for col in range(3)]
    ready=X[0]
    for t in range(1,17):
        X=[step(x) for x in X]
        if t in (2,4,8,9,13,14):
            for x in X:
                for k in [f,g]:x[k]*=-1
        D=4**t
        assert sum(dot(x,x) for x in X)==D*D
        if t==2:
            v=X[0]
            assert v[6:]==[0]*4
            assert sum(dot(v[:6],col)**2 for col in zip(*B))==2*(1-c)*D*D
            u=v
            for n in range(1,9):
                u=step(u)
                assert 2*dot(v,u)==D*D*4**n*(1+c+(1-c)*[1,0,-1,0][n%4])
        if t in (6,11):
            k=0 if t==6 else int(z!=0)
            assert 2*X[k][e]==(2*c if t==6 else 1+c)*D
            j=int(t==11)
            X[j][e],X[j+1][e]=X[j+1][e],X[j][e]
        label=0 if t<6 else int(z!=0) if t<11 else z
        assert dot(X[label],X[label])==D*D
    assert X[z]==[4**16*x for x in ready]
    return z
counts=[0]*3
for s in combinations(range(6),3):
    counts[graph(s)]+=1
    for p in permutations(s):z=run(*p)
    assert mass(s,[2]*3)==51-z
    for delta in range(-1,10):
        assert mass(s,[1+delta]*3)==sum(a*delta**k for k,a in enumerate(poly[z]))
    for u,v,w in product((1,2,3),repeat=3):
        # Independently compare determinant update with tree sum.
        A=[[4*int(i==j)+G[k][l]*(r-1) for j,l in enumerate(s)] for i,(k,r) in enumerate(zip(s,(u,v,w)))]
        (a,b,c),(d,e,f),(g,h,i)=A
        assert 4*mass(s,(u,v,w))==a*(e*i-f*h)-b*(d*i-f*g)+c*(d*h-e*g)
assert counts==[12,4,4]
print("16 quarters | 120/120 ordered triples | exact signal, memory and projection tests passed")
for z,name in enumerate(("path","star","triangle")):
    print(name,counts[z],"markings | trit",z,"| polynomial",poly[z],"| doubled",51-z)
cases=[(0,1,4),(0,5,1)]
assert all(run(*p)==0 for p in cases)
m=[mass(p,(2,2,1)) for p in cases]
assert m==[35,36]
print("220 equal-change and 540 unequal-change checks against all 16 trees")
print("Path counterexample | marks (01,02,13) vs (01,23,02) | factors (2,2,1) | masses",m)
