"""R576. Local rest channels on the parity lattice. No device data."""
import itertools as it
import numpy as np

I=np.eye(2,dtype=complex)
X=np.array([[0.,1.],[1.,0.]])
Y=np.array([[0.,-1j],[1j,0.]])
Z=np.diag([1.,-1.])
O=np.zeros_like(X)
rays=list(it.product([-1,1],repeat=3))

def diag(a,b):
    return np.block([[a,O],[O,b]])

def step(r):
    a,b,c=r
    T=(I+a*X)@(I+b*Y)@(I+c*Z)/8
    return np.block([[O,T],[T.conj().T,O]])

def mirrors(v):
    x,y,z=v
    assert x%2==y%2==z%2
    A=(-1)**((x+y)//2)*diag(Y,X)
    B=(-1)**((y+z)//2)*diag(Z,Y)
    D=(-1)**x*diag(I,-I)
    return A,B,D

def parity(L):
    return [v for v in it.product(range(L),repeat=3) if v[0]%2==v[1]%2==v[2]%2]

def move(v,r,L):
    return tuple((a+b)%L for a,b in zip(v,r))

def onsite(v,f,L):
    x,y,z=v
    top=sum(f[((x+a)%L,z)]*(I+a*X)/2 for a in (-1,1))
    bot=sum(f[(x,(z+c)%L)].conjugate()*(I+c*Z)/2 for c in (-1,1))
    return mirrors(v)[0]@diag(top,bot)

def near(a,b,eps=2e-12):
    assert np.max(np.abs(a-b))<eps

def readouts(U,W,a,b,T):
    # All site and internal basis launches, comparing W^2 with rest.
    beta=b*b
    d=U.shape[0];J=np.eye(d)
    p2=(1+np.trace(W@W).real/d)/2
    for i in range(0,d,4):
        sl=np.s_[i:i+4,i:i+4]
        near((U@U)[sl],0)
        near((W@W)[sl],-beta*(T@T)[sl])
        near(np.sum(abs((W@W)[sl])**2,axis=0),beta**2)
    H=(W+W.conj().T)/2;K=a*(U+U.conj().T)/2
    error=p2-(1-beta)/2
    miss=lambda A:np.linalg.norm(A,'fro')**2/d
    near(miss(H-K),error)
    near(beta*miss(T-T.conj().T)/4,error)
    old,new=J,K
    P=J
    for n in range(1,18):
        P=P@W
        delta=miss((P+P.conj().T)/2-new)
        assert delta<=min(n**2,2*n/b)**2*max(0,error)+1e-11
        old,new=new,2*K@new-old
    print('Ordinary two-step return %.6f. Two-path probability %.7f, excess %.7f.'%(beta**2,p2,error))

def laws(L):
    sites=parity(L)
    rng=np.random.default_rng(782)
    f={(x,z):np.exp(1j*rng.uniform(-3,3)) for x,z in it.product(range(L),repeat=2)
       if x%2!=z%2}
    m={v:onsite(v,f,L) for v in sites}
    g={}
    for v in sites:
        A,B,D=mirrors(v)
        for T in (A,B,D):
            near(T,T.conj().T)
            near(T@T,np.eye(4))
        near(A@B,-B@A)
        near(D@A,A@D);near(D@B,B@D)
        near(m[v].conj().T@m[v],np.eye(4))
        g[v]=sum((np.eye(4)+a*D)/2@(np.cos(t)*A+np.sin(t)*B)
                 for a,t in [(-1,.212),(1,1.93)])
        near(g[v],g[v].conj().T)
        near(g[v]@g[v],np.eye(4))
    assert max(np.linalg.norm(m[v]-m[v].conj().T) for v in sites)>1
    for v,r in it.product(sites,rays):
        w=move(v,r,L)
        U=step(r)
        V=step(tuple(-a for a in r)).conj().T
        near(m[w].conj().T@U,V@m[v])
        near(g[w]@U,V@g[v])
        for j in [0,1]:
            near(mirrors(w)[j]@U,V@mirrors(v)[j])
        near(mirrors(w)[2]@U,U@mirrors(v)[2])
    print("period",L,"sites",len(sites),"directed edges",len(sites)*8,"free phases",len(f))
    if L!=4:return
    U=np.zeros((4*len(sites),)*2,complex)
    V=U.copy();G=U.copy()
    for i,v in enumerate(sites):
        V[4*i:4*i+4,4*i:4*i+4]=m[v]
        G[4*i:4*i+4,4*i:4*i+4]=g[v]
        for r in rays:
            j=sites.index(move(v,r,L))
            U[4*j:4*j+4,4*i:4*i+4]+=step(r)
    one=np.eye(len(U)); near(U.conj().T@U,one)
    a,b=.8,.6
    for name,T in [('phases',V),('unbiased',G)]:
        W=a*U+1j*b*T
        near(W.conj().T@W,one);near(W@W.conj().T,one)
        readouts(U,W,a,b,T)
        diff=W+W.conj().T-a*(U+U.conj().T)
        print(name,'max cosine-law discrepancy %.6f'%np.max(abs(diff)))
        if name=='unbiased':
            near(diff,0)
            near(np.sort(np.real(np.linalg.eigvals(W))),np.sort(a*np.real(np.linalg.eigvals(U))),1e-7)
        else:assert np.linalg.norm(diff)>1
    bad=G.copy()
    bad[:4,:4]*=-1
    W=a*U+1j*b*bad
    assert np.linalg.norm(W.conj().T@W-one)>.1
    print("One independent sign reversal breaks unitarity.")
    # Verify the number of independent phase links without using the proposed solution.
    parent={(v,t,s):(v,t,s) for v in sites for t in [0,1] for s in [-1,1]}
    def root(x):
        while parent[x]!=x:x=parent[x]
        return x
    for v,r in it.product(sites,rays):
        w=move(v,r,L)
        parent[root((v,0,r[0]))]=root((w,1,-r[2]))
    assert len(set(map(root,parent)))==len(f)
    print("Connected components of edge phase constraints",len(f))

def symbol(k):
    return sum(step(r)*np.exp(1j*np.dot(r,k)) for r in rays)

def pair():
    T=diag(Y,X);Q=np.array([np.pi/2,np.pi/2,0])
    rng=np.random.default_rng(15)
    for k in rng.normal(size=(48,3)):
        H=symbol(k)
        near(T@symbol(k+Q)@T,H.conj().T)
        mu=.27
        c,s=np.cos(mu),np.sin(mu)
        W=np.block([[c*H,1j*s*np.eye(4)],[1j*s*np.eye(4),c*H.conj().T]])
        near(W.conj().T@W,np.eye(8))
        w=np.arccos(np.prod(np.cos(2*k)))/2
        predicted=np.repeat([-c*np.cos(w),c*np.cos(w)],4)
        near(np.linalg.eigvalsh((W+W.conj().T)/2),predicted)
    print("48 generic phase pairs satisfy the exact massive cosine law.")
    u=np.array([.2,-.3,.4]); m=.7
    q=u@u+m*m
    pairs=sum(u[i]**2*u[j]**2 for i in range(3) for j in range(i))
    expected=-4*pairs/3-m*m*(u@u)/3
    print("Fourth-order drift of squared phase, expected %.8f"%expected)
    for t in [.1,.05,.025,.0125]:
        # positive small branch, evaluated stably
        w=np.arccos(np.prod(np.cos(2*t*u)))/2
        wmass=np.arccos(np.cos(w)*np.cos(t*m))
        val=(wmass**2-q*t*t)/t**4
        print("scale %.4f  fourth coefficient %.8f"%(t,val))
        assert abs(val-expected)<.1*t*t

if __name__=='__main__':
    for size in [4,8,12]: laws(size)
    pair()
