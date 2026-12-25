"""R163. Integer, rational and exact polynomial checks. No experimental data."""
from itertools import permutations
from fractions import Fraction as Q
from math import comb
W=("AABA","ABAA","BABB","BBAB")

def compose(x,y):return tuple(x[i] for i in y)
def path(w,A,B,product):
    u=A if w[-1]=="A" else B
    for ch in w[-2::-1]:u=product(A if ch=="A" else B,u)
    return u

def group():
    one=tuple(range(4))
    a=(0,2,3,1)
    b=(1,2,0,3)
    even={x for x in permutations(one) if sum(x[i]>x[j] for i in one for j in range(i))%2==0}
    assert len(even)==12
    for x in [a,b]:
        perm={v:compose(x,v) for v in even}
        assert set(perm.values())==even
        assert all(perm[perm[perm[v]]]==v and perm[v]!=v for v in even)
        print("Four 3-cycles on 12 labels:",x)
    out=[path(w,a,b,compose) for w in W]
    assert len(set(out))==4
    for u in out:assert u in even
    print("Distinct endpoints:",*out)
    for i,u in enumerate(out):
        for j,v in enumerate(out):
            fixed=sum(compose(u,x)==compose(v,x) for x in even)
            assert fixed==12*(i==j)
    # On any input to the triple comparison with a purifying reference,
    # the first marginal here is the normalized identity.
    print("Three squared overlaps for a fixed first path: 0 0 0")

def quat(p,q):
    # i,j,k can be taken to be iX,iY,-iZ in a two-dimensional representation.
    a,b,c,d=p;e,f,g,h=q
    return (a*e-b*f-c*g-d*h,a*f+b*e+c*h-d*g,
            a*g-b*h+c*e+d*f,a*h+b*g-c*f+d*e)

def dot(p,q):return sum(u*v for u,v in zip(p,q,strict=True))

def sharp():
    # B must be divided by sqrt(3). The last two words have two additional B factors.
    A=(0,1,0,0)
    B=(1,1,1,0)
    u=[tuple((3 if i<2 else 1)*z for z in path(w,A,B,quat)) for i,w in enumerate(W)]
    assert all(x-y==z-t for x,y,z,t in zip(*u))
    assert all(dot(x,x)==27 for x in u)
    g=[[Q(dot(x,y),27) for y in u] for x in u]
    assert all(g[i][j]**2==Q(1,1 if i==j else 9) for i in range(4) for j in range(4))
    print("Boundary Gram matrix, multiplied by 3:")
    for row in g:print(" ".join(str(x*3) for x in row))

def tail(n,p,k):
    # Binomial P(X>=k) by a backward integer recurrence with common denominator.
    a,b=p.numerator,p.denominator
    assert 0<a<b and 0<k<=n
    t=a**n
    v=t
    for j in range(n,k,-1):
        t,r=divmod(t*j*(b-a),(n-j+1)*a)
        assert not r
        v+=t
    return Q(v,b**n)

def design():
    for n in range(1,10):
        for p in [Q(1,3),Q(4,9),Q(19,20)]:
            for k in range(1,n+1):
                assert tail(n,p,k)==sum(comb(n,j)*p**j*(1-p)**(n-j) for j in range(k,n+1))
    e=Q(1,50)
    w=1-3*e-e*e/2
    beta=Q(1,500)
    p=Q(1,2)-w*w/18+beta
    q=Q(1,2)-2*e*e-beta
    assert 0<p<q<1
    for label,n,k,u,l,lim in [
        ("Swap",3000,1425,p,q,Q(81,10000)),
        ("Four copies",200,2,16*e*e/24+Q(1,10000),(1-4*e)**2/24-Q(1,10000),Q(65,10000))]:
        false=tail(n,u,k)
        miss=1-tail(n,l,k)
        assert max(false,miss)<lim
        print(label,"n",n,"threshold",k,"rates",u,l)
        print("False rejection <= %.9f, miss <= %.9f"%(
            ((false*10**9).__ceil__())/10**9, ((miss*10**9).__ceil__())/10**9))
    assert 100*23**109<24**109 and 100*23**108>24**108
    print("109 ideal four-copy trials suffice for miss < 1 percent.")

if __name__=="__main__":
    if not __debug__:raise RuntimeError("Assertions required")
    group();sharp();design()
    print("PASS. Explicit examples only.")
