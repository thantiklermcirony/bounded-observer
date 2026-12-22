"""Stationary input comparisons, local swaps, invisible writers and cut weights."""
import numpy as np
from itertools import product
from math import pi,log,sin,cos,sqrt,tanh
from trial import I,X,Y,Z,kron,step,same
if not __debug__: raise RuntimeError('Enable assertions.')
rng=np.random.default_rng(5893)
def adj(x):return x.conj().T
def mat(n):return rng.normal(size=(n,n))+1j*rng.normal(size=(n,n))
def herm(n):
    x=mat(n)
    return (x+adj(x))/2
def gibbs(H):
    e,V=np.linalg.eigh(H)
    p=np.exp(-e);p/=p.sum()
    return (V*p)@adj(V),e,p,V
def test_mode(H,M):
    rho,e,p,V=gibbs(H)
    z=e[:,None]-e[None,:]; A=adj(V)@M@V
    P=abs(A)**2*p[None,:]; R=abs(A)**2*p[:,None]
    a,b=P.sum(),R.sum();P/=a;R/=b
    v=log(a/b)
    f=np.sum(P*z);r=-np.sum(R*z)
    same(P*np.exp(v-z),R)
    same(f+r,np.sum((P-R)*z))
    assert min(f-v,r+v)>-1e-10
    h=pi/(4*np.ptp(e))
    def C(X,t):
        U=step(H,t)
        return np.trace(rho@adj(X)@adj(U)@X@U)
    D=(C(M,h)*C(adj(M),h)).imag/(a*b)
    assert 2/pi*h*(f+r)-1e-11<=D<=h*(f+r)+1e-11
    for t in (.05,.5,2,12):
        ph=np.exp(1j*v*t)
        O=np.diag(p)
        U=step(H,t)
        L=adj(U)@M@U-ph*M
        same(np.trace(O@adj(adj(V)@L@V)@(adj(V)@L@V))/a,np.sum(P*abs(np.exp(1j*z*t)-ph)**2))
        err=np.trace(rho@adj(L)@L).real/a+np.trace(rho@L@adj(L)).real/b
        assert err<=2*(t*t+t)*(pi*D/(2*h))+1e-8
    return D
def swap(d,b):
    n=d*b
    return np.eye(n*n).reshape(d,b,d,b,n*n).transpose(2,1,0,3,4).reshape(n*n,n*n)
def local(rho,V,d,b):
    E=np.eye(d)
    parts={(i,j):kron(np.outer(E[i],E[j]),np.eye(b)) for i,j in product(range(d),repeat=2)}
    def read(i,j,k,l):
        return np.trace(rho@parts[i,j]@adj(V)@parts[k,l]@V)
    return sum(read(i,j,k,l)*read(j,i,l,k) for i,j,k,l in product(range(d),repeat=4))
def cut(H,d,b):
    n=d*b
    rho,e,p,V=gibbs(H)
    S=swap(d,b)
    O=kron(rho,rho)
    K=kron(H,np.eye(n))+kron(np.eye(n),H)
    gap=np.trace(O@(S@K@S-K)).real
    a=rho.reshape(d,b,d,b)
    prod=kron(np.trace(a,axis1=1,axis2=3),np.trace(a,axis1=0,axis2=2))
    same(gap,2*np.trace((prod-rho)@H))
    def lg(a):
        u,Q=np.linalg.eigh(a)
        return (Q*np.log(u))@adj(Q)
    same(gap,2*np.trace((rho-prod)@(lg(rho)-lg(prod))))
    t=.37
    U=step(H,t);T=kron(U,U)
    F=np.trace(O@S@adj(T)@S@T)
    same(F,local(rho,U,d,b))
    L=S@T-T@S
    same(np.trace(O@adj(L)@L),2*(1-F.real))
    assert 2*(1-F.real)<=(2*t*t+2*t)*gap+1e-10
    # Analytic uniform-time average via independent quadrature, and no Gibbs bound.
    e2=np.add.outer(e,e).ravel()
    W=kron(V,V)
    weights=abs(adj(W)@S@W)**2*kron(p,p)[None,:]
    freq=e2[:,None]-e2[None,:]
    mean=np.sum(weights*(1-np.sinc(freq*t/pi)))/2
    nodes,w=np.polynomial.legendre.leggauss(36)
    integral=sum(c*np.sum(weights*np.sin(freq*(x+1)*t/4)**2) for c,x in zip(w,nodes))/2
    same(mean,integral)
    for factor in (1,1.1,2,10):
        q=np.sum(weights*np.sin(factor*t*freq/2)**2)
        assert q<=3*factor**2*mean+1e-11
