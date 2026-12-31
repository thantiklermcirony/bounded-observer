"""Noisy three-site bounds on synthetic finite matrices."""
import numpy as np
from math import sqrt
from offset import chi
rng=np.random.default_rng(52937)
K=3*sqrt(3)
gamma=6+K-6*sqrt(2)
eps=2e-9
def dagger(a):return a.conj().swapaxes(-2,-1)
def unit(d):
    q,_=np.linalg.qr(rng.normal(size=(d,d))+1j*rng.normal(size=(d,d)))
    return q
def ref(d):
    q=unit(d)
    return (q*rng.choice([-1,1],d))@dagger(q)
def randcase(N,d):
    vec=rng.normal(size=(d,d,d,2))+1j*rng.normal(size=(d,d,d,2))
    mask=[np.array([ref(d) for i in range(N)]) for j in range(3)]
    active=[np.array([[ref(d) for i in range(3)] for j in range(N)]) for k in range(2)]
    return vec/np.linalg.norm(vec),mask,active
def exact(N,theta):
    from scipy.linalg import block_diag
    w=chi(N)
    d=2*N-1
    vec=np.zeros((N,d,d,1),complex)
    vec[0,0,0,0]=1/sqrt(N)
    for x in range(1,N):
        for k in (2*x-1,2*x):
            vec[x,k,k,0]=1/sqrt(2*N)
    A=np.array([np.diag(z) for z in w])
    B=np.array([np.diag(z[[0]+[x for x in range(1,N) for _ in range(2)]]) for z in w])
    T=np.array([[[np.cos(t),np.sin(t)],[np.sin(t),-np.cos(t)]] for t in (0,2*np.pi/3,4*np.pi/3)])
    masks=[A,B,B]
    active=[]
    for op in ((T-np.roll(T,-1,axis=0))/sqrt(3),T):
        active.append(np.array([[block_diag([[1]],*[np.eye(2) if z[x]>0 else a for x in range(1,N)]) for a in op] for z in w]))
    def twist(op):
        q=unit(len(op))
        v=(q*np.exp(1j*theta*rng.normal(size=len(op))))@dagger(q)
        return v@op@dagger(v)
    return vec,[np.stack([twist(t) for t in ops]) for ops in masks],active
def bounds(N,s,Q,b,delta):
    eta=max(0,1-s**4)
    rho=sqrt(max(0,N*Q-2*s+1))
    V=(eta+1-s+rho)/2
    z=sqrt(2*b*delta/sqrt(3))
    r=sqrt(delta/gamma)
    return (2*N-1-N*(9*eta+1-s+rho+sqrt(eta)+4*z),
            N*(1+b-2*(eta+r+z)-2*(V+r)))
def check(vec,mask,active):
    A=mask[0]
    N=len(A)
    w=chi(N)
    a,g,h=[np.einsum('xs,sij->xij',w,t)/N for t in mask]
    E,G=a@a,g@g
    def ev(v):return np.vdot(v,v).real
    def apply(A,v,k):
        return np.moveaxis(np.tensordot(A,v,axes=(1,k)),0,k)
    p=np.array([ev(apply(o,vec,0)) for o in a])
    hx=np.array([np.vdot(apply(a[x],vec,0),apply(g[x],apply(h[x],vec,2),1)).real for x in range(N)])
    Q=hx@hx
    S=np.sum(abs(hx))
    eta=max(0.,1-S**4)
    V=(eta+1-S+sqrt(max(0,N*Q-2*S+1)))/2
    assert abs(p-1/N).sum()/2<=V+eps
    orig=np.array([[ev(apply(b,apply(c,vec,0),1)) for b in g] for c in a])
    assert np.trace(orig)>=1-eta-eps
    pp=np.zeros((N,2,N))
    cc=np.zeros_like(pp)
    dd=np.zeros_like(pp)
    for u in range(N):
        for j,sign in enumerate((1,-1)):
            projected=(vec+sign*apply(A[u],vec,0))/2
            l,r=active[0][u],active[1][u]
            op=r+sign*np.roll(r,-1,axis=0)
            for x in range(N):
                v=apply(a[x],projected,0)
                mass=ev(v)
                pp[u,j,x]=mass
                cc[u,j,x]=ev(apply(g[x],v,1))
                gap=(6 if j==0 else K)*mass-sum(np.vdot(apply(o,v,1),apply(b,v,2)).real for o,b in zip(l,op))
                assert gap>=-eps
                dd[u,j,x]=max(0.,gap)
                if j and mass>1.e-12:
                    for ix in (1,2):
                        mat=np.moveaxis(v,ix,0).reshape(v.shape[ix],-1)
                        top=np.linalg.eigvalsh(mat@dagger(mat))[-1]
                        assert max(0,2*top-mass)**2<=8*gap*mass/sqrt(3)+eps
    m=pp.mean(axis=0)
    c=cc.mean(axis=0).sum(axis=0)
    sign=m[0]-m[1]
    anti=np.array([np.vdot(vec,apply(e@a[0],vec,0)).real for e in E])
    assert np.max(abs(sign-anti))<eps and abs(sign[1:]).sum()<=sqrt(eta)+eps
    assert c.sum()>=1-1.5*eta-eps and abs(m.sum(axis=0)-p).sum()/2<=eta+eps
    for u in range(-1,N):
        def mix(v):return v[u] if u>=0 else v.mean(axis=0)
        b=mix(pp)[1].sum()
        delta=mix(dd).sum()
        both,one=bounds(N,S,Q,b,delta)
        assert one<=min(vec.shape[1:3])+eps
        if u==-1:assert both<=min(vec.shape[1:3])+eps
        assert mix(cc).sum()>=1-eta-sqrt(delta/gamma)-eps
        pred=mix(pp)
        price=np.minimum(2,np.trace(G,axis1=1,axis2=2).real)
        rhs=pred[0] * np.minimum(1,price)+pred[1]*price/2
        assert np.maximum(0,mix(cc).sum(axis=0)-rhs).sum()<=sqrt(2*b*delta/sqrt(3))+eps
    return bounds(N,S,Q,m[1].sum(),dd.sum()/N)[0]
if __name__=='__main__':
    for N in (2,4,8):
        for d in (2,3):
            for k in range(20):check(*randcase(N,d))
        value=check(*exact(N,0))
        assert abs(value-2*N+1)<1.e-4
        for theta in (1e-5,1e-4,1e-3,1e-2,0.2):
            value=check(*exact(N,theta))
            if theta<=1e-4:assert value>2*N-2
    print('120 mixed-state checks and 18 coherent word constructions, 15 with perturbed reflections.')
    print('Both eigenvalue bounds, signed identity, sequential success, trace cost and dimension checked.')
    for s in (1.,.9999,.999,.995):
        x,y=bounds(8,s,s*s/8,.5,1-s)
        print(f's={s:.4f}   per reader, uniform masks {x:.6f}, one fair mask {y:.6f}')
    x,y=bounds(8,.9999,.9999**2/8,.5,.0001)
    assert x>14 and y>11
