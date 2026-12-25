"""R177. Exact rational checks of the illustration and finite access protocols."""
from fractions import Fraction as F
from random import Random
from itertools import combinations
assert __debug__
rng=Random(177)
def val():
    return F(rng.randrange(-8,9),rng.randrange(1,9))
def dot(x,y):
    return sum(a*b for a,b in zip(x,y,strict=True))
def mv(A,z):
    return [dot(a,z) for a in A]
def basis(n):
    return [[F(i==j) for j in range(n)] for i in range(n)]
def inv(A):
    rows=[a+e for a,e in zip(A,basis(len(A)),strict=True)]
    for j in range(len(rows)):
        # matrices used here are positive definite
        t=rows[j][j]
        assert t>0
        rows[j]=[x/t for x in rows[j]]
        for i in range(len(rows)):
            if i==j:continue
            r=rows[i][j]
            rows[i]=[x-r*y for x,y in zip(rows[i],rows[j])]
    return [row[len(A):] for row in rows]
def one_plus(B,p):
    return [[e+p*p*b for e,b in zip(row,br)] for row,br in zip(basis(len(B)),B)]
def forms(D,z):
    return dot(z,mv(D,z))
for p in [F(1,7),F(1),F(2),F(9,4)]:
    for j in range(1,101):
        d=F(j,100)
        B=(1-d)/(d*p*p)
        assert B>=0 and 1/(1+B*p*p)==d
print("400 exact speed choices with positive temporal kinetic coefficient.")
assert 1/(1+4*F(3,4))==F(1,4) and 1/(1+F(3,4))==F(4,7)
print("B=3/4, squared speed at clock rates p=2 and p=1:",F(1,4),F(4,7))
count=0
for n in range(1,8):
    e=basis(n)
    for k in range(12):
        p=F(k+1,3)
        A=[[val() for _ in e] for _ in e]
        B=[[dot(x,y) for x in A] for y in A]
        D=inv(one_plus(B,p))
        assert inv(D)==one_plus(B,p)
        obs=[forms(D,x) for x in e]
        rec=[[v if i==j else F(0) for j in range(n)] for i,v in enumerate(obs)]
        for i,j in combinations(range(n),2):
            z=[a+b for a,b in zip(e[i],e[j])]
            rec[i][j]=rec[j][i]=(forms(D,z)-obs[i]-obs[j])/2
        assert rec==D and all(mv(D,e[i])==D[i] for i in range(n))
        # One visible clock and n gradient channels in three spatial dimensions.
        a=val()
        b=[val() for _ in e]
        h=[val() for _ in range(3)]
        K=[[val() for _ in h] for _ in e]
        G=mv(B,[dot(h,r)-a*t for r,t in zip(K,b)])
        qt=a-dot(G,b)
        q=[u-a*g for u,g in zip(b,G)]
        for j in range(3):
            col=[r[j] for r in K]
            assert (a*(h[j]-dot(G,col))+dot(b,[u-g*h[j] for u,g in zip(col,G)])
                    ==qt*h[j]+dot(q,col))
        count+=1
    # Rank-one changes hidden from n-1 independent queries. u=(1,...,1).
    U=[F(1)]*n
    B=[[F(3,4*n)]*n for _ in e]
    D=inv(one_plus(B,F(2)))
    for i in range(1,n):
        z=[x-y for x,y in zip(e[i],e[0])]
        assert mv(D,z)==z and mv(B,z)==[0]*n
    assert mv(D,U)==[F(1,4)]*n
    print(n,"fields,",n,"full vectors or",n*(n+1)//2,"quadratic readings. Missing one direction hides speed 1/2.")
print(count,"round trips with complete responses and",3*count,"flux components.")
print("PASS. These calculations illustrate a classical model.")
