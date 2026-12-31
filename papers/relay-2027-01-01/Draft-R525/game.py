"""Integer measurement matrices, exact list identities, sharp feedback-free local control."""
from itertools import product
from fractions import Fraction as F
import numpy as np

pairs=list(product((0,1),repeat=2))
answers=list(product((0,1),repeat=4))
A=np.array([[[1,0],[0,-1]],[[0,1],[1,0]]],dtype=int)
B=np.array([[[3,4],[4,-3]],[[3,-4],[-4,-3]]],dtype=int)
I=np.eye(2,dtype=int)
U=np.eye(4,dtype=int)
v=np.array([1,0,0,1])
P=np.outer(v,v)  # 2H

def hit(x,y,a,b):
    return (a^b)==x*y

def failat(s):
    return frozenset((x,y) for x,y in pairs if not hit(x,y,s[x],s[2+y]))

def matrices():
    print("Exact projector checks. Entries in units of 1/20 of herald mass.")
    total=0
    for x,y in pairs:
        weights=[]
        proj=[]
        for a,b in pairs:
            M=np.kron(I+(-1)**a*A[x],5*I+(-1)**b*B[y])
            assert np.array_equal(M,M.T) and np.array_equal(M@M,20*M)
            proj.append(M)
            K=M@P  # actual joint path is K/40
            j=(8+x) if hit(x,y,a,b) else (2-x)
            assert np.array_equal(K.T@K,40*j*P)
            weights.append(j)
            if hit(x,y,a,b):total+=j
        assert np.array_equal(sum(proj),20*U)
        for a,b in product(range(4),repeat=2):
            if a!=b:assert np.all(proj[a]@proj[b]==0)
        print(x,y,*weights)
    assert F(total,80)==F(17,20)
    print("Win",F(total,80),"local maximum",max(1-F(len(failat(s)),4) for s in answers))

def boundary(q,tau):
    assert q>0 and tau>=0
    # All scalar pairs sum exactly to one. Triples are shifted by -tau per entry.
    r={20:q}
    r[2]=(q+27*tau)/10
    r[1]=(r[2]+3*tau)/2
    for j in (4,8,16):r[j]=2*r[j//2]-3*tau
    c={j:1-x for j,x in r.items()}
    assert all(0<=p<=1 for p in [*r.values(),*c.values()])
    for i,j in [(1,1),(2,2),(4,4),(8,8),(16,4)]:
        row=(r[i]-tau,r[j]-tau,c[i+j]-tau)
        assert min(row)>=0 and sum(row)==1
        assert abs(r[i]+r[j]-r[i+j])==3*tau
    L={j:r[j]+2*tau for j in (1,2)}
    for j in (1,2):
        assert L[j]-tau+c[j]-tau==1 and min(L[j],c[j])>=tau
    p=1-sum(L.values())/q
    assert F(17,20)-p==191*tau/(20*q)
    return L,p

def local(q):
    tau=2*q/191
    L,p=boundary(q,tau)
    assert p==F(3,4)
    # Assign an equal mixture to complementary deterministic strategies
    # losing at one specified setting pair.
    weights={}
    for x,y in pairs:
        two=[s for s in answers if failat(s)=={(x,y)}]
        assert len(two)==2
        for s in two:weights[s]=L[2-x]/q
    assert sum(weights.values())==1 and min(weights.values())>=0
    for x,y in pairs:
        for a,b in pairs:
            joint=sum(w for s,w in weights.items() if s[x]==a and s[2+y]==b)
            if not hit(x,y,a,b):
                assert q*joint==L[2-x]
            else:assert q*joint==q/2-L[2-x]
    return tau,weights


def residual(rng,n,k):
    b=rng.normal(size=(k,n,n))+1j*rng.normal(size=(k,n,n))
    b/=np.sqrt(2*n*k)
    star=lambda x:x.conj().T
    m=lambda x:np.vdot(x,x).real
    x=sum(star(w)@w for w in b)
    L=sum(m(w) for w in b)
    H=sum(m(w@star(z)) for w,z in product(b,repeat=2))
    R=sum(m(w@w) for w in b)
    gap=m(x-np.eye(n))
    gap+=sum(m(w@star(z)) for i,w in enumerate(b) for j,z in enumerate(b) if i!=j)
    gap+=sum(m(star(w)@w-w@star(w)) for w in b)/2
    assert gap>=0 and abs(2*H+n-2*L-R-gap)<1e-9


if __name__=="__main__":
    if not __debug__:raise RuntimeError("Enable assertions.")
    matrices()
    for i in range(1,100):
        q=F(i,100)
        if q<=F(191,193):
            local(q)
            for j in range(11):
                boundary(q,2*q*j/(10*191))
    q=F(1,4)
    tau,w=local(q)
    print("Herald",q,"first local radius",tau,"decimal",round(float(tau),9))
    for s,z in sorted(w.items()):print("".join(map(str,s)),z)
    rng=np.random.default_rng(525)
    for _ in range(60):
        for n,k in [(2,2),(3,4),(5,3),(9,7)]:
            residual(rng,n,k)
    print("240 echo decompositions passed")
