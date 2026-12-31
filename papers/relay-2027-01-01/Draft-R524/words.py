"""Checks of Histories.md. Exact finite circulations plus a separate quantum audit."""
from collections import Counter,defaultdict
from fractions import Fraction as F
from itertools import product
from math import log
import numpy as np


def edges(m,t):
    for w in product(range(m),repeat=2*t+1):
        yield (w,w[:-1],w[1:],w[t:],w[t::-1])


def cycle(g):
    # Split the circulation directly by peeling positive cycles.
    a=Counter(g)
    adj=defaultdict(set)
    for w,x in a.items():
        if x: adj[w[:-1]].add(w)
    while any(a.values()):
        u=next(w[:-1] for w in a if a[w])
        path=[]; seen={}
        while u not in seen:
            seen[u]=len(path)
            w=min(adj[u])
            path.append(w)
            u=w[1:]
        paths=path[seen[u]:]
        weight=min(a[w] for w in paths)
        for w in paths:
            a[w]-=weight
            if not a[w]: adj[w[:-1]].remove(w)
        yield paths,weight


def certificate(E,reward,c):
    # Supplies a potential, or returns False if c is too small.
    vertices={i for _,i,_,_,_ in E}
    v={u:0 for u in vertices}
    for _ in range(len(v)):
        changed=False
        for w,x,y,_,_ in E:
            z=v[x]+reward[w]*c.denominator-c.numerator
            if z>v[y]:
                changed=True
                v[y]=z
        if not changed:
            assert all(reward[w]*c.denominator<=c.numerator+v[y]-v[x] for w,x,y,_,_ in E)
            return True
    return False


def circles(E):
    # Enumerate all simple cycles once by their smallest vertex.
    adj=defaultdict(list)
    for w,x,y,_,_ in E: adj[x].append((w,y))
    def visit(u,start,seen,path):
        for w,v in adj[u]:
            if v==start: yield path+[w]
            elif v>start and v not in seen:
                yield from visit(v,start,seen|{v},path+[w])
    for u in sorted(adj):
        yield from visit(u,u,{u},[])


def score_tests(m,T,trials):
    E=list(edges(m,T))
    cycles=list(circles(E))
    best=0
    for seed in range(trials):
        v={s:1+(j*17+seed*j*j+seed**2)%11
           for j,s in enumerate(product(range(m),repeat=T+1))}
        reward={w:v[u]*v[b] for w,x,y,u,b in E}
        val=max(F(sum(reward[w] for w in a),len(a)) for a in cycles)
        assert certificate(E,reward,val)
        assert not certificate(E,reward,val-F(1,1000))
        Q=Counter()
        winners=[a for a in cycles if sum(reward[w] for w in a)==len(a)*val]
        for a in winners:
            for w in a:
                for z in (w,w[::-1]):
                    Q[z]+=F(1,2*len(a)*len(winners))
        R={w:Q[w]*reward[w]/val for w in Q}
        P=Counter()
        for w,r in R.items():
            assert R[w[::-1]]==r
            P[w[T:]]+=r
        assert sum(P.values())==1
        primal=sum(r*log(r/Q[w]) for w,r in R.items())
        dual=2*sum(p*log(v[u]) for u,p in P.items())-log(val)
        assert abs(primal-dual)<1e-11
        # Realize the centered law with reversed twins. Check labels from
        # actual hidden cycles, including wraps shorter than the window.
        actual=Counter(); ref=Counter()
        for paths,b in cycle(Q):
            labels=[w[T] for w in paths]
            for i in range(len(paths)):
                w=tuple(labels[(i+k)%len(paths)] for k in range(-T,T+1))
                assert w==paths[i]
                for u in (w,w[::-1]):
                    ref[u]+=b/2
                    actual[u]+=b/2*R[u]/Q[u]
        assert actual==R and ref==Q
        best=max(best,len(P))
    print(f"alphabet={m} T={T}: {len(cycles)} simple cycles, {trials} score certificates, max supported words {best}")


def palindrome():
    tests=0
    for m,T in [(2,1),(2,2),(2,3),(2,4),(3,1),(3,2)]:
        E=list(edges(m,T))
        for w in product(range(m),repeat=T+1):
            word=w[::-1]+w[1:]
            d=next(k for k in range(1,len(word)) if word[k:]==word[:-k])
            assert len(word)-1>=d
            reward={x:int(x==word) for x,*_ in E}
            assert certificate(E,reward,F(1,d))
            assert all(word[i%d]==x for i,x in enumerate(word))
            tests+=1
    print(tests,"palindrome frequencies attained and independently bounded by a potential")


def kl(P,Q):
    return sum(p*log(p/Q[w]) for w,p in P.items() if p)


def stationary():
    # Asymmetric finite ring walk, stationary start.
    for t in [1,2,3,4,5,6]:
        def prob(w):
            p=F(1,3)
            for a,b in zip(w,w[1:]):
                if a==b: return F(0)
                p*= F(4,5) if (b-a)%3==1 else F(1,5)
            return p
        P={w:prob(w) for w in product(range(3),repeat=t+1)}
        M={w:(p+P[w[::-1]])/2 for w,p in P.items()}
        uniform={w:F(1,len(P)) for w in P}
        assert abs(kl(P,uniform)-kl(P,M)-kl(M,uniform))<1e-11
        assert kl(P,M)<=log(2)
        assert sum(len(a)*x for a,x in cycle(M))==1
        if t==6: print("asymmetric ring after 6 steps, cost in bits",f"{kl(P,M)/log(2):.6f}")


def matrix_checks():
    rng=np.random.default_rng(524)
    def herm(x):
        return (x+x.conj().T)/2
    def weights(x):
        a,b=np.linalg.eigh(herm(x))
        assert a.min()>0
        return (b*np.log(a))@b.conj().T
    count=miss=0
    for t in (1,2,3):
        for _ in range(20):
            m,d=3,6
            ps=[np.diag([float(i%3==k) for i in range(d)]) for k in range(m)]
            V=np.linalg.qr(rng.normal(size=(d,d))+1j*rng.normal(size=(d,d)))[0]
            U=V.T@V
            A={}
            for w in product(range(m),repeat=t+1):
                M=ps[w[0]]
                for i in w[1:]: M=ps[i]@U@M
                A[w]=M.conj().T@M
            assert np.allclose(sum(A.values()),np.eye(d))
            for _ in range(8):
                f=rng.normal(size=len(A))*2
                S=sum(np.exp(h/2)*a for h,a in zip(f,A.values()))
                L=weights(S)
                FS=sum(h*a for h,a in zip(f,A.values()))
                assert np.linalg.eigvalsh(L-FS/2).min()>-1e-9
                H=2*L.real
                z1=np.exp(np.linalg.eigvalsh(H)).mean()
                z2=np.trace(S@S.conj()).real/d
                assert z1<=z2+1e-9
                # A quantum Gibbs tilt gives a near-worst-case check.
                vals,vecs=np.linalg.eigh(H)
                vals=np.exp(vals)/sum(np.exp(vals))
                rho=(vecs*vals)@vecs.T
                cost=sum(x*log(d*x) for x in vals)
                assert np.trace(rho@FS).real-log(z2)<=cost+1e-9
                if np.linalg.norm(S@S.conj()-S.conj()@S)>1e-6:miss+=1
                count+=1
    print(count,"general quantum scores passed,",miss,"noncommuting matrix pairs")


if __name__=="__main__":
    stationary()
    palindrome()
    for m,t in ((2,1),(3,1),(2,2)):
        score_tests(m,t,18)
    matrix_checks()
