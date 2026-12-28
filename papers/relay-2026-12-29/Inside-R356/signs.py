"""One return port. The learner only calls scalar projected return moments."""
from itertools import product, combinations
from functools import lru_cache
from math import sqrt
import numpy as np


def pair(i,j):
    assert i!=j
    return (min(i,j),max(i,j))


def oracle(K, raw=False):
    assert np.max(abs(K+K.conj().T))<1e-10
    root=np.zeros_like(K,dtype=complex)
    root[0,0]=1
    def step(X):
        return K@X-X@K
    @lru_cache(maxsize=None)
    def arrive(seq):
        if not seq:return root
        i,j=seq[-1]
        X=step(arrive(seq[:-1]))
        Y=np.zeros_like(X)
        Y[i,j]=X[i,j];Y[j,i]=X[j,i]
        return Y

    def full(seq):
        # Explicit signed sum of measured mixed-derivative moments.
        tot=0.
        for settings in product(range(4),repeat=len(seq)):
            X=root.copy()
            parity=1
            for (i,j),mask in zip(seq,settings):
                X=step(X)
                for site,bit in ((i,1),(j,2)):
                    if mask&bit:
                        X[site]*=-1
                        X[:,site]*=-1
                        parity*=-1
            tot+=parity*step(X)[0,0].real
        return tot/4**len(seq)

    @lru_cache(maxsize=None)
    def scalar(seq):
        value=step(arrive(seq))[0,0].real
        if raw:
            observed=full(seq)
            assert abs(observed-value)<1e-8
            return observed
        return value
    return scalar


def learn(n, moment):
    # A virtual vector is a list of pairs (coefficient, ordered pair history).
    def move(v,i,j,factor=1.):
        return [(a*factor,w+(pair(i,j),)) for a,w in v]
    def scale(x,v):
        return [(x*a,w) for a,w in v]
    max_order=0
    def dot(v,w):
        nonlocal max_order
        s=0.
        for a,L in v:
            for b,M in w:
                if L[-1]!=M[-1]:continue
                seq=M+L[:-1][::-1]
                max_order=max(max_order,len(seq)+1)
                assert max_order<=2*n
                s+=a*b*(-1)**len(L)*moment(seq)
        return s/2
    paths={0:[0]}
    R={0:[(1.,())]}
    h={}
    queue=[0]
    candidates={}
    for i in queue:
        for j in range(1,n):
            if j==i:continue
            v=move(R[i],j,0)
            sq=dot(v,v)
            assert sq>-1e-7
            if sq<1e-10:continue
            h[j,i]=sqrt(sq)
            if j not in paths:
                paths[j]=paths[i]+[j]
                queue.append(j)
                R[j]=scale(1/h[j,i],v)
            candidates[j,i]=v
    assert len(queue)==n,'root disconnected'
    K=np.zeros((n,n),complex)
    for i in paths:
        if i and (i,0) in h:
            K[i,0]=h[i,0]
            K[0,i]=-h[i,0]
    hidden=[(i,i,move(R[i],i,0)) for i in range(1,n)]
    for i,j in combinations(range(1,n),2):
        if (j,i) not in candidates:continue
        if len(paths[i])>len(paths[j]):i,j=j,i
        v=candidates[j,i]
        real=dot(R[j],v)
        K[j,i]=real; K[i,j]=-real
        hidden.append((j,i,v+scale(-real,R[j])))

    def walk(v,source,target):
        if source==target:return v
        a,b=paths[source],paths[target]
        common=0
        while common<min(len(a),len(b)) and a[common]==b[common]:
            common+=1
        if common>1:
            # The root remains the second index.
            for u in range(len(a)-1,common-1,-1):
                p,c=a[u],a[u-1]
                v=move(v,c,0,-1/h[p,c])
            for p,c in zip(b[common-1:],b[common:]):
                v=move(v,c,0,1/h[c,p])
        else:
            # Send the second index out along the target arm, then take
            # the first index back. Restore ordering by conjugating.
            for p,c in zip(b,b[1:]):
                v=move(v,source,c,1/h[c,p])
            for p,c in zip(a[:0:-1],a[-2::-1]):
                v=move(v,c,target,-1/h[p,c])
            v=scale(-1,v)
        return v
    norm=[dot(v,v) for _,_,v in hidden]
    if norm and max(norm)>1.e-9:
        pivot=int(np.argmax(norm))
        s,_,v=hidden[pivot]
        for a,(j,i,u) in zip(norm,hidden):
            entry=dot(walk(v,s,j),u)/sqrt(norm[pivot])
            assert abs(a-entry**2)<2e-6
            K[j,i]+=1j*entry
            if i!=j:K[i,j]+=1j*entry
    return K,paths,max_order


