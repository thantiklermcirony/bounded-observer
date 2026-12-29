"""R369. Recover a drift from forward parity records with a precessing memory."""
import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'Draft-R368'))
from axis import sample,half_generator,unfold,I,X,Z,expm,signs,np,random_words
from readback import Y
from functools import lru_cache

# Chronological tuples. 1,2 are waits and 3,4 are local X and Z.
def inv(w):return tuple(-i for i in reversed(w))
def conj(g,w):return inv(g)+w+g

def apparatus(h,r,omega):
    Q=np.kron(Z,I)
    parity=np.kron(Q,Z)
    if omega is not None:
        gates=[np.kron(expm(-1j*t*h),expm(-.5j*t*omega*X)) for t in [1,r]]
    else:
        gates=[np.kron(expm(-1j*t*h),expm(-.5j*angle*axis))
               for t,axis,angle in [(1,X,.8),(r,Y,1.7)]]
    gates+=[np.kron(np.kron(s,I),I) for s in [X,Z]]
    outcomes=[(np.eye(8)+s*parity)/2 for s in [1,-1]]
    calls=[0,0]
    def data(prefix,suffix):
        # Joint sign probabilities at tracial input. Only forward gates.
        def forward(w):
            u=np.eye(8)
            for k in w:
                assert 1<=k<=4
                u=gates[k-1]@u
            return u
        A=np.array([forward(w) for w in prefix])
        B=np.array([forward(w) for w in suffix])
        p=np.empty((2,2,len(suffix),len(prefix)))
        for j,v in enumerate(outcomes):
            for k,u in enumerate(outcomes):
                y=(v@B)[:,None]@(A@u)[None,:]
                p[j,k]=np.sum(abs(y)**2,axis=(-2,-1))/8
        assert np.max(abs(p.sum(axis=(0,1))-1))<1e-10
        calls[0]+=len(prefix)*len(suffix)
        calls[1]=max(calls[1],max(map(len,prefix))+max(map(len,suffix)))
        return p[0,0]-p[0,1]-p[1,0]+p[1,1]
    return data,calls

def extension(data):
    rng=np.random.default_rng(369)
    def draw():
        return [()]+[tuple(x+1 for x in w) for w in random_words(rng,68)]
    p,s=draw(),draw()
    H=data(p,s)
    left,val,right=np.linalg.svd(H,full_matrices=False)
    k=sum(val>1e-8)
    assert val[k-1]>1e-4 and val[k]<1e-9
    L=left[:,:k]*np.sqrt(val[:k])
    R=right[:k,:].T*np.sqrt(val[:k])
    l,r=np.linalg.pinv(L),np.linalg.pinv(R).T
    actions={}
    for j in range(1,5):
        actions[j]=l@data([w+(j,) for w in p],s)@r
        actions[-j]=np.linalg.inv(actions[j])
    @lru_cache(maxsize=512)
    def matrix(w):
        y=np.eye(k)
        for i in w:y=actions[i]@y
        return y
    check=draw()
    samples=data(check,[()])[0]
    assert max(abs(L[0]@matrix(w)@R[0]-v) for w,v in zip(check,samples))<1e-8
    return k,matrix,L[0],R[0]

def reconstruct(data):
    rank,mat,row,col=extension(data)
    generators=[conj(t,(s,)) for t in [(),(1,),(2,),(1,2)] for s in [3,4]]
    rng=np.random.default_rng(937)
    W=[()]
    for _ in range(46):
        w=()
        for j in rng.integers(0,len(generators),size=8):w+=generators[j]
        W.append(w)
    def balanced(w):
        stack=[]
        for j in w:
            if abs(j)>2:continue
            if stack and stack[-1]==-j:stack.pop()
            else:stack.append(j)
        return not stack
    assert all(map(balanced,W))
    L=np.array([row@mat(inv(w)) for w in W])
    R=np.array([mat(w)@col for w in W]).T
    gram=L@R/(row@col)
    assert np.linalg.norm(gram-gram.T)<1e-7
    val,u=np.linalg.eigh((gram+gram.T)/2)
    keep=val>1e-7
    n=int(sum(keep))
    assert n==15 and val.min()>-1e-7
    coords=np.sqrt(val[keep])[:,None]*u[:,keep].T
    pinv=np.linalg.pinv(coords)
    def action(w):
        assert balanced(w)
        block=L@mat(w)@R/(row@col)
        M=pinv.T@block@pinv
        assert np.linalg.norm(coords.T@M@coords-block)<1e-7
        assert np.linalg.norm(M.T@M-np.eye(n))<1e-7
        return M
    # Conjugating a balanced word by a single wait leaves it balanced.
    def restore(j):
        rows=[np.kron(np.eye(n),action(g).T)-np.kron(action(conj((j,),g)),np.eye(n))
              for g in generators]
        _,s,V=np.linalg.svd(np.vstack(rows),full_matrices=False)
        assert s[-2]>1e-5 and s[-1]<1e-7
        t=V[-1].reshape(n,n)*np.sqrt(n)
        if np.linalg.det(t)<0:t=-t
        assert np.linalg.norm(t.T@t-np.eye(n))<1e-7
        return t
    A,ratio=half_generator(restore(1),restore(2))
    choices=unfold([action((3,)),action((4,))],A,coords[:,0],[])
    assert choices
    return rank,n,ratio,choices

def test():
    rng=np.random.default_rng(169)
    for r,omega in [(np.sqrt(2),np.pi/2),(np.sqrt(7),1.1),(np.sqrt(3),np.pi),(np.sqrt(5),None)]:
        h,f,bond=sample(2,[(0,1)],rng)
        data,calls=apparatus(h,r,omega)
        a=data([(1,)],[()])[0,0]
        clean=apparatus(h,r,0)[0]([(1,)],[()])[0,0]
        assert abs(a-clean*np.cos(.8 if omega is None else omega))<1e-12 and abs(a-clean)>.001
        k,n,rate,choices=reconstruct(data)
        assert abs(rate-r)<1e-6
        for u,v,J,unused in choices:
            best=np.inf
            for signed in signs():
                S=np.diag(signed)
                e=np.prod(signed)
                T=np.linalg.solve(bond[0,1],e*S@J)
                best=min(best,sum(np.linalg.norm(x) for x in [
                    T.T@T-np.eye(3),np.linalg.det(T)-e,u-e*S@f[0],v-e*f[1]@T]))
            assert best<3e-5
        print("First-wait clean %.6f observed %.6f"%(clean,0. if abs(a)<1e-10 else a),
              "rank %d to %d, ratio %.7f, %d frames"%(k,n,rate,len(choices)))
        assert calls==[5*69**2+70,75]
    print("Both fields and full bond recovered in all returned frames.")
    print("Last case forward pair evaluations %d, longest query %d letters"%tuple(calls))

if __name__=='__main__':test()
