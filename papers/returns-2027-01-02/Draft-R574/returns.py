"""R574. Exact first-return experiments, moments and hidden mass. Standard library only."""
from fractions import Fraction as F
from math import prod,comb
from itertools import product

ONE=F(1)
def dot(x,y):
    return sum((a*b for a,b in zip(x,y)),F(0))
def mv(A,x):
    return [dot(row,x) for row in A]
def solve(A,b):
    M=[list(row)+[t] for row,t in zip(A,b)]
    n=len(b)
    for i in range(n):
        pivot=next(k for k in range(i,n) if M[k][i])
        M[i],M[pivot]=M[pivot],M[i]
        M[i]=[v/M[i][i] for v in M[i]]
        for j in range(n):
            if j!=i:M[j]=[v-M[j][i]*u for v,u in zip(M[j],M[i])]
    return [row[-1] for row in M]

def identity(n):
    return [[F(i==j) for j in range(n)] for i in range(n)]
def one_minus(A):
    return [[F(i==j)-v for j,v in enumerate(row)] for i,row in enumerate(A)]
def times(c,A):
    return [[c*v for v in row] for row in A]
def raw(e,K,L):
    # D_n = chance of first returning along this branch on tick n+2.
    b=[1-sum(r) for r in K]
    out=[]
    for _ in range(L):
        out.append(dot(e,b))
        b=mv(K,b)
    return out
def moments(a,D):
    return [ONE]+[a**j*sum((-1)**k*comb(j,k)*D[k] for k in range(j+1))
                  for j in range(len(D))]
def mass(a,J,n):
    v=J[:n]
    H=[J[i+1:i+n+1] for i in range(n)]
    return a*a*dot(v,solve(H,v))

def build(M,contacts,edges):
    # Units in which the stationary mass of the port is one.
    n=len(M)
    K=identity(n)
    e=list(contacts)
    for i in range(n): K[i][i]-=e[i]/M[i]
    for i,j,c in edges:
        for u,v in [(i,j),(j,i)]:
            K[u][v]+=c/M[u]
            K[u][u]-=c/M[u]
    assert min(min(r) for r in K)>=0
    assert all(sum(r)<=1 for r in K)
    return e,K

def marker(e,K,i):
    # First-hit probabilities before a return to the port.
    H=one_minus(K)
    H[i]=identity(len(K))[i]
    return dot(e,solve(H,H[i]))

def trial():
    e,K=build([F(1,2),F(2,3),F(3,4)],[F(1,10),F(1,20),F(1,60)],
              [(0,1,F(1,11)),(0,2,F(1,12)),(1,2,F(1,9))])
    a=sum(e)
    t=F(2)
    y=[t*u for u in e]
    L=one_minus(times(1/t,one_minus(K)))
    xD,yD=raw(e,K,16),raw(y,L,16)
    xJ,yJ=moments(a,xD),moments(t*a,yD)
    assert xJ==yJ
    assert mass(a,xJ,3)==F(23,12)
    assert mass(2*a,yJ,3)==F(23,3)
    assert mass(a,xJ,1)<mass(a,xJ,2)<mass(a,xJ,3)
    assert marker(y,L,1)==t*marker(e,K,1)
    for n in range(16):
        assert yD[n]==sum(comb(n,k)*(1-1/t)**(n-k)*xD[k]/t**k for k in range(n+1))
    print('Irregular 3-site rooms, entries',a,t*a,'stationary masses per unit port',
          mass(a,xJ,3),mass(2*a,yJ,3))
    print('Matched marker success ratio',marker(y,L,1)/marker(e,K,1),'equal moments through degree 16')
    print('Monotone mass bounds',[round(float(mass(a,xJ,k)),8) for k in range(1,4)])
    # A true uniform rescaling of rates with a different mass. The three-step sign agrees.
    for s,d in product([F(3,2),F(2)],range(3,6)):
        t=s**(d-2)
        assert a*(1+t)<=1 or (d==5 and s==2)
        ex=[u/3 for u in e]
        ey=[t*u/3 for u in e]
        Y=one_minus(times(s**-2,one_minus(K)))
        D0,D1=raw(ex,K,1)[0],raw(ey,Y,1)[0]
        directed=(sum(ey)-sum(ex))*(D1-D0)
        assert (not directed and d==4) or directed*(d-4)>0
    # Every excursion has one state in each arm in this independent cross-check.
    # Enumerate all three-step paths including holds.
    for d in (3,4,5):
        s=F(2)
        a=F(1,10)
        P=[[1-a-a*s**(d-2),a,a*s**(d-2)],[F(1,2),F(1,2),0],[F(1,8),0,F(7,8)]]
        sign=[0,-1,1]
        probs={-1:0,0:0,1:0}
        for i,j,k in product(range(3),repeat=3):
            probs[sign[i]*(j==0)*sign[k]]+=P[0][i]*P[i][j]*P[j][k]
        assert sum(probs.values())==1
        E=probs[1]-probs[-1]
        assert E==(P[0][2]-P[0][1])*(P[0][2]*P[2][0]-P[0][1]*P[1][0])
        print('Three-tick d=%d'%d,'negative',probs[-1],'positive',probs[1],'mean',E)

def extremal(n,eps):
    nodes=[eps]+[F(j,16*n) for j in range(1,2*n)]
    weights=[1/prod(x-y for y in nodes if x!=y) for x in nodes]
    S=sum(u for u in weights if u>0)
    left=[(x,abs(w)/S) for x,w in zip(nodes,weights) if w>0]
    right=[(x,abs(w)/S) for x,w in zip(nodes,weights) if w<0]
    assert len(left)==len(right)==n and min(nodes)>0
    assert all(sum(w for x,w in atom)==1 for atom in [left,right])
    def star(a,atoms):
        # λ=z/a, room mass μ=a² ν/z. A port observer sees only the side.
        e=[a*w for z,w in atoms]
        M=[a*a*w/z for z,w in atoms]
        E,K=build(M,e,[])
        assert min(row[i] for i,row in enumerate(K))>=F(1,2)
        D=raw(E,K,2*n+2)
        J=moments(a,D)
        assert J==[sum(w*z**i for z,w in atoms) for i in range(len(J))]
        assert mass(a,J,n)==sum(M)
        return D,J,sum(M)
    ax,ay=F(1,4),F(1,2)
    Dx,Jx,Mx=star(ax,left)
    Dy,Jy,My=star(ay,left)
    Dz,Jz,Mz=star(ay,right)
    assert Jx==Jy and My==4*Mx
    assert Jz[:2*n-1]==Jx[:2*n-1] and Jz[2*n-1]!=Jx[2*n-1]
    assert Dy[:2*n-2]==Dz[:2*n-2] and Dy[2*n-2]!=Dz[2*n-2]
    assert Mz>My
    # Equality of the whole truncated excursion law, censoring tails included.
    assert ay-sum(Dy[:2*n-2])==ay-sum(Dz[:2*n-2])
    return Mz/My, abs(Dy[2*n-2]-Dz[2*n-2])

if __name__=='__main__':
    trial()
    for n in range(1,7):
        ratio,gap=extremal(n,F(1,10**12))
        assert ratio>10**5
        print('N=%d identical through tick %d, first difference tick %d %.4g, mass factor %.6g'%
              (n,2*n-1,2*n,float(gap),float(ratio)))
    print('Exact rational controls, exploratory decimal values rounded')
