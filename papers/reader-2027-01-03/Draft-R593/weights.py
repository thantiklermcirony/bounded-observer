"""Independent seven-branch pressure, readout and count tests. Local NumPy only."""
from itertools import combinations
from math import comb,log
import numpy as np

P=np.array([[3,-2,0,-2],[2,-1,-1,-1],[2,-1,-1,1],[2,-1,1,-1],
            [2,-1,1,1],[3,0,-2,2],[1,0,0,0],[2,1,-1,1],
            [2,1,1,-1],[2,1,1,1],[3,2,2,0]],dtype=int)
B=np.array([b for b in combinations(range(11),4)
            if np.array_equal(P[list(b)].sum(axis=0),[8,0,0,0])])
occ=np.eye(11,dtype=int)[B].sum(axis=1)
assert occ.shape==(7,11)
p=P[:,1:]
C=(p[:,:,None]*p[:,None,:])*(6//P[:,0])[:,None,None]
S=occ@C[:,[0,1,2,0,0,1],[0,1,2,1,2,2]]/6
D=S[1:]-S[0]
I=np.linalg.inv(D)
K=np.column_stack([-I.sum(axis=1),I])
assert np.allclose(K@S,np.eye(6)) and np.allclose(K.sum(axis=1),0)

def close(a,b,tol=1.e-9):
    assert np.allclose(a,b,rtol=tol,atol=tol)
def covariance(V,w):
    A=V-w@V
    return (A.T*w)@A

def readout(rng):
    # Exhaust the local controlled permutations without constructing their dense unitaries.
    paths=((2,3,0),(2,1),(2,),(2,3),(2,4),(2,5),(2,5,6))
    mask=occ@(2**np.arange(11))
    lut=np.zeros((7,2048),dtype=int)
    x=np.arange(2048)
    bits=(x[:,None]>>np.arange(11))&1
    for j,path in enumerate(paths):
        y=x.copy()
        for a,b in zip(path,path[1:]):
            v=mask[a]&~mask[b]
            u=mask[b]&~mask[a]
            sel=((y&(u|v))==v)|((y&(u|v))==u)
            y[sel]^=u|v
        lut[j]=y
        assert np.array_equal(np.sort(y),x)
        assert np.array_equal(bits[y]@P,bits@P)
        assert y[mask[2]]==mask[j]
    label=bits[:,[1,2,8]]@np.array([4,2,1])
    assert len(set(label[mask]))==7
    assert all(len({tuple(row[list(ix)]) for row in occ})<=4
               for ix in combinations(range(11),2))
    print('Occupancy probes (1,2,8), record codes',label[mask].tolist())
    for j in range(12):
        w=np.ones(7)/7 if not j else rng.dirichlet(np.ones(7))
        amp=np.sqrt(w)*np.exp(1j*rng.uniform(0,6,size=7))
        state=np.zeros((7,2048,8),complex)
        state[np.arange(7),mask,0]=amp
        # Reversible XOR with the three observed binary lanes.
        ix=np.arange(8)[None,:]^label[:,None]
        recorded=state[:,x[:,None],ix]
        close((abs(recorded)**2).sum(axis=(0,1))[label[mask]],w)
        close(recorded[:,x[:,None],ix],state)
        returned=recorded[np.arange(7)[:,None],lut,:]
        R=returned[:,mask[2],:]
        close(np.vdot(R,R),1)
        rho=R@R.conj().T
        close(rho,np.diag(w))
        close(np.vdot(amp,rho@amp),w@w)
        erased=recorded[:,x[:,None],ix]
        close(erased[np.arange(7)[:,None],lut,:][:,mask[2],0],amp)
    print('12 coherent runs, exact inverse without a record, retained-record overlap verified')

def single(rng):
    for j in range(64):
        w=np.ones(7)/7 if not j else rng.dirichlet(np.full(7,3))
        mu=w@S
        close(np.r_[1,np.zeros(6)]+(mu-S[0])@K,w)
        V=covariance(S,w)
        close(np.linalg.det(V),np.linalg.det(D)**2*np.prod(w),1.e-12)
        fisher=(K/w)@K.T
        close(fisher@V,np.eye(6))
        grad=K/(2*np.sqrt(w))
        close(grad@np.sqrt(w),0)
        close(4*grad@grad.T,fisher)
        eps=1.e-7
        num=(np.sqrt(w+eps*K)-np.sqrt(w-eps*K))/(2*eps)
        close(num,grad,1.e-7)
        if j==0:
            close(V[:3,:3].sum(),4/147)
            print('Uniform mean times 21',np.rint(21*mu).astype(int).tolist())
            print('Uniform pressure trace variance 4/147, retained-record overlap 1/7')
    print('64 affine inverses, covariance determinants, quantum gradients and Fisher identities')

def balanced(a,den,N):
    # N times rational weights a/den, systematic shift integrated exactly.
    order=np.array([0,1,6,2,3,4,5])
    edge=np.r_[0,np.cumsum(a[order])]*N
    pts=np.unique(np.r_[0,(-edge)%den,den])
    A=np.diff((edge[None,:]+pts[:-1,None])//den,axis=1)
    return A[:,np.argsort(order)],np.diff(pts)

def quantization(rng):
    cases=0
    for i in range(32):
        a=rng.integers(1,100,size=7) if i else np.ones(7,dtype=int)
        den=a.sum()
        for N in [1,2,5,7,13,27,42,97,101]:
            A,w=balanced(a,den,N)
            assert len(w)<=7 and (w>0).all() and w.sum()==den
            assert np.array_equal(w@A,N*a)
            assert np.all(A>=0) and np.all(A.sum(axis=1)==N)
            r=N*a%den
            assert np.array_equal(w@((den*A-N*a)**2),den*r*(den-r))
            assert 7*(r@(den-r))<=12*den**2
            b=a[[0,1,6]].sum()
            z=A[:,[0,1,6]].sum(axis=1)
            r=N*b%den
            assert w@((den*z-N*b)**2)==den*r*(den-r)
            tr=A@S[:,:3].sum(axis=1)/N
            close((w/den)@(tr-w@tr/den)**2,r*(den-r)/(9*den*den*N*N))
            if not i and N in (1,7,13,42,101):
                print('Uniform N',N,'histograms',len(w),'independent and balanced trace variances',
                      f'{4/(147*N):.9f}',f'{r*(den-r)/(9*den*den*N*N):.9f}')
            cases+=1
    print(cases,'integer shift distributions, seven exact variance floors and trace floor')

def compositions(N,k):
    if k==1:
        yield (N,)
        return
    for j in range(N+1):
        for tail in compositions(N-j,k-1):yield (j,)+tail

def gibbs(V,w,N,a):
    X=V-N*w
    R=X[:,:6]
    loss=(X*X).sum(axis=1)
    base=-a*loss
    def state(t):
        l=base+R@t
        p=np.exp(l-max(l));p/=sum(p)
        return p,p@R
    t=np.zeros(6)
    for _ in range(100):
        p,d=state(t)
        if np.linalg.norm(d)<1.e-11:break
        step=np.linalg.solve(covariance(R,p),d)
        for j in range(40):
            trial=t-2.**(-j)*step
            if np.linalg.norm(state(trial)[1])<np.linalg.norm(d):
                t=trial
                break
        else:raise RuntimeError('dual solve did not progress')
    p,d=state(t)
    assert np.linalg.norm(d)<1.e-10
    close(p@V,N*w)
    r=(N*w)%1
    floor=r@(1-r)
    assert floor-1.e-9<=p@loss<=floor+log(len(V))/a+1.e-9
    return p
def smooth():
    total=0
    for N in [1,4,7]:
        V=np.array(list(compositions(N,7)))
        assert len(V)==comb(N+6,6)
        for w in [np.ones(7)/7,np.arange(1.,8)/28]:
            for a in [.5,1.,2.]:
                p=gibbs(V,w,N,a)
                T=V@S/N
                close(p@T,w@S)
                C=covariance(T,p)
                assert np.linalg.eigvalsh(C).min()>0
                # Along a smooth perturbation of the mean pressure.
                dx=np.array([1.,-1,1,0,1,-1])
                dw=dx@K
                eps=1.e-6
                p1=gibbs(V,w+eps*dw,N,a)
                p0=gibbs(V,w-eps*dw,N,a)
                grad=(np.sqrt(p1)-np.sqrt(p0))/(2*eps)
                close(4*grad@grad,dx@np.linalg.solve(C,dx),2.e-6)
                total+=1
        print('N',N,'reachable count records',len(V),'binary memory bits',(len(V)-1).bit_length())
    print(total,'smooth count programmes, means, entropy bounds and directional information')
def rank_meter():
    e=np.eye(11,dtype=complex)
    v=np.vstack((e[1:],1j*e[1:]))
    h=v[:,:,None]*e[0][None,None,:]+e[0][None,:,None]*v[:,None,:].conj()
    first=e[None,:,:]/21+h/500
    all_effects=np.concatenate((first,(e-first.sum(axis=0))[None,:,:]),axis=0)
    assert np.linalg.eigvalsh(all_effects).min()>0
    close(all_effects.sum(axis=0),e)
    J=2*(v.conj()@first[:,:,0].T).real
    close(J,np.eye(20)/250)
    assert np.linalg.matrix_rank(J)==20
    C=covariance(np.vstack((np.eye(20),np.zeros(20))),all_effects[:,0,0].real)
    assert np.linalg.eigvalsh(C-J@J.T/4).min()>0
    print('Pure meter dimension 11, 21 joint labels, Jacobian and covariance ranks 20')

if __name__=='__main__':
    rng=np.random.default_rng(593)
    readout(rng)
    single(rng)
    quantization(rng)
    smooth()
    rank_meter()