def hidden():
    g=.4;t=pi/(4*g)
    charges=np.array([1,-1])
    # A=three-bit reader, outside = sign b and a hidden two-level sector.
    Zs=kron(Z,I,I)+kron(I,Z,I)+kron(I,I,Z)
    M=[np.full((2,2),.5),np.array([[.5,.5],[.25,.75]])]
    H=[g*kron(Zs,Z,I)-kron(np.eye(8),np.diag(np.log(m.ravel()))) for m in M]
    states=[gibbs(h)[0] for h in H]
    def reduce(r):return r.reshape(8,4,8,4).trace(axis1=1,axis2=3)
    same(reduce(states[0]),reduce(states[1]))
    assert not np.allclose(np.linalg.eigvalsh(H[0]),np.linalg.eigvalsh(H[1]))
    assert not np.isclose(np.trace(states[0]@states[0]),np.trace(states[1]@states[1]))
    for k in range(12):
        V=step(herm(8),rng.random())
        P=V[:,:4]@adj(V[:,:4])
        op=kron(P if k%3==0 else V,np.eye(4))
        for i in range(2):
            U=step(H[i],t*(k+1)/7)
            states[i]=U@op@states[i]@adj(op)@adj(U)
        same(reduce(states[0]),reduce(states[1]))
    # Fresh runs for the controlled three-bit trial.
    blank=np.ones(8)/np.sqrt(8)
    for h in H:
        U=step(h,t)
        for b,r in product(range(2),repeat=2):
            env=np.eye(4)[2*b+r]
            q=np.array([1,1j*charges[b]])/sqrt(2)
            expected=kron(q,q,q,env)
            actual=U@kron(blank,env)
            same(abs(np.vdot(expected,actual)),1)
            for error in range(3):
                a=[I,I,I];a[error]=Z
                bad=kron(*a,np.eye(4))@actual
                basis=np.column_stack([np.array([1,1j*c])/sqrt(2) for c in charges])
                out=abs(kron(adj(basis),adj(basis),adj(basis),np.eye(4))@bad)**2
                same(sum(out[i] for i in range(32) if ((i//4).bit_count()>=2)==bool(b)),1)
    # Both clocks can flip the three marks and yet the local histories coincide.
    for s in (0,.13,t,2*t):
        f=(1+(cos(2*g*s)+1j*tanh(g)*sin(2*g*s))**6)/2
        for h in H:
            rho=gibbs(h)[0]
            # For diagonal dynamics the four-index contraction reduces to two indices.
            L=np.diag(step(h,s)).reshape(8,4)
            C=np.einsum('ae,be,ae->ab',np.diag(rho).reshape(8,4),L.conj(),L)
            same(np.sum(C*C.T),f)
    print('Two locally indistinguishable writers have different spectra and purities. Both correct each single flip by majority.')
    print('Twelve consecutive local operations matched branch weights and local states.')
    print(f'Real swap return at the write time = {(1-tanh(g)**6)/2:.9f}. At twice that wait it returns to 1.')
def boundary():
    # Four commuting spins. Exact thermal cost and the short-time curvature.
    spins=np.array(list(product([-1.,1.],repeat=4)))
    def data(h):
        rho,e,p,V=gibbs(np.diag(h))
        p=np.diag(rho).reshape([2]*4)
        def bill(C):
            A=tuple(i for i in range(4) if i in C)
            B=tuple(i for i in range(4) if i not in C)
            prod=p.sum(axis=A,keepdims=True)*p.sum(axis=B,keepdims=True)
            return (prod-p).ravel()@h
        return sum(bill([i]) for i in range(4))-sum(bill([0,j]) for j in range(1,4))
    # Add all possible one-, two- and three-spin terms.
    from itertools import combinations
    basis=np.array([spins[:,c].prod(axis=1) for k in (1,2,3) for c in combinations(range(4),k)])
    for _ in range(24):same(data(rng.normal(size=14)@basis),0)
    same(data(.6*spins.prod(axis=1)),.6*tanh(.6))
    # Test the fourth-region contrast, with no metric or embedding.
    print(f'Four-region contrast for g=0.6 full parity = {data(.6*spins.prod(axis=1)):.9f}. All 24 lower-order controls gave 0.')
if __name__=='__main__':
    for d,b in ((2,2),(3,2),(2,3)):
        for _ in range(12):
            H=herm(d*b)/3
            test_mode(H,kron(mat(d),np.eye(b)))
            cut(H,d,b)
    same(test_mode(np.diag([0.,1.,2.]),np.diag([1.,2.],1)),0)
    print('36 randomly mixed local echoes, 144 later times, one zero-score control and 36 two-copy identities passed.')
    hidden()
    boundary()
    # For a diagonal interaction the swap curvature averages over two independent strings.
    spins=np.array(list(product([-1.,1.],repeat=4)))
    def curvature(C,h):
        mask=sum(1<<(3-i) for i in C)
        x,y=np.indices((16,16))
        k=(x^y)&mask
        delta=h[x^k]+h[y^k]-h[x]-h[y]
        return np.mean(delta**2)/4
    masks=[set(i for i in range(4) if (m>>i)&1) for m in range(1,16)]
    for _ in range(12):
        g=rng.normal(size=15)
        h=sum(a*spins[:,sorted(m)].prod(axis=1) for a,m in zip(g,masks))
        for C in masks:
            same(curvature(C,h),sum(a*a for a,m in zip(g,masks) if C&m and m-C))
        same(sum(curvature([i],h) for i in range(4))-sum(curvature([0,j],h) for j in range(1,4)),g[-1]**2)
    print('180 diagonal cut curvatures matched support weights. All fourth-region contrasts matched.')
    # A near-return can deceive even two waits with an irrational ratio.
    for k in (1,70,2378):
        q=(sin(pi*k)**2+sin(pi*k*sqrt(2))**2)
        assert abs(sin(pi*k/(2*k))**2-1)<1e-12
        print(f'Coupling index {k:4}: sum of normalized losses (4q) = {q:.9f}, hidden peak 4q is 1.')
