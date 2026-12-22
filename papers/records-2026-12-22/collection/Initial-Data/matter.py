"""Tests of wave and stream preparation identities using exact rational arithmetic."""
from fractions import Fraction as F
from itertools import combinations, combinations_with_replacement as pairs, product
from random import Random
R=Random(7192)
def dot(p,q): return sum(x*y for x,y in zip(p,q,strict=True))
def mul(a,x): return [a*i for i in x]
def add(x,y): return [a+b for a,b in zip(x,y,strict=True)]
def gram(p): return [[dot(i,j) for j in p] for i in p]
def det(m):
    if not m:return 1
    return sum((-1)**i*x*det([r[:i]+r[i+1:] for r in m[1:]]) for i,x in enumerate(m[0]) if x)
def rand():return F(R.randrange(-10,11),13)
def rot(t):
    return (1-t*t)/(1+t*t),2*t/(1+t*t)
def basis(i,n=4):return [F(k==i) for k in range(n)]
def spin(w,e,u,t):
    c,s=rot(t)
    a,b=dot(w,e),dot(w,u)
    return add(add(w,mul((c-1)*a-s*b,e)),mul(s*a+(c-1)*b,u))
def outer(a,b):return [[x*y for y in b] for x in a]
def rev(m,coef):
    tr=sum(m[i][i] for i in range(3))
    return [[coef*tr*(i==j)-m[i][j] for j in range(3)] for i in range(3)]
def flat(m):return [m[i][j] for i,j in pairs(range(3),2)]
def waves():
    nu=basis(3)
    p=[[rand() for _ in range(3)]+[F(0)] for i in range(3)]
    a=F(R.randint(1,9),4)
    v=[rand(),rand(),rand(),a]
    assert det([v]+p)
    results=[]
    for i,j in pairs(range(3),2):
        e=basis(i) if i==j else add(mul(F(3,5),basis(i)),mul(F(4,5),basis(j)))
        t=rand()
        assert gram([v]+p)==gram([spin(z,e,nu,t) for z in [v]+p])
        l=[dot(e,z) for z in p]
        b=F(3,7)
        dv=mul(b*dot(l,l),nu)
        dp=[mul(b*x,add(mul(dot(v,e),nu),mul(-a,e))) for x in l]
        Q=[v]+p
        D=[dv]+dp
        s=[[dot(d,y)+dot(x,z) for y,z in zip(Q,D)] for x,d in zip(Q,D)]
        tr=sum(s[j][j] for j in range(1,4))-s[0][0]
        assert s[0][0]+tr/2==0 and not any(s[0][1:])
        T=[[s[i+1][j+1]-(i==j)*tr/2 for j in range(3)] for i in range(3)]
        E=rev(T,F(1,2))
        assert E==[mul(2*a*b,row) for row in outer(l,l)]
        assert rev(E,1)==T
        results.append(flat(T))
    assert det(results)!=0
def streams():
    cols=[[F(1)+F(R.randint(1,5),8)]+[rand()/3 for _ in range(3)] for _ in range(4)]
    assert det(cols)
    def velocity(c):return mul(1/c[0],c[1:])
    results=[]
    for i,j in combinations(range(4),2):
        A,B=cols[i],cols[j]
        X,Y=velocity(A),velocity(B)
        d=add(X,mul(-1,Y))
        t=rand()/20
        p=list(map(list,zip(*cols)))
        pt=[spin(row,basis(i),basis(j),-t) for row in p]
        assert gram(pt)==gram(p)
        assert all(c[0]>0 and dot(velocity(c),velocity(c))<1 for c in zip(*pt))
        # Differentiate the third moment after contraction with a basis direction.
        k=next(k for k in range(3) if d[k])
        def piece(P,Q,i,j):
            w=[i+1,j+1,k+1]
            return sum(Q[w[z]]*P[w[z-1]]*P[w[z-2]]/P[0] for z in range(3))-Q[0]*P[i+1]*P[j+1]*P[k+1]/P[0]**2
        T=[[piece(B,A,r,s)-piece(A,B,r,s) for s in range(3)] for r in range(3)]
        assert T==[mul(A[0]*B[0]*d[k],row) for row in outer(d,d)]
        assert rev(rev(T,F(1,2)),1)==T
        results.append(flat(T))
    assert det(results)!=0

for _ in range(32):
    streams()
    waves()
print("32 full-rank preparations per matter class, 192 independent-direction tests each")
count=0
for p1,p2,p3 in product(range(-9,10),repeat=3):
    if not p1>=p2>=p3: continue
    a,b,c,d=10+p3,p2-p3,p1-p2,10-p1
    assert min(a,b,c,d)>=0 and min(a,d)>0
    assert (a+b+c+d,a+b+c-d,a+b-c-d,a-b-c-d)==(20,2*p1,2*p2,2*p3)
    count+=1
print(count,"ordered strict pressure triples at density 10")
