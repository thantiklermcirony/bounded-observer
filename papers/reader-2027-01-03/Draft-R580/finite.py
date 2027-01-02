"""Finite SU(2) x SU(2) memory supports. No device calls or external data."""
from math import sqrt,isqrt
from fractions import Fraction as F
from functools import lru_cache
from itertools import product,permutations
import numpy as np
from numpy.linalg import norm

def cost(v):
    m,n=v
    return (m+1)*(n+1)

def spins(v):
    m,n=v
    return range(abs(m-n),m+n+1,2)

def adjacent(x,y):
    return all(abs(a-b)==1 for a,b in zip(x,y))

@lru_cache(None)
def highest(m,n,k):
    assert k in spins((m,n))
    l=(m+n-k)//2
    H=np.zeros((m+1,n+1))
    H[0,l]=1.
    for j in range(l):
        H[j+1,l-j-1]=-H[j,l-j]*sqrt((l-j)*(n-l+j+1)/((j+1)*(m-j)))
    return H/norm(H)

def cg(m,i,t,u):
    if u==m+1:return sqrt((m+1-i if t==0 else i+1)/(m+1))
    assert u==m-1
    return -sqrt(i/(m+1)) if t==0 else sqrt((m-i)/(m+1))

@lru_cache(None)
def weight(x,y,k):
    if not adjacent(x,y) or k not in spins(x) or k not in spins(y):return 0.
    m,n=x
    u,v=y
    H=highest(m,n,k)
    J=highest(u,v,k)
    z=0.
    for t in (0,1):
        for i,j in zip(*np.nonzero(H)):
            a=i+t-int(u<m)
            b=j-t+int(n<v)
            if 0<=a<=u and 0<=b<=v:
                z+=H[i,j]*J[a,b]*cg(m,i,t,u)*cg(v,b,t,n)
    return z/2

