"""Recover mass and predict hidden relative readings using rational arithmetic.
All tables are synthetic. No third party packages."""
from fractions import Fraction as F
from itertools import product, combinations
from random import Random

def dot(a,b):
    return sum(x*y for x,y in zip(a,b,strict=True))

def mul(A,x):
    return [dot(row,x) for row in A]

def inverse(A):
    n=len(A)
    aug=[list(map(F,row))+[F(i==j) for j in range(n)] for i,row in enumerate(A)]
    for i in range(n):
        j=next((j for j in range(i,n) if aug[j][i]),None)
        if j is None:raise ValueError("dependent anchors")
        aug[i],aug[j]=aug[j],aug[i]
        p=aug[i][i]
        aug[i]=[x/p for x in aug[i]]
        for j in range(n):
            if j!=i:
                aug[j]=[x-aug[j][i]*y for x,y in zip(aug[j],aug[i])]
    return [row[n:] for row in aug]

def psd_rank(A):
    A=[list(map(F,row)) for row in A]
    n=0
    while A:
        if any(row[i]<0 for i,row in enumerate(A)):raise ValueError("negative diagonal")
        p=next((i for i,row in enumerate(A) if row[i]>0),None)
        if p is None:
            if any(any(row) for row in A):raise ValueError("indefinite block")
            return n
        keep=[i for i in range(len(A)) if i!=p]
        A=[[A[i][j]-A[i][p]*A[p][j]/A[p][p] for j in keep] for i in keep]
        n+=1
    return n

def recover(D,anchors):
    """Input is a symmetric distance-cost table with zero diagonal.
    Index 0 is the reference. None denotes a withheld non-anchor entry.
    Requires measured rows from 0 and all anchors, including to new states."""
    n=len(D)
    A=list(anchors)
    if not A or len(set(A))!=len(A) or any(not 0<i<n for i in A):
        raise ValueError("invalid anchors")
    if not all(len(row)==n for row in D):raise ValueError("shape")
    for i,row in enumerate(D):
        if row[i]!=0:raise ValueError("self cost")
        for j,x in enumerate(row):
            if x!=D[j][i] or x is not None and x<0:raise ValueError("cost data")
            if (i==0 or i in A) and x is None:raise ValueError("missing calibration")
    k=D[0]
    cols=[[k[i]+k[j]-D[i][j] for i in A] for j in range(n)]
    C=[cols[j] for j in A]
    B=inverse(C)
    h=[k[i] for i in A]
    M=-dot(h,mul(B,h))
    if M<=0:raise ValueError("no positive mass")
    Q=[[x+h[i]*h[j]/M for j,x in enumerate(row)] for i,row in enumerate(C)]
    if psd_rank(Q)!=len(A)-1:raise ValueError("no spatial Gram factor")
    coeff=[mul(B,v) for v in cols]
    if not all(dot(h,u)==t for u,t in zip(coeff,k)):
        raise ValueError("reference not reconstructed")
    pred=[[k[i]+k[j]-dot(cols[i],coeff[j]) for j in range(n)] for i in range(n)]
    if not all(x==pred[i][j] for i,row in enumerate(D) for j,x in enumerate(row) if x is not None):
        raise ValueError("inconsistent readings")
    return M,pred

def make(d,M):
    rng=Random(135+d)
    basis=[[F(i==j,3) for i in range(d)] for j in range(d)]
    hold=[[F(rng.randrange(-4,5),16) for _ in range(d)] for j in range(9)]
    points=[[F(0)]*d]+basis+[[-x for x in basis[0]]]+hold
    T=[(1+dot(u,u))/(1-dot(u,u)) for u in points]
    X=[[2*s/(1-dot(u,u)) for s in u] for u in points]
    D=[[M*(a*b-dot(x,y)-1) for b,y in zip(T,X)] for a,x in zip(T,X)]
    return D

def fails(D,A):
    try:recover(D,A)
    except ValueError as e:return str(e)
    raise AssertionError("invalid table accepted")

if __name__=='__main__':
    for d in range(1,7):
        M=F(5+d,3)
        D=make(d,M)
        a=list(range(1,d+2))
        n=len(D)
        edges=list(combinations(range(d+2,n),2))
        partial=[r[:] for r in D]
        for i,j in edges:partial[i][j]=partial[j][i]=None
        m,p=recover(partial,a)
        assert m==M and p==D
        print('dimension',d,'anchors',len(a),'recovered M',m,'unseen pairs',len(edges))
        i,j=edges[0]
        partial[i][j]=partial[j][i]=p[i][j]+F(1,100000)
        assert fails(partial,a)=='inconsistent readings'
        assert D[1][d+1]==4*D[0][1]+2*D[0][1]**2/M
        assert D[1][d+1]>4*D[0][1]
        # Distinct second species at the same relative motions
        second=[[x*F(7,5) for x in row] for row in D]
        assert recover(second,a)[0]==M*F(7,5)
    # Euclidean and compact alternatives for a three-observer table
    def triangle(c):return [[0,1,1],[1,0,c],[1,c,0]]
    assert fails(triangle(4),[1,2])=='dependent anchors'
    assert fails(triangle(3),[1,2])=='no positive mass'
    assert recover(triangle(5),[1,2])[0]==2
    # A single fourth point which violates the rank constraint
    assert fails([[0,1,1,1],[1,0,5,1],[1,5,0,1],[1,1,1,0]],[1,2])
    print('Flat, wrong sign, incompatible extra state and tampered hidden entries rejected.')
    print('216 withheld pairs reproduced. Exact model simulations only.')
