"""Independent ordered six-leg calculation with canonical zero modes."""
from fractions import Fraction as F
from itertools import permutations, combinations,product
from functools import lru_cache
import math

def dot(v,w):return 2*(v[0]*w[1]+v[1]*w[0])
@lru_cache(None)
def pairing(spec):
    # Each order contains 2 tr(G^2) - (tr G)^2.
    # At six legs multiply this polynomial by tr G.
    out={}
    for p in permutations(range(len(spec))):
        i,j,k,l=map(spec.__getitem__,p[:4])
        c=2*(i==l and j==k)-(i==j and k==l)
        if len(spec)==6 and spec[p[4]]!=spec[p[5]]:continue
        if c:
            key=tuple(sorted(tuple(sorted(p[h:h+2])) for h in range(0,len(spec),2)))
            out[key]=out.get(key,0)+c
    return tuple((k,v) for k,v in out.items() if v)

def vertex(legs,T,H,A,lam):
    B=1-lam+lam*A
    w=1-lam
    species,v=zip(*legs)
    count=len(species)
    n=sum(i>=2 for i in species)
    if n%2 or any(species.count(i)%2 for i in set(species)):return 0
    # Multiply the coefficient from each determinant by its tension.
    terms=[(w*T,H,B*T),(lam*T,H,None),(lam*A*T,None,B*T)]
    scale=sum(t/(u**((count-n)//2) if u else 1)/(z**(n//2) if z else 1)
       for t,u,z in terms if (u or count==n) and (z or not n))
    norm=8 if count==4 else 16
    return scale*sum(c*math.prod(dot(v[i],v[j]) for i,j in pairs)
                  for pairs,c in pairing(species))/norm

def tree(legs,T,H,A,lam,mass2,evaluate=vertex):
    contact=evaluate(legs,T,H,A,lam)
    reg=coll=0
    for ij in combinations(range(1,6),2):
        ids=(0,)+ij
        group=[legs[i] for i in ids]
        rest=[leg for i,leg in enumerate(legs) if i not in ids]
        p=tuple(sum(v[d] for i,v in group) for d in (0,1))
        den=dot(p,p)-mass2
        num=sum(evaluate(group+[(a,(-p[0],-p[1]))],T,H,A,lam)
             *evaluate(rest+[(a,p)],T,H,A,lam) for a in range(4))
        if not den:
            assert num==mass2==0
        elif abs(den)<.0001:coll+=num/den
        else:reg+=num/den
    return contact,reg,coll

def experiment(T,H,A,lam,x,y,k,p,ms=0,labels=(2,0,0)):
    i,j,l=labels
    if not ms:
        R=lambda k:(k,0)
        L=lambda p:(0,p)
        u,v=R(k),L(p)
    else:
        h=ms/4
        R=lambda k:(k,h/k)
        L=lambda p:(h/p,p)
        kr=k+h/(p*y*(1-y))
        pl=p+h/(k*x*(1-x))
        scale=(1+math.sqrt(1-4*h/(kr*pl)))/2
        u,v=R(kr*scale),L(pl*scale)
    neg=lambda v:(-v[0],-v[1])
    legs=[(i,u),(i,v),(j,neg(R(x*k))),(j,neg(R((1-x)*k))),
          (l,neg(L(y*p))),(l,neg(L((1-y)*p)))]
    assert all(abs(sum(v[d] for i,v in legs))<1e-11 for d in (0,1))
    assert all(abs(dot(v,v)-ms)<1e-11 for i,v in legs)
    con,reg,col=tree(legs,T,H,A,lam,ms)
    b=lam*A/(1-lam+lam*A)
    P=(4*k*p)**3*x*(1-x)*y*(1-y)/(4*H**2)
    if not ms:
        assert con/P==1-b and reg/P==-(1-b)**2 and col==0
        assert (con+reg)/P==b*(1-b)
    return float((con+reg+col)/P-b*(1-b)),float(col/P)
count=0
for t,a,A,lam,x,y,j,l in product([F(1),F(3,2)],[F(1),F(1,3)],[F(1,3),F(1),F(5,2)],
        [F(0),F(1,5),F(1,2),F(7,9),F(1)],[F(1,3),F(1,6)],[F(1,4),F(2,5)],range(2),range(2)):
    experiment(t,t+a,A,lam,x,y,F(3,2),F(5,4),labels=(3,j,l))
    count+=1
print(count,"exact tree calculations including contact and ten partitions.")
for ms in [1e-4,1e-6,1e-8]:
    e,c=experiment(1.,1.7,1.3,.45,.27,.35,1.4,.92,ms)
    assert abs(e)<10*ms and abs(c)<10*ms
    print("Common mass squared %.0e, normalized deviation %.3e, collinear %.3e"%(ms,abs(e),abs(c)))

# Cross-sector invariant. No amplitude or curvature data used for fitting.
N=0
for lam,A,H,kappa,G in product([F(1,5),F(1,2),F(5,7)],[F(1,4),F(1),F(7,3)],
                                  [F(2),F(3,2)],[F(1),F(5,4)],[F(-1),F(0),F(2)]):
    B=1-lam+lam*A
    beta=lam*A/B
    Us=-lam*kappa*H/B+lam**2*A*G/B**2
    Ur=3*(kappa*H-G)/A
    C=kappa*H/A
    e=(1-lam)/(B*H**2)
    d=(1-lam)/(B*H)
    assert -(Us+beta**2*Ur/3)/C==beta*(1-beta)==(e-d*d)*H**2==lam*A*(1-lam)/B**2
    N+=1
print(N,"exact clock, log area and six-leg coefficient identities.")
assert F(4**4,16*32*2*4*36)==F(1,576)
print("Leading selected probability at half speed squared, s/(4H)=0.1: %.8e"%(.1**4*.25**2/(576*math.pi**2)))

# Direct reduction with unnormalised unit-period labels. A missed sqrt(A)
# on material fluctuations passes for A=1. Use exact rational matrices.
from sympy import Matrix,diag,eye,Rational
tests=wrong=0
eta=diag(1,-1)
for i,j,l in product(range(1,9),range(1,6),range(1,4)):
    A=Rational(i,4)
    T=Rational(j+2,3)
    a=Rational(2,l)
    H=a+T
    lam=Rational(l,4)
    B=1-lam+lam*A
    U=Matrix([[i,j],[-l,i+j]])/80
    V=Matrix([[l,i],[j+l,-i]])/70
    M=eye(2)/A-U*eta*U.T
    C=V*eta*V.T
    J=U*eta*V.T
    K=M.row_join(-J).col_join((-J.T).row_join(T*eye(2)-C))
    X=A*H*eta*U.T*U
    Y=B*eta*V.T*V
    assert A**2*M.det()==(eye(2)-X/H).det()>0
    assert A**2*K.det()/T**2==(eye(2)-X/H-Y/(B*T)).det()>0
    assert (T*eye(2)-C).det()/T**2==(eye(2)-Y/(B*T)).det()>0
    assert a*(2-A*M.trace())/2==a*X.trace()/(2*H)
    if (eye(2)-X/(A*H)-Y/(B*T)).det()!=A**2*K.det()/T**2:
        wrong+=1
        assert A!=1
    tests+=1
assert wrong==105
print(tests,"exact checks from the unnormalized material labels.",wrong,"non-unit cells reject a missing area factor.")

# Deform the normalized action by coefficient*(dphi_2.dphi_2)^2
# and optionally by its product with the rod-0 contraction.
# Compare full diagrams. The four-signal control must change.
def altered(coefficient):
    def call(legs,T,H,A,lam):
        val=vertex(legs,T,H,A,lam)
        sig=[v for a,v in legs if a==2]
        rod=[v for a,v in legs if a==0]
        if len(sig)!=4 or len(rod)+4!=len(legs):return val
        a,b,c,d=sig
        delta=8*coefficient*(dot(a,b)*dot(c,d)+dot(a,c)*dot(b,d)+dot(a,d)*dot(b,c))
        if rod:delta*=2*dot(*rod)
        return val+delta
    return call

n=0
for A,l,t,j,k in product([F(1,3),F(1),F(5,2)],[F(1,3),F(1,2),F(9,10)],
                         [F(-1,17),F(7,3),F(22)],range(2),range(2)):
    alt=altered(t)
    a,b=F(3,5),F(7,8)
    x,y=F(1,4),F(2,5)
    g=F(1),F(2),A,l
    control=[(2,(a,0)),(2,(0,b)),(2,(-a,0)),(2,(0,-b))]
    assert alt(control,*g)-vertex(control,*g)==64*t*a*a*b*b
    legs=control[:2]+[(j,(-x*a,0)),(j,((x-1)*a,0)),(k,(0,-y*b)),(k,(0,(y-1)*b))]
    assert tree(legs,*g,0,evaluate=alt)==tree(legs,*g,0)
    n+=1
print(n,"deformations change four-signal scattering and leave the two-signal tree unchanged.")
