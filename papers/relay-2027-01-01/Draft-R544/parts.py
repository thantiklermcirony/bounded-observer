"""One-system precursor. Run with Python 3.11 and NumPy, assertions enabled."""
from itertools import combinations, product
from math import prod, sqrt
from functools import reduce
import numpy as np

# An integer pair (a,b) denotes a+b*sqrt(3). Compare squared integers only
# after checking signs. We store twice the unnormalised sum for exactness.
def pos(a,b):
    if b==0: return a>0
    if a==0: return b>0
    if a>0 and b>0: return True
    if a<0 and b<0: return False
    return a*a>3*b*b if a>0 else 3*b*b>a*a
def improve(x,y):
    return pos(x[0]-y[0],x[1]-y[1])
def blocks():
    for u in product(range(1,28),repeat=3):
        b=prod(u)
        if b>27 or min(u)>=3: continue
        mask=sum(1<<j for j,x in enumerate(u) if x>=2)
        yield b,mask,(2*b*sum(x>=4 for x in u),b*u.count(3)),u
def envelope():
    # Maximum over arbitrary multisets of irreducible blocks, multiplicities allowed.
    # Flags track which components could contain a noncommuting pair.
    dp={(0,0):((0,0),[])}
    opts=list(blocks())
    for n in range(28):
        for flags in range(8):
            if (n,flags) not in dp: continue
            (a,b),path=dp[n,flags]
            for m,j,(c,d),u in opts:
                if n+m>27: continue
                k=(n+m,flags|j)
                val=(a+c,b+d)
                if k not in dp or improve(val,dp[k][0]):
                    dp[k]=val,path+[u]
    ties=[]
    for (n,flags),((a,b),path) in dp.items():
        if flags!=7: continue
        lhs=(25*a,25*b)
        rhs=(64*n,18*n)
        assert not improve(lhs,rhs),(n,path,a,b)
        if lhs==rhs: ties.append((n,sorted(tuple(sorted(u)) for u in path)))
    assert ties==[(25,[(1,3,3),(1,4,4)])]
    print('Admissible block types',len(opts),'reachable size/mask states',len(dp))
    print('Equality in upper envelope',ties)
    print('Threshold',(32+9*sqrt(3))/25)

def clock(n):
    return np.diag(np.exp(2j*np.pi*np.arange(n)/n)),np.roll(np.eye(n),1,axis=0)
def gates(u):
    return [reduce(np.kron,[op if k==j else np.eye(d) for k,d in enumerate(u)])
            for j,n in enumerate(u) for op in clock(n)]
def plus(a,b):
    return np.block([[a,np.zeros((len(a),len(b)))],[np.zeros((len(b),len(a))),b]])
def returns(g):
    n=len(g[0])
    return {(i,j):np.trace(g[i]@g[j]@g[i].conj().T@g[j].conj().T)/n
            for i,j in combinations(range(6),2)}
def test(g,score):
    n=len(g[0])
    for u in g: assert np.linalg.norm(u@u.conj().T-np.eye(n))<1e-11
    rng=np.random.default_rng(543)
    v=np.linalg.qr(rng.normal(size=(n,n))+1j*rng.normal(size=(n,n)))[0]
    perm=rng.permutation(6)
    h=[v@g[i]@v.conj().T for i in perm]
    orig=returns(g)
    r=returns(h)
    assert all(abs(z-(orig[i,j] if i<j else orig[j,i].conjugate()))<1e-11
               for (p,q),z in r.items() for i,j in [(perm[p],perm[q])])
    edges=[ij for ij,z in r.items() if 1-z.real>1e-10]
    assert len(edges)==3 and len(set(sum(edges,())))==6
    val=sum(abs(r[ij].imag) for ij in edges)
    assert abs(score-val)<1e-10
    print('Scrambled D',n,'edges',edges,'score',round(val,11))
    return r
def words(g):
    w=np.eye(len(g[0]),dtype=complex)[None,:,:]
    for u in g: w=np.concatenate((w,w@u,w@u.conj().T))
    return w.reshape(len(w),-1)/sqrt(len(g[0]))
def noisy():
    g=gates((3,3,3))
    w=words(g)
    exact=w@w.conj().T
    assert np.max(abs(exact-np.eye(729)))<1e-12
    # A coherent perturbation that spoils exact separation.
    g[0]=np.diag(np.exp(1j*np.arange(27)*0.0001))@g[0]
    r=returns(g)
    omega=np.exp(2j*np.pi/3)
    err=lambda z,a:sqrt(max(0.,2-2*(a.conjugate()*z).real))
    e=max(err(z,omega) for (i,j),z in r.items() if i//2==j//2)
    d=max(err(z,1) for (i,j),z in r.items() if i//2!=j//2)
    assert d>1e-6
    bound=2*(e+4*d)/sqrt(3)
    w=words(g)
    gram=w@w.conj().T
    off=np.max(abs(gram-np.eye(729)))
    assert off<=bound+1e-11
    ranklow=729/(1+728*bound**2)
    assert ranklow>26**2
    print('Noisy example, off diagonal / bound',round(off,8),round(bound,8))
    print('Rank lower bound',round(ranklow,5),'threshold on e+4d',round(sqrt(159/(4*728*676)),10))
def control():
    # Put VU in the upper path, UV in the lower path and trace out the system.
    from math import log,ceil,exp
    for g in [gates((3,3,3)),[plus(x,y) for x,y in zip(gates((4,4,1)),gates((1,3,3)))]]:
        n=len(g[0])
        for (i,j),z in returns(g).items():
            a,b=g[i],g[j]
            h=np.vstack([b@a,a@b])/sqrt(2*n)
            reduced=np.trace((h@h.conj().T).reshape(2,n,2,n),axis1=1,axis2=3)
            assert abs(2*reduced[1,0]-z)<1e-12
    threshold=159/(4*728*676*68)
    m=ceil(log(20)/threshold)
    assert m==2522046 and exp(-m*threshold)<0.05
    print('Coherent order checks',30,'ideal validation trials',15*m)
def phase():
    # Direct sum of inequivalent central cube phases, still a full 27-level algebra
    # after removing central roots. Here only one of the six phases changes.
    g=gates((3,3,3))
    h=[plus(a,a*np.exp(.4j if i==1 else 0j)) for i,a in enumerate(g)]
    assert np.linalg.norm(np.linalg.matrix_power(h[1],3)-np.eye(54))>1
    v=plus(np.eye(27),np.eye(27)*np.exp(.4j))
    assert np.linalg.norm(v.conj().T@h[1]-plus(g[1],g[1]))<1e-12
    test(h,3*sqrt(3)/2)
if __name__=='__main__':
    if not __debug__: raise RuntimeError('Assertions are required')
    envelope()
    a,b=gates((4,4,1)),gates((1,3,3))
    test([plus(x,y) for x,y in zip(a,b)],(32+9*sqrt(3))/25)
    test(gates((3,3,3)),3*sqrt(3)/2)
    phase()
    noisy()
    control()
