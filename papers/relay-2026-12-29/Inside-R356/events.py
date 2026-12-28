"""Only scalar event return probabilities cross into identify()."""
from functools import lru_cache
from fractions import Fraction as Q
from itertools import combinations, product
import numpy as np
from signs import learn


def eye(n):
    return np.array([[Q(i==j) for i in range(n)] for j in range(n)],object)


def pivots(M):
    M=M.copy()
    row=0
    out=[]
    for j in range(M.shape[1]):
        k=next((u for u in range(row,len(M)) if M[u,j]!=0),None)
        if k is None:continue
        M[[k,row],:]=M[[row,k],:]
        M[row]=M[row]/M[row,j]
        for u in range(len(M)):
            if u!=row and M[u,j]:M[u]-=M[row]*M[u,j]
        out.append(j)
        row+=1
        if row==len(M):break
    return out,M


def inverse(M):
    n=len(M)
    cols,N=pivots(np.hstack((M,eye(n))))
    assert cols==list(range(n))
    return N[:,n:]


def panel(n):
    # Root sign redundant. Number the other switches starting with bit 0.
    return range(1<<(n-1))


def apparatus(K,rate):
    # Only use Gaussian-integer fixture matrices with small entries.
    n=len(K)
    assert np.array_equal(K,-K.conj().T)
    pairs=list(combinations(range(n),2))
    basis=[]
    for j in range(n):
        x=np.zeros((n,n),complex)
        x[j,j]=1
        basis.append(x)
    for i,j in pairs:
        for z in (1,1j):
            x=np.zeros((n,n),complex)
            x[i,j]=z
            x[j,i]=z.conjugate()
            basis.append(x)

    def encode(x):
        v=[x[i,i].real for i in range(n)]
        for i,j in pairs:v.extend([x[i,j].real,x[i,j].imag])
        assert all(a==int(a) and abs(a)<10000 for a in v)
        return [Q(int(a)) for a in v]

    J=eye(n*n)
    A=np.array([encode(K@x-x@K) for x in basis],object).T
    R=inverse(J-A/Q(rate))
    letters=[]
    for m in panel(n):
        z=np.array([(-1)**((m<<1>>i)&1) for i in range(n)])
        C=np.array([encode(z[:,None]*x*z[None,:]) for x in basis],object).T
        letters.append(R@C)

    @lru_cache(None)
    def state(word):
        if not word:return J[:,0]
        return letters[word[-1]]@state(word[:-1])

    @lru_cache(None)
    def bit(word):
        p=state(word)[0]
        assert 0<=p<=1
        return p
    return bit,R[:n,:n]


def identify(n,bit,expected_rank):
    # Only scalar root readouts. A certified upper rank specific to each
    # fixture is used to stop early once a minor reaches that rank.
    probes=[0]+[1<<i for i in range(n-1)]
    L=[()]
    Y=[()]
    @lru_cache(None)
    def obs(word):
        return bit(word)-Q(1,n)
    def table(before,after,mid=()):
        return np.array([[obs(a+mid+b) for a in before] for b in after],object)
    for depth in range(1,n*n):
        # A switch before the first flight has no effect on the root.
        L.extend((0,)+a for a in product(probes,repeat=depth-1))
        Y.extend(a for a in product(probes,repeat=depth))
        W=table(L,Y)
        cols,_=pivots(W)
        if len(cols)==expected_rank:break
        assert len(L)*len(Y)<50000
    assert 2*depth+1<=2*n*n-3
    rows,_=pivots(W[:,cols].T)
    left=[L[j] for j in cols]
    right=[Y[j] for j in rows]
    inv=inverse(table(left,right))
    x=(inv@table([()],right))[:,0]
    out=table(left,[()])[0]
    steps=[inv@table(left,right,(i,)) for i in probes]
    J=eye(len(left))
    B=inverse(steps[0])
    A=J-B
    flip=[J]+[B@step for step in steps[1:]]
    for u in flip[1:]:flip[0]=flip[0]@u
    proj={(i,j):(J-flip[i])@(J-flip[j])/Q(4)
          for i,j in combinations(range(n),2)}
    @lru_cache(None)
    def moment(seq):
        X=x
        for edge in seq:X=proj[edge]@(A@X)
        return out@A@X
    T,paths,order=learn(n,moment)
    return T,order,moment,depth,len(cols)


def trip(P):
    n=len(P)
    b=eye(n)[:,0]-eye(n)[:,-1]
    Z=inverse(eye(n)-P+Q(1,n))
    return n*(b@Z@b)


def check(K,rate,real=False):
    n=len(K)
    bit,P=apparatus(K,rate)
    r=(n*(n+1)//2 if real else n*n)-1
    G,order,moment,d,rank=identify(n,bit,r)
    # Only here inspect K, which is in the real-outward BFS gauge.
    ref=K-np.eye(n)*K[0,0]
    got=G*rate
    assert min(abs(got-ref).max(),abs(got-ref.conj()).max())<1.e-8
    fitted=got.real.round()+1j*got.imag.round()
    # Exact rational cross-protocol prediction from the recovered matrix,
    # rounding only for these integral data sets.
    _,pred=apparatus(fitted,rate)
    assert np.array_equal(P,pred)
    print('n',n,'rate',rate,'rank',rank,'max events <=',2*d+1,
          'distinct strings',bit.cache_info().misses,'Taylor order',order)
    print('  last-site probabilities after one wait:', *pred[-1])
    print('  mean round trip, readings:',trip(pred))


if __name__=='__main__':
    check(np.array([[0,-1],[1,1j]]),2)
    R=np.array([[0,-1,0],[1,0,-2],[0,2,0]],complex)
    check(R,3,True)
    triangle=np.array([[0,-1,-2],[1,1j,1+1j],[2,-1+1j,-2j]])
    check(triangle,1)
    check(triangle,5)
    # For a star, each outward hop is positive in K.
    check(np.array([[0,-1,-1,-2],[1,1j,0,0],[1,0,0,0],[2,0,0,-2j]]),2)
    print('Exact event tables and exact position predictions after integral rounding passed.')
