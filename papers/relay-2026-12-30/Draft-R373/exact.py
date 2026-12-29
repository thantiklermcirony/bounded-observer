"""Exact rank certificates for pair-generator examples using the R372 integer solver.
All possible pairs are included in the rival. The known example is used to
generate test data. We stack counts one and two and optionally all counts.
"""
from itertools import combinations
from math import gcd

def rank(rows):
    """Sparse elimination over Q by integer operations and exact cancellation."""
    basis={}
    for row in rows:
        a={j:x for j,x in row.items() if x}
        while a:
            i=min(a)
            if i not in basis:
                g=gcd(*a.values())
                if a[i]<0:g=-g
                basis[i]={j:x//g for j,x in a.items()}
                break
            b=basis[i]
            g=gcd(a[i],b[i])
            p,q=b[i]//g,a[i]//g
            a={j:p*x for j,x in a.items()}
            for j,x in b.items():
                y=a.get(j,0)-q*x
                if y:a[j]=y
                elif j in a:del a[j]
    return len(basis)

def product_add(out,col,sign,h,b):
    # Add sign*h*b with h and b Gaussian integers.
    c=sign*(h[0]*b[0]-h[1]*b[1])
    d=sign*(h[0]*b[1]+h[1]*b[0])
    if c:out[0][col]=out[0].get(col,0)+c
    if d:out[1][col]=out[1].get(col,0)+d


def rows(n,k,kind):
    edges=list(combinations(range(n),2))
    m=len(edges)
    diag=1+n+m
    states=[sum(1<<v for v in C) for C in combinations(range(n),k)]
    index={s:j for j,s in enumerate(states)}
    if kind=="chain":
        # 100 H from pairs.true_h modulo the additive constant.
        fields=[-26*i-10*((i>0)+(i+1<n)) for i in range(n)]
        density=[20 if j==i+1 else 0 for i,j in edges]
        hops=[(70+10*i,10*(i+1)) if j==i+1 else (0,0) for i,j in edges]
    elif kind=="site":
        fields=[1]+[0]*(n-1)
        density=[0]*m
        hops=[(0,0)]*m
    else:
        # A site permutation, or the sum of all transpositions.
        fields=[0]*n
        hops=[]
        density=[]
        for i,j in edges:
            h=int(kind=='sum' or (i,j)==kind)
            fields[i]-=h
            fields[j]-=h
            density.append(2*h)
            hops.append((h,0))
    one=(1,0)
    # H and the symbolic candidate B by matrix rows.
    H=[{} for _ in states]
    B=[{} for _ in states]
    for row,s in enumerate(states):
        pop=[s>>i&1 for i in range(n)]
        occ=[pop[i]*pop[j] for i,j in edges]
        D={i:1 for i,x in enumerate([1]+pop+occ) if x}
        energy=sum(x*y for x,y in zip(fields+density,pop+occ))
        H[row][row]=(energy,0)
        B[row][row]=[(i,one) for i in D]
        for j,(u,v) in enumerate(edges):
            if pop[u]==pop[v]:continue
            col=index[s^(1<<u)^(1<<v)]
            direction=pop[u]-pop[v]
            x,y=hops[j]
            H[row][col]=(x,direction*y)
            B[row][col]=[(diag+2*j,one),(diag+2*j+1,(0,direction))]
    equations=[]
    for i in range(len(states)):
        # Anti-Hermitian commutator. Its upper triangle suffices.
        line={}
        for l,h in H[i].items():
            for j,terms in B[l].items():
                if j<i:continue
                target=line.setdefault(j,({},{}))
                for col,b in terms:product_add(target,col,1,h,b)
        for l,terms in B[i].items():
            for j,h in H[l].items():
                if j<i:continue
                target=line.setdefault(j,({},{}))
                for col,b in terms:product_add(target,col,-1,h,b)
        for j,(re,im) in line.items():
            if i==j:assert not any(re.values())
            if re:equations.append(re)
            if im:equations.append(im)
    return equations

def nullities(n,kinds):
    p=1+n+3*n*(n-1)//2
    mat=[[r for h in kinds for r in rows(n,k,h)] for k in range(1,n)]
    one=p-rank(mat[0])
    two=p-rank(mat[1])
    both=p-rank(mat[0]+mat[1])
    full=p-rank([r for m in mat for r in m])
    assert full==both
    return one,two,both,full

if __name__=="__main__":
    print("Nullities include the three central directions I, Q, Q squared")
    print("n  commutation required with    k=1   k=2   joint  all")
    for n in [5,6,7]:
        for label,kinds,target in [
                ("open chain",["chain"],4),
                ("chain and site",["chain","site"],3),
                ("adjacent swaps",[(i,i+1) for i in range(n-1)],4),
                ("sum of swaps",["sum"],None)]:
            dims=nullities(n,kinds)
            print(f"{n}  {label:24}",*(f"{i:5d}" for i in dims))
            if target:
                assert dims[-1]==target
            else:
                assert dims[-1]>=3+n*(n-1)//2
    print("All rational ranks passed, including the larger all-pair rival spaces.")
