"""Independent linear test at the normalized vacuum for two scalars and one gauge pair.

The rank computed modulo 1009 is a lower bound for rank over Q or R since
the original matrix has integer entries. A separate exact witness supplies
two cubic null vectors. No individual scalar/gauge decoupling is imposed.
"""
from itertools import combinations_with_replacement as multi
from math import comb

N,prime=14,1009
def q(a):return a
def k(a,i):return 2+3*a+i
def gauge(b,i):return 8+3*b+i
def vec(index,c=1):return {index:c}
def spatial(indices,v):return {indices(i):v[i] for i in range(3) if v[i]}
def basis(n):
    for a in range(2):
        yield vec(q(a))
        yield spatial(lambda i:k(a,i),n)
    i=next(i for i in range(3) if n[i])
    for b in range(2):
        for j in range(3):
            if j!=i:
                yield {gauge(b,j):n[i],gauge(b,i):-n[j]}
def epsilon(i,j,l):
    return (j-i)*(l-i)*(l-j)//2
def K(v,n):
    w={}
    for a in range(2):
        w[q(a)]=sum(n[i]*v.get(k(a,i),0) for i in range(3))
        for i in range(3): w[k(a,i)]=n[i]*v.get(q(a),0)
    for b in range(2):
        for j in range(3):
            w[gauge(b,j)]=sum(epsilon(i,j,l)*n[i]*(1-2*b)*v.get(gauge(1-b,l),0)
                                for i in range(3) for l in range(3))
    return {i:c for i,c in w.items() if c}
normals=[(1,0,0),(0,1,0),(0,0,1),(1,1,0),(1,0,1),(0,1,1)]
# Apply the full mixed active equation W(a,Kb) + W(Ka,b) = 0.
def pairs():
    for n in normals:
        for a,b in multi(list(basis(n)),2):
            row={}
            for v,w in ((a,K(b,n)),(K(a,n),b)):
                for i,x in v.items():
                    for j,y in w.items():
                        key=tuple(sorted((i,j)))
                        row[key]=row.get(key,0)+x*y
            yield {p:x for p,x in row.items() if x}
def equations(degree):
    for row in pairs():
        if not row:continue
        for other in multi(range(N),degree-2):
            yield {tuple(sorted(p+other)):x for p,x in row.items()}
def reduce_row(row,pivots):
    while row:
        head=min(row)
        a=row[head]%prime
        if not a:
            del row[head]
            continue
        if head not in pivots:
            inv=pow(a,-1,prime)
            pivots[head]={k:v*inv%prime for k,v in row.items() if v%prime}
            return
        for k,v in pivots[head].items():
            w=(row.get(k,0)-a*v)%prime
            if w:row[k]=w
            else:row.pop(k,None)
def witness(b):
    # Derive two third derivatives from q_A k^B.R_AB V + V.Omega.
    R=[int(j==b) for j in range(2)]
    L=[R[1],-R[0]]
    t={}
    for i in range(3):
        for a in range(2):
            t[tuple(sorted((q(a),k(1-a,i),gauge(b,i))))]=1-2*a
        for j in range(3):
            for l in range(3):
                for g in range(2):
                    t[tuple(sorted((gauge(g,i),k(0,j),k(1,l))))]=epsilon(i,j,l)*L[g]
    return t
witnesses=[witness(b) for b in (0,1)]
assert [[t.get((0,k(1,0),gauge(b,0)),0) for b in (0,1)] for t in witnesses]==[[1,0],[0,1]]
for degree,expected in ((3,2),(4,0)):
    pivots={}
    for row in equations(degree):
        if degree==3:
            for t in witnesses:
                assert sum(t.get(key,0)*c for key,c in row.items())==0
        reduce_row(row,pivots)
    size=comb(N+degree-1,degree)
    print("Order",degree,"columns",size,"modular rank",len(pivots),"nullity over reals <=",size-len(pivots))
    assert size-len(pivots)==expected
print("Two independent cubic witnesses checked over the integers. Real nullities 2 and 0.")
