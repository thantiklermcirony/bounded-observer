"""Exact inertia of the reader's 12-site shell and an 8-site cube.
Integer sign symmetry blocks and fraction-free LDL leading minors.
"""
from itertools import combinations, permutations, product
from collections import Counter
if not __debug__:raise RuntimeError('Enable assertions')

def inertia(A):
    # Count negative pivots by changes of sign in the leading minors.
    prev=1
    count=0
    for k,T in enumerate(A):
        pivot=T[k]
        assert pivot,("zero pivot",k)
        count+=int(prev*pivot<0)
        for i in range(k+1,len(A)):
            row=A[i]
            rk=row[k]
            # Update the lower triangle using symmetry.
            for j in range(k+1,i+1):
                x,rem=divmod(row[j]*pivot-rk*A[j][k],prev)
                assert rem==0
                row[j]=x
        prev=pivot
    return count

def data(n):
    if n==8:
        v=list(product((-1,1),repeat=3))
        d=4
    else:
        v=sorted(set(p for a,b in product((-1,1),repeat=2) for p in permutations((0,a,b))))
        d=2
    edges=[(i,j) for i,j in combinations(range(n),2) if sum((x-y)**2 for x,y in zip(v[i],v[j]))==d]
    assert len(edges)==(12 if n==8 else 24)
    return v,edges

def terms(a,edges,shift,scale):
    # 4 S_i dot S_j = 2 swap_ij - I, integer weighted.
    diag=shift
    for i,j,w in edges:
        if ((a>>i)^(a>>j))&1:
            yield a^(1<<i)^(1<<j),2*w*scale
            diag-=w*scale
        else:
            diag+=w*scale
    yield a,diag

def verify(n,k,edges,shift,scale):
    v,_=data(n)
    orbits=[]
    words={i for i in range(1<<n) if i.bit_count()==k}
    dimension=len(words)
    size=16 if 2*k==n else 8
    permutations=[]
    for g in range(size):
        f=lambda p:tuple((-x if (g>>i)&1 else x) for i,x in enumerate(p))
        idx=[v.index(f(p)) for p in v]
        assert {(*sorted((idx[i],idx[j])),w) for i,j,w in edges}==set(edges)
        permutations.append(idx)
    while words:
        a=min(words)
        imgs=[]
        for g,idx in enumerate(permutations):
            z=sum(1<<idx[i] for i in range(n) if (a>>i)&1)
            if g&8:z^=(1<<n)-1
            imgs.append(z)
        words-=set(imgs)
        orbits.append(imgs)
    count=0
    ground=[]
    for h in range(size):
        where={}
        dim=0
        for orbit in orbits:
            vec=Counter()
            for g,z in enumerate(orbit):
                vec[z]+=(-1)**((h&g).bit_count())
            if vec[orbit[0]]==0:
                assert not any(vec.values())
                continue
            for z,val in vec.items():
                assert abs(val)==vec[orbit[0]]
                where[z]=(dim,1 if val>0 else -1)
            dim+=1
        count+=dim
        A=[[0]*dim for _ in range(dim)]
        for x,(i,a) in where.items():
            for y,c in terms(x,edges,shift,scale):
                if y in where:
                    j,b=where[y]
                    A[i][j]+=a*b*c
        assert all(A[i][j]==A[j][i] for i,j in combinations(range(dim),2))
        ground.extend([h]*inertia(A))
    assert count==dimension
    return ground

def test():
    v,edges=data(12)
    edges=[(i,j,1) for i,j in edges]
    for k in (6,5):
        H=verify(12,k,edges,43,2)
        print("shell k",k,"characters below -43/8",H)
        if k==6:assert len(H)==1 and (H[0]&7).bit_count()%2==1
        else:assert not H
    v,edges=data(8)
    diagonals=[(i,j) for i,j in combinations(range(8),2) if sum((x-y)**2 for x,y in zip(v[i],v[j]))==8]
    for g,threshold in [(0,45),(5,40),(9,35),(11,35),(15,36)]:
        # g/20 times the face diagonal. Cut at -threshold/10.
        E=[(i,j,20) for i,j in edges]+[(i,j,g) for i,j in diagonals]
        R=[verify(8,k,E,8*threshold,1) for k in (4,3)]
        print("cube g",g,"/20, characters below",-threshold,"/10",R)
        assert len(R[0])==1 and not R[1]

if __name__=='__main__':test()
