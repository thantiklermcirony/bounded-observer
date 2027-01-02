"""Exact dyadic checks of the finite echo example. Python standard library."""
from itertools import product
from fractions import Fraction as F

def eye(n):
    return [[int(i==j) for j in range(n)] for i in range(n)]

def add(A,B):
    return [[x+y for x,y in zip(r,s)] for r,s in zip(A,B)]

def scale(c,A):
    return [[c*x for x in r] for r in A]

def mul(A,B):
    return [[sum(x*y for x,y in zip(r,s)) for s in zip(*B)] for r in A]

def adj(A):
    return [[x.conjugate() for x in r] for r in zip(*A)]

def block(A,B):
    zero=[0]*len(A)
    return [zero+r for r in A]+[r+zero for r in B]

def diag(A,B):
    zero=[0]*len(A)
    return [r+zero for r in A]+[zero+r for r in B]

def total(terms):
    it=iter(terms)
    z=next(it)
    for M in it:
        z=add(z,M)
    return z

X=[[0,1],[1,0]]
Y=[[0,-1j],[1j,0]]
Z=[[1,0],[0,-1]]
PAULI=(X,Y,Z)
I=eye(2)
I4=eye(4)
O=scale(0,I4)
marks=list(product((-1,1),repeat=3))

def coefficient(r):
    A,B,C=[add(I,scale(a,M)) for a,M in zip(r,PAULI)]
    return block(mul(A,mul(B,C)),mul(C,mul(B,A)))

# U_r=M[r]/8 on branch and spin, times identity on the conserved bit.
M={r:coefficient(r) for r in marks}

def pilot4(A):
    # 4 times <g| A tensor I |g>, g = branch plus times Bell.
    return sum(A[2*i+s][2*j+s] for i,j,s in product(range(2),repeat=3))

def combine(pairs):
    out={}
    for d,A in pairs:
        out[d]=add(out.get(d,O),A)
    return out

def structure():
    for r in marks:
        assert pilot4(M[r])==4
        for s in marks:
            assert pilot4(mul(adj(M[r]),M[s]))==32*(r==s)
    right=combine((tuple(a-b for a,b in zip(r,s)),mul(M[r],adj(M[s])))
                  for r,s in product(marks,repeat=2))
    left=combine((tuple(b-a for a,b in zip(r,s)),mul(adj(M[r]),M[s]))
                 for r,s in product(marks,repeat=2))
    square=combine((tuple(a+b for a,b in zip(r,s)),mul(M[r],M[s]))
                   for r,s in product(marks,repeat=2))
    for d in product((-2,0,2),repeat=3):
        assert left[d]==right[d]==(scale(64,I4) if not any(d) else O)
        assert pilot4(square[d])==(32 if all(d) else 0)
    print("Eight orthogonal incoming marks, each probability 1/8.")
    print("Both Laurent unitarity identities and the full two-step pilot polynomial verified.")

def phases(m):
    return {r:(1j)**(sum(a*b for a,b in zip(m,r))%4) for r in marks}

def nodes():
    found={}
    for m in product(range(4),repeat=3):
        p=phases(m)
        U=scale(1/8,total(scale(p[r],M[r]) for r in marks))
        signs=[(-1)**v for v in m]
        if sum(m)%2:
            assert mul(U,U)==scale(-1,I4)
            continue
        assert mul(U,U)==I4
        # The upper block of -i d(U^2)/2 gives the phase generator at this node.
        for j,Q in enumerate(PAULI):
            G=scale(1/8,total(scale(r[j]*p[r],M[r]) for r in marks))
            T=scale(1/2,add(mul(U,G),mul(G,U)))
            upper=[row[:2] for row in T[:2]]
            assert upper==scale([1,signs[0],signs[2]][j],Q)
        chi=signs[1]
        orbit=min(tuple((x+2*d)%4 for x,d in zip(m,z))
                  for z in product((0,1),repeat=3) if sum(z)%2==0)
        assert found.setdefault(orbit,chi)==chi
    assert len(found)==8 and sum(found.values())==0
    assert found[(0,0,0)]==1 and found[(1,1,0)]==-1
    print("32 phase-zero nodes on the cubic torus. Eight primitive classes, 4 positive and 4 negative.")

def rings():
    # At zero twist M and P are checked exactly in real space on odd rings.
    for size in (3,5,7):
        n=4*size
        V=[[0]*n for _ in range(n)]
        P=[[F(0)]*size for _ in range(size)]
        for i in range(size):
            for r in marks:
                j=(i+r[0])%size
                P[i][j]+=F(1,8)
                for b,a in product(range(4),repeat=2):
                    V[4*j+b][4*i+a]+=M[r][b][a]/8
        assert mul(V,adj(V))==eye(n)
        assert all(P[i][j]==F(int((i-j)%size in (1,size-1)),2)
                   for i,j in product(range(size),repeat=2))
        previous,now=eye(size),P
        power=eye(n)
        for t in range(1,17):
            power=mul(power,V)
            for i,j in product(range(size),repeat=2):
                B=[row[4*i:4*i+4] for row in power[4*j:4*j+4]]
                assert pilot4(B)==4*now[i][j]
            previous,now=now,add(scale(2,mul(P,now)),scale(-1,previous))
        print("Ring",size,"dimension",2*n,"all port compressions match through tick 16.")
    V=[[0]*12 for _ in range(12)]
    phase=phases((1,1,0))
    for i in range(3):
        for r in marks:
            j=(i+r[0])%3
            for b,a in product(range(4),repeat=2):
                V[4*j+b][4*i+a]+=phase[r]*M[r][b][a]/8
    for i,j in product(range(3),repeat=2):
        assert pilot4([r[4*i:4*i+4] for r in V[4*j:4*j+4]])==0
    power=eye(12)
    vals=[]
    for t in range(6):
        vals.append(pilot4([r[:4] for r in power[:4]])/4)
        power=mul(power,V)
    assert power==eye(12) and vals==[1,0,0,0,0,0]
    echo=(1+F(vals[2].real))/2
    limit=F(sum(vals).real)/6
    print("Three-site twist (pi/2,pi/2,0) diagonal echo excess",echo,
          "long-time return",limit)

if __name__=="__main__":
    if not __debug__:
        raise RuntimeError("Enable assertions")
    structure()
    nodes()
    rings()
