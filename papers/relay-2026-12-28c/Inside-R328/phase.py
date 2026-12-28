"""Reconstruct a phase from a finite word. Exact enumeration and perturbed finite matrices."""
from itertools import product
from math import log2
import numpy as np

def period(w):
    return next(i for i in range(1,len(w)+1) if w[i:]==w[:-i])

def decoder(w,starts):
    """One list of relative-time tests for each true phase. No inspection of an actual trajectory."""
    paths={}
    def node(J,queries):
        if len(J)==1:
            paths[J[0]]=queries
            return
        a,b=J[0],J[-1]
        delta=b-a
        t=next(i for i in range(len(w)-delta) if w[i]!=w[i+delta])-a
        assert t not in queries
        sets={}
        for x in J:
            assert 0<=x+t<len(w)
            sets.setdefault(w[x+t],[]).append(x)
        assert len(sets)>=2
        for group in sets.values():
            node(group,queries+[t])
    node(list(starts),[])
    return paths

def exhaustive():
    count=0
    negative=0
    for alphabet,m in [(2,12),(3,8)]:
        for n in range(1,m+1):
            for w in product(range(alphabet),repeat=n):
                p=period(w)
                assert all(w[i]==w[i%p] for i in range(len(w)))
                paths=decoder(w,range(p))
                assert len(paths)==p
                count+=1
                negative+=any(min(q,default=0)<0 for q in paths.values())
                assert all(len(q)<p for q in paths.values())
    print("Words checked",count,"trees using a backward test",negative)
    assert period('00000111')==8 and period('010101')==2
    print("Delayed and held 00000111 uses 8 phases. Repeated 010101 uses 2.")
    print("Challenge 01011, candidate final suffix 1 can coincide with earlier 1.")
    print("Relative test offsets",decoder("01011",range(period("01011"))))

rng=np.random.default_rng(328)
def rand(n):
    return rng.normal(size=(n,n))+1j*rng.normal(size=(n,n))
def perturb(n,scale):
    a=rand(n)
    e,v=np.linalg.eigh((a+a.conj().T)/np.sqrt(n))
    return (v*np.exp(1j*scale*e))@v.conj().T

def orbit(w,r,noise=0,extra=False):
    # A physical space, one label per phase with r states, plus a second sector.
    p=period(w)
    m=p+int(extra)
    D=2*m*r
    v=np.eye(D,dtype=complex)
    U=np.roll(v[:m*r,:m*r],r,axis=0)
    H=np.linalg.qr(rand(r))[0]
    U[:r,-r:]=H
    u=v.copy()
    u[:m*r,:m*r]=U
    if not extra:
        assert np.allclose(np.linalg.matrix_power(U,p),np.kron(np.eye(p),H))
        for t in range(1,2*p+1):
            expected=p*np.trace(np.linalg.matrix_power(H,t//p)) if t%p==0 else 0
            assert abs(np.trace(np.linalg.matrix_power(U,t))-expected)<1e-9
    Q=perturb(D,noise)
    u=perturb(D,noise)@u
    P=v[:,:r]
    C=v[:,:p*r]@v[:,:p*r].T
    tag=P@P.T
    z=np.repeat(np.array([int(i) for i in w[:p]]+[0]*(2*m-p)),r)
    tests=[Q@np.diag(z==i)@Q.conj().T for i in range(max(z)+1)]
    def power(j):return np.linalg.matrix_power(u,j)
    def norm(X):return float(np.linalg.norm(X,'fro')**2/r)
    vecs=[power(j)@P for j in range(max(len(w),p+1))]
    words=[norm((v-tests[int(letter)])@vecs[j]) for j,letter in enumerate(w)]
    leak=[norm((v-C)@x) for x in vecs[:p+1]]
    a=[x@x.conj().T for x in vecs[:p+1]]
    ret=[norm(tag@x) for x in vecs[:p+1]]
    miss=[norm(C-sum(a[j:j+p])) for j in (0,1)]
    assert ret[p]>=1-sum(miss)-1e-8
    cross=sum((p-i)*ret[i] for i in range(1,p))
    for j in range(2):
        exact=np.trace(C).real/r-p+2*sum(leak[j:j+p])+2*cross
        assert abs(miss[j]-exact)<1e-7
    bounds=[]
    for d in range(1,p):
        b=min((np.sqrt(words[i])+np.sqrt(words[i+d]))**2
              for i in range(len(w)-d) if w[i]!=w[i+d])
        assert ret[d]<=b+1e-9
        bounds.append((p-d)*b)
    bound=1-2*(np.trace(C).real/r-p)-2*(sum(leak[:-1])+sum(leak[1:]))-4*sum(bounds)
    assert ret[p]+1e-7>=bound
    # All coherent phase tests performed on a single hypothetical input, no cloning.
    summa=0*C
    for j,path in decoder(w,range(p)).items():
        M=C.copy()
        for t in path:
            V=power(t)
            M=V.conj().T@tests[int(w[j+t])]@V@M
        assert norm(M@vecs[j])>=1-4*(sum(words)+leak[j])-1e-7
        summa+=M.conj().T@M
    assert np.linalg.eigvalsh(C-summa).min()>-1e-7
    return ret[p],bound,sum(words),leak[p]

def examples():
    exhaustive()
    print("Clock check. p=6 rank 2. Error, tag return, lower bound, total letter error, final leak.")
    for scale in [0.,1e-4,1e-3,.01,.05]:
        vals=orbit("000001",2,scale)
        print("%.4f"%scale,*(("%.8f"%x) if abs(x)>1.e-10 else "0.00000000" for x in vals))
    escape=orbit("000001",2,0.,True)
    assert abs(escape[0])<1e-8 and abs(escape[-1]-1.)<1e-8
    print("Extra exit: all 6 letters exact, next phase outside the room, tag return 0.")
    n=0
    for w in ("0","01","00000111","01010101","01011","012102","001203"):
        for r in (1,2,3):
            for scale in (0.,.003,.018,.1):
                for _ in range(4):
                    orbit(w,r,scale)
                    n+=1
    print(n,"perturbed and ideal cases passed")

if __name__=="__main__":examples()
