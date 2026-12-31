"""Finite return reconstruction and transfer. Synthetic data only."""
import numpy as np

rng=np.random.default_rng(2026489)
norm=lambda a:np.linalg.norm(a,2)
def frame(n,k):
    return np.linalg.qr(rng.normal(size=(n,k))+1j*rng.normal(size=(n,k)))[0]
def adj(x):
    return x.conj().T
def effect(n):
    U=frame(n,n)
    return (U*rng.uniform(-.5,.5,n))@adj(U)
def observe(H,u,v,r):
    a=np.column_stack([np.linalg.matrix_power(H,i)@u for i in range(2*r+1)])
    b=np.column_stack([np.linalg.matrix_power(H,i)@v for i in range(2*r+1)])
    z=adj(u)@b[:,:r]
    return (adj(u)@a).real,(adj(v)@b).real,np.outer(z,z.conj())
def decode(p,q,C):
    # Look for the first singular matrix, then interpolate.
    for r in range(1,len(p)//2+1):
        ix=np.add.outer(np.arange(r+1),np.arange(r+1))
        M=(p+q)[ix]
        if np.linalg.eigvalsh(M)[0]<1e-10:
            break
    else:
        raise ValueError("need more moments")
    coef=np.linalg.solve(M[:-1,:-1],-M[:-1,-1])
    lam=np.sort(np.polynomial.polynomial.polyroots(np.r_[coef,1]))
    assert max(abs(lam.imag))<1e-8
    L=np.linalg.inv(np.vander(lam.real,r,increasing=True)).T
    a,b=L@p[:r],L@q[:r]
    c=L@C[:r,:r]@L.T
    j=np.argmax(c.diagonal().real)
    z=c[:,j]/np.sqrt(c[j,j].real) if c[j,j].real>1e-14 else np.zeros(r)
    assert norm(c-np.outer(z,z.conj()))<1e-7
    return lam.real,a,b,z

for r in range(2,6):
    for _ in range(10):
        n=2*r+3
        U=frame(n,n)
        lam=np.linspace(-1,1,r)
        H=(U@np.diag(np.r_[np.repeat(lam,2),-3,2,4]))@adj(U)
        tags=U[:,:2*r]@frame(2*r,2)
        u,v=tags.T
        # Evaluate in the occupied subspace to avoid cancellation by spectators.
        T=U[:,:2*r]
        x=adj(T)@tags
        ret=observe(adj(T)@H@T,*x.T,r)
        l,a,b,z=decode(*ret)
        assert norm(l-lam)<1e-8
        p,q,t=[],[],[]
        free=0.
        for i in range(r):
            w=x[2*i:2*i+2]
            G=adj(w)@w
            p.append(G[0,0]);q.append(G[1,1]);t.append(G[0,1])
            free+=np.linalg.eigvalsh(w@np.diag([-1,1])@adj(w)).clip(0).sum()
        assert norm(np.r_[a-p,b-q])<1e-8
        assert norm(np.outer(z,z.conj())-np.outer(t,np.conj(t)))<1e-8
        assert abs(free-.5*np.sqrt((a+b)**2-4*abs(z)**2).sum())<1e-8
        G=effect(n)
        assert norm(np.diag(adj(tags)@G@tags)-np.diag(adj(x)@adj(T)@G@T@x))<1e-9

H=np.diag([1,1,-1,-1])
u,v,w=np.array([[1,0,1,0],[1,0,-1,0],[0,1,0,1]])/np.sqrt(2)
p,q,c=observe(H,u,v,2)
pp,qq,cc=observe(H,u,w,2)
assert np.allclose([p,q],[pp,qq]) and np.allclose([c[1,1],cc[1,1]],[1,0])
print("40 tagged systems with degeneracies and spectators passed reconstruction.")
print("Same two separate returns. Mixed second-order products:",1,0)

for _ in range(100):
    n,k=11,5
    V=frame(n,k)
    H=effect(n)*8
    A=adj(V)@H@V
    eps=norm(H@V-V@A)
    assert abs(eps**2-norm(adj(V)@(H@H)@V-A@A))<1e-10
    G,F=effect(k),effect(n)
    lo,hi=V@G@adj(V),adj(V)@F@V
    price=lambda a,b:norm(a@b-b@a)
    assert price(H,lo)<=price(A,G)+eps+1e-10
    assert price(A,hi)<=price(H,F)+eps+1e-10
    U=price(A,G)
    assert price(H,lo)<=(U+np.hypot(U,eps))/2+1e-10
    # Keep the first two columns fixed while perturbing the rest.
    X=V.copy()
    X[:,2:]+=.02*frame(n,k-2)
    M=adj(X)@X
    g=norm(M-np.eye(k))
    B=M[:2,2:]
    s,W=np.linalg.eigh(M[2:,2:]-adj(B)@B)
    S=(W*s**(-.5))@adj(W)
    R=np.eye(k,dtype=complex)
    R[:2,2:]=-B@S
    R[2:,2:]=S
    Y=X@R
    assert norm(adj(Y)@Y-np.eye(k))<1e-10 and norm(Y[:,:2]-V[:,:2])<1e-10
    kg=np.hypot(g/np.sqrt(1-g),1/np.sqrt(1-g)-1)
    assert norm(R-np.eye(k))<=kg+1e-10
    assert norm(H@Y-Y@A)<=norm(H@X-X@A)/np.sqrt(1-g)+2*np.sqrt(1+g)*kg*norm(A)+1e-10

A=np.eye(4,k=1)+np.eye(4,k=-1)
H=np.zeros((8,8),complex)
H[:4,:4]=A
H[4:,4:]=1000*effect(4)
H[4:,1:3]=frame(4,2)*.001
H[1:3,4:]=adj(H[4:,1:3])
u,v=np.eye(8)[[0,3]]
X=np.column_stack([u,H@u,H@v,v])
assert norm(adj(X)@X-np.eye(4))==0
assert abs(norm(H@X-X@A)-.001)<1e-12
print("100 two-way transfers, sharper lifts and anchored basis corrections passed.")
print("Four-site example. Leakage 0.001 even with high-energy spectators.")
for d,price in [(.96,.96/np.sqrt(5)),(1,.5)]:
    print("contrast %.2f guaranteed interval [%.9f, %.9f]"%(d,np.floor(1e9*(price-.001))/1e9,np.ceil(1e9*(price+.001))/1e9))