def check(K,raw=False):
    n=len(K)
    source=oracle(K,raw)
    T,paths,order=learn(n,source)
    # Only here does the audit compare with the generator used by the oracle.
    phase=np.ones(n,complex)
    for j,route in paths.items():
        if j==0:continue
        i=route[-2]
        phase[j]=phase[i]*K[j,i].conjugate()/abs(K[j,i])
    ref=phase[:,None]*K*phase[None,:].conjugate()-np.eye(n)*K[0,0]
    assert min(np.max(abs(T-ref)),np.max(abs(T-ref.conj())))<1.e-6
    return order,source.cache_info().misses


def path_test(n):
    K=np.zeros((n,n),complex)
    for i in range(n-1):
        K[i+1,i]=1
        K[i,i+1]=-1
    K[-1,-1]=-1j
    order,count=check(K,raw=n==2)
    assert order==2*n
    # Exact difference of Taylor derivatives of uninterrupted probabilities.
    # Form the two real arrays of the commutator recurrence without floats.
    def jet(b):
        W={(0,0):(1,0)}
        R=[]
        for t in range(2*n+1):
            R.append(W.get((0,0),(0,0))[0])
            Y={}
            for (i,j),(x,y) in W.items():
                h=b*((j==n-1)-(i==n-1))
                for a,c,r,s in [(i+1,j,x,y),(i-1,j,-x,-y),
                                (i,j+1,x,y),(i,j-1,-x,-y),(i,j,-h*y,h*x)]:
                    if 0<=a<n and 0<=c<n:
                        u,v=Y.get((a,c),(0,0))
                        Y[a,c]=u+r,v+s
            W=Y
        return R
    for b in (1,2,3):
        assert [p-q for p,q in zip(jet(b),jet(0))]==[0]*(2*n)+[2*(-1)**n*b*b]
    return count


if __name__=='__main__':
    rng=np.random.default_rng(356)
    print('Exact path derivative differences and worst-case learner order, n=2..15')
    print('scalar queries:',*[path_test(n) for n in range(2,16)])
    K=np.array([[1j,1+2j,-1],[-1+2j,-2j,1j],[1,1j,3j]])
    print('Triangle, full four-setting expansion, order and queries:',check(K,True))
    total=0
    for links in product((0,1,1j),repeat=6):
        K=np.zeros((4,4),complex)
        for (i,j),v in zip(combinations(range(4),2),links):
            K[j,i]=v
            K[i,j]=-np.conj(v)
        if np.linalg.matrix_power(np.eye(4)+abs(K),3)[0].min()==0:continue
        K+=np.diag(1j*rng.integers(-2,3,size=4))
        check(K)
        total+=1
    print('All connected labelled four-site link patterns (0,1,i):',total)
    for n in range(2,13):
        for trial in range(30):
            K=np.diag(1j*rng.integers(-4,5,size=n))
            for i in range(1,n):
                parent=rng.integers(0,i)
                for j in range(i):
                    if j==parent or rng.random()<[0,0.18,0.8][trial%3]:
                        K[i,j]=rng.uniform(0.5,2)*np.exp(2j*np.pi*rng.random())
                        K[j,i]=-np.conj(K[i,j])
            check(K)
    print('330 random complex trees and networks, n=2..12')
    print('All generators recovered within 1e-6 modulo the stated freedoms.')
