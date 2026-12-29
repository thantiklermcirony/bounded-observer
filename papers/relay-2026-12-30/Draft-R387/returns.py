"""Finite comparisons for Returns.md and Order.md. Requires the sibling R386."""
import itertools as it
import math
import sys
from collections import Counter
from fractions import Fraction as Q
from pathlib import Path
import numpy as np

sys.path.insert(0,str(Path(__file__).resolve().parent.parent/'Draft-R386'))
from count import rows,solve


def shape_test():
    print("bits  graphs  connected with all bits  square-closed  orders")
    for m in (1,2,3):
        n=1<<m
        base=[(i,i|1<<j) for i in range(n) for j in range(m) if not i>>j&1]
        squares=[]
        for i in range(n):
            for a,b in it.combinations([1<<j for j in range(m) if not i>>j&1],2):
                squares.append([(i,i+a),(i,i+b),(i+a,i+a+b),(i+b,i+a+b)])
        counts=Counter()
        for k in range(1<<len(base)):
            edges={e for j,e in enumerate(base) if k>>j&1}
            if not edges:continue
            S={next(iter(edges))[0]}
            for _ in range(n):
                for x,y in edges:
                    if x in S or y in S:S.update((x,y))
            if any(x not in S for x,y in edges): continue
            if not all(len({x>>a&1 for x in S})==2 for a in range(m)):continue
            counts['connected']+=1
            diamond=all(((a in edges and b in edges)==(c in edges and d in edges))
                         for a,b,c,d in squares)
            pred=tuple(sum(1<<a for a in range(m) if a!=b and
                          all(x>>a&1 for x in S if x>>b&1)) for b in range(m))
            recovered=S==set(rows(pred)) and edges=={(x,y) for x,y in base if x in S and y in S}
            assert diamond==recovered
            counts['diamond']+=diamond
            counts['ideal']+=recovered
        print(m,1<<len(base),counts['connected'],counts['diamond'],counts['ideal'])


def diagonalized(H):
    e,v=np.linalg.eigh(H)
    return lambda t:(v*np.exp(-1j*t*e))@v.T.conj()


def contacts():
    tests=0
    for r in range(1,5):
        labels=range(1<<r)
        costs=sorted(x.bit_count() for x in labels)
        for m in range(1,1+len(labels)):
            best=m
            for columns in it.combinations(labels,m):
                best=min(best,max(sum((x>>j)&1 for x in columns) for j in range(r)))
                tests+=1
            assert best==(sum(costs[:m])+r-1)//r
    print("Exact minimum contact checks, column subsets for r=1 through 4:",tests)
    def cost(r,m):
        return (sum(sorted(x.bit_count() for x in range(1<<r))[:m])+r-1)//r
    print("8 marks | switches 3 to 7 | minimum largest switch:",[cost(r,8) for r in range(3,8)])


def context():
    print("Two bits | lower weight | gain | pass middle AND full at pi/4 per step | leading coefficient")
    for a in (1,1.5,1.8):
        x,y=np.sqrt([a,2-a])
        K=np.array([[0,x,y,0],[x,0,0,x],[y,0,0,y],[0,x,y,0]])
        X=np.tril(K,-1)
        assert np.allclose(X.T@X-X@X.T,np.diag([2,0,0,-2]))
        U=diagonalized(K)
        def dephase(t):
            p=abs(U(t))**2
            return (p[3,1:3]@p[1:3,0])
        D=a*a+(2-a)**2
        assert abs(dephase(np.pi/4)-D/16)<1e-12
        N=17
        modes=np.arange(-8,9)
        coef=np.fft.fft([dephase(j*2*np.pi/N) for j in range(N)])/N
        d=sum(coef[k%N]*(1j*k)**4/24 for k in modes)
        assert abs(d-D)<1e-10
        print(f"{a:.1f} {4/D:.8f} {dephase(np.pi/4):.8f} {d.real:.6f}")
    # A sign on the last edge leaves all diagonal d intact.
    X=np.array([[0,0,0,0],[1,0,0,0],[1,0,0,0],[0,1,-1,0]],int)
    D=X.T@X-X@X.T
    assert np.array_equal(np.diag(D),[2,0,0,-2]) and abs(D[1,2])==2
    print("Square with one reversed sign: basis acceleration test passes, coherent gap",4*abs(D[1,2]))


def walk(I,a,S):
    y=I^(1<<a)
    return y if y in S else I