def supports(d):
    """Connected supports of cost at most d, equal scalar drifts."""
    verts={(m,n) for m in range(d) for n in range(d//(m+1))}
    seen=set()
    todo=[frozenset([v]) for v in verts]
    while todo:
        S=todo.pop()
        if S in seen:continue
        seen.add(S)
        used=sum(map(cost,S))
        if len(S)>1:yield tuple(sorted(S))
        for x in S:
            for i,j in product([-1,1],repeat=2):
                z=(x[0]+i,x[1]+j)
                if z in verts-S and used+cost(z)<=d:
                    todo.append(S|{z})

def qroot(q):
    assert q>=0
    r=F(isqrt(q.numerator),isqrt(q.denominator))
    assert r*r==q
    return r

@lru_cache(None)
def exact_high(m,n,k):
    l=(m+n-k)//2
    x=[F(1)]
    for i in range(l):
        x.append(x[-1]*F((l-i)*(n-l+i+1),(i+1)*(m-i)))
    return {(i,l-i):((-1)**i,p/sum(x)) for i,p in enumerate(x)}

def exact_cg(m,i,t,u):
    if u==m+1:return 1,F(m+1-i if t==0 else i+1,m+1)
    assert u==m-1
    return (-1 if t==0 else 1),F(i if t==0 else m-i,m+1)

@lru_cache(None)
def square(x,y,k):
    """Exact squared absolute coefficient. Every root ratio used is checked."""
    if not adjacent(x,y) or k not in spins(x) or k not in spins(y):return F(0)
    m,n=x
    u,v=y
    H=exact_high(m,n,k)
    J=exact_high(u,v,k)
    z=F(0)
    base=None
    for t in (0,1):
        for (i,j),(sign,h) in H.items():
            a=i+t-int(u<m)
            b=j-t+int(n<v)
            if (a,b) not in J:continue
            sign2,r=J[a,b]
            s1,c1=exact_cg(m,i,t,u)
            s2,c2=exact_cg(v,b,t,n)
            rad=h*r*c1*c2
            if rad:
                if base is None:base=rad
                z+=sign*sign2*s1*s2*qroot(rad/base)
    value=base*z*z/4 if base else F(0)
    assert abs(float(value)-weight(x,y,k)**2)<1e-12
    return value

def matching(block):
    # A contraction's row and column square sums are at most one.
    candidates=list(block.values())
    for (x,y),a in block.items():
        for (u,v),b in block.items():
            if x!=u and y!=v:candidates.append(a+b)
    return max(candidates)

def exceptions(rows,cols,blocks):
    # Squared absolute entries for the three final families in the paper.
    a,b,c=F(1,4),F(1,12),F(1,6)
    e,f=F(1,16),F(3,16)
    patterns=[
       ([[a,b,c],[0,c,b]],{(0,0),(0,2)}),
       ([[e,f,0],[f,e,a]],{(1,1),(1,2)}),
       ([[a,a,0],[a,F(1,36),F(2,9)]],{(0,0),(0,1),(1,0),(1,1)})]
    assert len(rows)==2 and len(cols)==3
    for I,J in product(permutations(rows),permutations(cols)):
        for num,(values,shared) in enumerate(patterns):
            if any(values[i][j]!=blocks.get((x,y),(None,0))[1]
                   for i,x in enumerate(I) for j,y in enumerate(J)):continue
            labels={(i,j):blocks[x,y][0] for i,x in enumerate(I)
                    for j,y in enumerate(J) if (x,y) in blocks}
            if all((labels[p]==labels[q])==(p in shared and q in shared)
                   for p,q in product(labels,repeat=2) if p!=q):
                return num
    raise AssertionError((rows,cols,blocks))

def spin(m):
    j=np.arange(1,m+1)
    b=np.diag(np.sqrt(j*(m+1-j)),1)
    return [b+b.T,-1j*(b-b.T),np.diag(m-2*np.arange(m+1))]

def unitary_check(S,k,p,pairs,bound):
    """Rebuild the three devices in the uncoupled tensor basis."""
    d=sum(map(cost,S))
    starts={x:sum(map(cost,S[:i])) for i,x in enumerate(S)}
    def pos(x,a,i,j):return d*a+starts[x]+(x[1]+1)*i+j
    T=np.zeros((2*d,2*d))
    for x,y in pairs:
        m,n=x
        u,v=y
        J=np.zeros((2*d,(u+1)*(n+1)))
        K=np.zeros_like(J)
        for t in (0,1):
            for i,j in product(range(m+1),range(n+1)):
                r=i+t-int(u<m)
                if 0<=r<=u:J[pos(x,t,i,j),r*(n+1)+j]=cg(m,i,t,u)
            for i,j in product(range(u+1),range(v+1)):
                r=j+t-int(n<v)
                if 0<=r<=n:K[pos(y,t,i,j),i*(n+1)+r]=cg(v,j,t,n)
        for A in (J,K):
            assert norm(A.T@A-np.eye(A.shape[1]))<1e-12
        T+=K@J.T
    I=np.eye(2*d)
    U=np.block([[I-T.T@T,T.T],[T,-I+T@T.T]])
    assert norm(U.T@U-np.eye(4*d))<1e-11
    H=(T[:d,:d]+T[d:,d:])/2
    assert abs(norm(H,2)**2-float(bound))<1e-11
    init=np.zeros(d)
    for x,y in pairs:
        init[starts[x]:starts[x]+cost(x)]=weight(x,y,k)*highest(*x,k).ravel()
    init/=norm(init)
    assert abs(norm(H@init)**2-float(bound))<1e-11
    for side,i in product((0,1),range(3)):
        D=np.zeros((d,d),complex)
        B=np.zeros((4,4),complex)
        B[2*side:2*side+2,2*side:2*side+2]=spin(1)[i]
        for x in S:
            m,n=x
            b=np.kron(spin(m)[i],np.eye(n+1)) if side==0 else np.kron(np.eye(m+1),spin(n)[i])
            j=starts[x]
            D[j:j+cost(x),j:j+cost(x)]=b
        G=np.kron(B,np.eye(d))+np.kron(np.eye(4),D)
        assert norm(G@U-U@G)<1e-11
    D=np.diag([int(x[0]%2!=p) for x in S for _ in range(cost(x))])
    G=np.kron(np.diag([1.,1.,0.,0.]),np.eye(d))+np.kron(np.eye(4),D)
    assert norm(G@U-U@G)<1e-11

def certify(d=29):
    counts=[0]*5
    ns=0
    for S in supports(d):
        ns+=1
        size=sum(map(cost,S))
        assert size>=4
        bound=F(1,4) if size<10 else F(1,3) if size<14 else F(1,2)
        for k in sorted(set(k for x in S for k in spins(x))):
            for p in (0,1):
                blocks={}
                for x,y in product(S,repeat=2):
                    if x[0]%2==p and square(x,y,k):
                        blocks.setdefault((y[0],x[1]),{})[x,y]=square(x,y,k)
                if not blocks:continue
                if sum(matching(b) for b in blocks.values())<=bound:
                    counts[0]+=1
                    continue
                entries={pair:(z,c) for z,B in blocks.items() for pair,c in B.items()}
                R=sorted({x for x,y in entries})
                C=sorted({y for x,y in entries})
                if len(R)>len(C):
                    R,C=C,R
                    entries={(y,x):v for (x,y),v in entries.items()}
                assert len(R)==2
                a,b=[[entries.get((x,y),(None,F(0)))[1] for y in C] for x in R]
                h=[u*v for u,v in zip(a,b)]
                cross=sum(qroot(u*v) for u,v in product(h,repeat=2))
                if max(sum(a),sum(b))<=bound and (bound-sum(a))*(bound-sum(b))>=cross:
                    counts[1]+=1
                    continue
                assert bound==F(1,2) and size>=27
                counts[2+exceptions(R,C,entries)]+=1
    print(ns,'connected nonsingleton supports through dimension',d)
    print('Parity and spin cases by matching, determinant, exceptions A/B/C:',*counts)
    for S,k,p,bound in [
       (((0,1),(1,0)),1,0,F(1,4)),
       (((0,2),(1,1),(2,0)),2,0,F(1,3)),
       (((0,0),(1,1),(2,2)),0,0,F(1,2))]:
        pairs=[(x,y) for x,y in product(S,repeat=2) if x[0]%2==p and square(x,y,k)]
        assert len({y for x,y in pairs})==1
        assert len({(y[0],x[1]) for x,y in pairs})==len(pairs)
        assert sum(square(x,y,k) for x,y in pairs)==bound
        unitary_check(S,k,p,pairs,bound)
        print('Dimension',sum(map(cost,S)),'attained fidelity',bound)
    print('Three full unitary reconstructions passed six rotation charges and unequal scalar drift')

if __name__=='__main__':
    certify()
