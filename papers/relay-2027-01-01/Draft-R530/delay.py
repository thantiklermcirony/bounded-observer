"""Independent matrix, intervention and timing checks. Synthetic examples only."""
import numpy as np
from itertools import product
from math import sqrt
rng=np.random.default_rng(530)
def table(n):
    return np.array([[(-1)**((x&y).bit_count()) for y in range(n)] for x in range(n)],float)
def act(X,V,k):
    return np.moveaxis(np.tensordot(X,V,axes=(1,k)),0,k)
def conj(X):return X.conj().swapaxes(-2,-1)
def random(*shape):
    return rng.standard_normal(shape)+1j*rng.standard_normal(shape)
def sample(N,d):
    h=table(N)
    assert np.array_equal(h@h.T,N*np.eye(N))
    obs=[]
    for J in range(3):
        u,_=np.linalg.qr(random(N,d,d))
        obs.append((u*rng.uniform(-1,1,(N,1,d)))@conj(u))
    hats=[np.einsum('xs,sab->xab',h,q)/N for q in obs]
    fx=[q@q for q in hats]
    for e in fx:
        left=np.eye(d)-e.sum(0)
        assert np.linalg.eigvalsh(left).min()>-1.e-10
        e[0]+=left
    v=random(N,d,d,d,2)
    v=v/np.linalg.norm(v.reshape(N,-1),axis=1)[:,None,None,None,None]
    # Independent calculation directly from each possible triple of masks.
    corr=np.einsum('uijkz,sia,tjb,rkc,uabcz->ustr',v.conj(),*obs,v,optimize=True).real
    score=np.einsum('ustr,us,ut,ur->',corr,h,h,h)/N**4
    p=np.zeros(3);g=0.;bias=0.
    for x in range(N):
        w=t=v[x]
        for i in range(3):
            p[i]+=np.vdot(v[x],act(fx[i][x],v[x],i)).real/N
            w=act(hats[i][x],w,i)
            t=act(fx[i][x],t,i)
        bias+=np.vdot(v[x],w).real/N
        g+=np.vdot(v[x],t).real/N
    assert abs(score-bias)<1.e-10
    assert g+1.e-10>=bias*bias and g<=p.min()+1.e-10
    assert p.max()<=d/N+1.e-10
    assert min(p[i]*p[i-1] for i in range(3))+1.e-10>=bias*bias
    assert g*p.prod()+1.e-10>=bias**4
    # Dual channel at an earlier stage, implemented as forgetting a local spectator.
    E=fx[0];V=random(2*d,2*d)
    V=V/np.linalg.norm(V)
    rho=V@conj(V)
    reduced=np.einsum('aibi->ab',rho.reshape(d,2,d,2))
    for e in E:
        assert abs(np.trace(rho@np.kron(e,np.eye(2)))-np.trace(reduced@e))<1.e-10

def cases():
    z=np.diag([1,-1]);x=np.array([[0,1],[1,0]])
    bell=np.array([1,0,0,1])/sqrt(2)
    for u,s in product(range(2),repeat=2):
        actA=[z,x][s];actB=(z+(-1)**u*x)/sqrt(2)
        assert abs(bell@np.kron(actA,actB)@bell-(-1)**(u*s)/sqrt(2))<1.e-12
    # The blind reader's even mask list factors into disjoint pairs.
    for n in range(1,17):
        k=n//2; m=1<<k
        h=table(m)
        coeff=h@h@h/m**2
        assert np.max(abs(coeff-h/m))<1.e-12
        assert abs(np.min(coeff*h)/(sqrt(2) if n%2 else 1)-2**(-n/2))<1.e-12
    print('One blind reader. Sharp constructions through 16 bits. Win ceiling at 16:',(1+1/256)/2)
    n=8;h=table(n)
    for d in range(1,n+1):
        s=np.arange(n)%d
        signals=h[s]
        assert abs(np.mean(np.mean(signals*h,axis=1)**3)-d/n)<1.e-12
    for u in range(n):
        entries=set()
        for v,s,t in product(range(n),repeat=3):
            r=s^t^v
            entries.add((s,t,r))
            assert h[u,s]*h[u,t]*h[u,r]==h[u,v]
        assert len(entries)==n**3
    print('All eight common capacities and 4096 private question and word choices passed.')
    for w in (-1,1):
        rows=[p for p in product((-1,1),repeat=3) if np.prod(p)==w]
        for j in range(3):
            assert len({(p[j],p[j-1]) for p in rows})==4
    print('Both abstract product tables have uniform pair marginals.')

if __name__=='__main__':
    if not __debug__:raise RuntimeError('Enable assertions')
    for n,d in product((2,4,8),(1,2,3)):
        for _ in range(20):sample(n,d)
    print('180 mixed states with unsharp measurements. Word, pair, joint and channel checks passed.')
    cases()