def query(path,a,S):
    x=0
    for b in path:x=walk(x,b,S)
    x=walk(x,a,S)
    for b in reversed(path):x=walk(x,b,S)
    return x!=0


def learn(m,S):
    path=[]
    calls=0
    labels=list(range(m))[::-1]
    for j in range(m):
        for a in labels:
            if a in path:continue
            calls+=1
            if query(path,a,S):
                path.append(a)
                break
        assert len(path)==j+1
    pred=[0]*m
    for ban in labels:
        chosen=[]
        for a in path:
            if ban==a:continue
            calls+=1
            if query(chosen,a,S):chosen.append(a)
            else:pred[a]|=1<<ban
    assert calls<=2*m*m
    return tuple(pred),calls


def small():
    total=0
    accepted=0
    runs=0
    nsites=0
    for m in range(1,6):
        for p in it.product(*(range(2**i) for i in range(m))):
            if any(p[k] & ~p[j] for j in range(m) for k in range(j) if p[j]>>k&1):
                continue
            total+=1
            R=rows(p)
            q,n=learn(m,set(R))
            assert q==p
            runs+=n
            w=solve(R.values(),[m-2*i.bit_count() for i in R])
            if w is None or min(w)<=0:continue
            accepted+=1
            assert min(w)>=1 and max(w)<=m*m
            S=sorted(R)
            e={0:1}
            tail={S[-1]:1}
            for i in S[1:]:
                e[i]=sum(e[j] for j in e if (i^j).bit_count()==1)
            for i in S[-2::-1]:
                tail[i]=sum(tail[j] for j in tail if (i^j).bit_count()==1)
            assert e[S[-1]]==tail[0]
            for i in S:
                k=i.bit_count()
                v=Q(e[i],math.factorial(k))**2*math.prod(w[j] for j in range(m) if i>>j&1)
                assert v==Q(math.comb(m,k)*e[i]*tail[i],tail[0]) and v>=1
                nsites+=1
    print("Recovered orders, ideal blank queries, mean-law orders, exact prefix weights:",
          total,runs,accepted,nsites)
    assert total==407


def pulses():
    # A diamond with four distinct codes, including zero.
    pred=(0,1,1,7)
    S=sorted(rows(pred))
    m=len(pred)
    R=rows(pred)
    w=solve(R.values(),[m-2*i.bit_count() for i in R])
    T=[np.array([[math.sqrt(w[a]) if x^y==1<<a else 0. for x in S] for y in S])
       for a in range(m)]
    H=sum(T)
    U=diagonalized(H)
    rank=np.array([i.bit_count() for i in S])
    phase=np.diag(np.exp(1j*np.pi/3*rank))
    def character(i,h):return (-1)**((i&h).bit_count())
    masks=[np.array([math.prod(character(a,h) for a in range(m) if x>>a&1)
                     for x in S]) for h in range(4)]
    def primitive(a,n,symmetric=False):
        V=np.eye(len(S))
        G=np.zeros_like(H)
        for h,v in enumerate(masks):
            sign=character(a,h)
            G+=sign*H*np.outer(v,v)/4
            V=(U(sign/(2*m*n*4*(1+symmetric)))*np.outer(v,v))@V
        assert np.allclose(T[a],G)
        return np.linalg.matrix_power(V.T@V if symmetric else V,n)
    def boost(V,levels):
        for _ in range(levels):
            V=V@phase.conj().T@V.conj().T@phase@V
        return V
    def trial(ops):
        bad=[]
        for x in S:
            path=[a for a in range(m) if x>>a&1]
            W=np.eye(len(S))
            for a in path:W=ops[a]@W
            for b in range(m):
                prob=abs((W.conj().T@ops[b]@W)[0,0])**2
                bad.append(abs(prob-float(walk(x,b,S)==x)))
        return max(bad)
    for a in range(m):
        V=diagonalized(T[a])(1/(2*m))
        z=boost(V,1)
        assert np.allclose(abs(np.diag(z))**2,abs(np.diag(V))**6)
    for n in [1,4,16,64,256]:
        err=trial([boost(primitive(a,n),6) for a in range(m)])
        rev=trial([boost(primitive(a,n,True),6) for a in range(m)])
        print(f"Diamond, six levels, {n:3d} cycles, worst of 24 trials (forward, symmetric): {err:.8f} {rev:.8f}")
    assert err<1e-3


if __name__=="__main__":
    shape_test()
    contacts()
    context()
    small()
    pulses()
