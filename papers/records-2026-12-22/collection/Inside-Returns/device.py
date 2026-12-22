"""One reversible wall collision in two readouts. Python 3.9+, NumPy.
No network or random draws. Imports the previous gate by file path.
Matrices on the full workspace are applied by indexing and tensor factors.
"""
from itertools import product
from pathlib import Path
from runpy import run_path
from math import pi, sin, cos, sqrt, acos
import numpy as np

if not __debug__:
    raise RuntimeError("Enable assertions")
direct6 = run_path(str(Path(__file__).resolve().parents[1]/"Inside-Branches"/"supply.py"))["direct6"]
n,m = 3,4
x,y = 1/n,1/m
v = 2*x*y/(x*x+y*y)
a,b = (1+v)/2,(1-v)/2
s = a*a+b*b
C = s*(a**3+b**3)
tau = 2.
r = sin(tau*np.hypot(x,y))**2
tie = np.array([[1.,1.],[1.,-1.]])/sqrt(2)


def near(z,w):
    assert np.max(np.abs(z-w))<2e-11


def prepare(q,physical):
    w = np.sqrt(q)
    z = w.copy()
    z[0] -= 1
    address = np.eye(len(q))-2*np.outer(z,z)/(z@z)
    if physical:
        # Basis 0=sum, 1=difference, 2=blank. No measured ready bit.
        G = np.array([[0,0,x+y],[0,0,x-y],[x+y,x-y,0.]])/sqrt(2)
        eig,U = np.linalg.eigh(G)
        P = (U*np.exp(-1j*tau*eig))@U.T
        beta = np.array([-1j*sqrt(r*a),-1j*sqrt(r*b),cos(tau*np.hypot(x,y))])
        near(P[:,2],beta)
        near(P.conj().T,np.diag([1,1,-1])@P@np.diag([1,1,-1]))
        zero = 3**6-1
    else:
        P = np.array([[sqrt(a),-sqrt(b)],[sqrt(b),sqrt(a)]])
        beta = P[:,0]
        zero = 0
    return [address,tie]+[P]*6, np.kron(np.kron(w,tie[:,0]),kron6(beta)),zero


def kron6(beta):
    z=np.ones(1)
    for _ in range(6):
        z=np.kron(z,beta)
    return z


def rotate(u,ops,inverse=False):
    # First tensor index is the target, all others are fresh registers.
    shape=u.shape
    u=u.reshape([len(u)]+[len(op) for op in ops])
    for i,op in enumerate(ops,1):
        z=op.conj().T if inverse else op
        u=np.moveaxis(np.tensordot(z,u,axes=(1,i)),0,i)
    return u.reshape(shape)


def instance(name,k,edges,pins=(),physical=False,weighted=False):
    q=np.arange(1.,k+1) if weighted else np.ones(k)
    q/=sum(q)
    adj=[[] for _ in range(k)]
    for i,j in edges:
        adj[i].append(j)
        adj[j].append(i)
    dim=2**k
    spins=[[z>>i & 1 for i in range(k)] for z in range(dim)]
    # Each entry in pins denotes a bond to a fixed outside bit 0.
    walls=np.array([sum(t[i]!=t[j] for i,j in edges)+sum(t[i] for i in pins)
                    for t in spins])
    p=(b/a)**(walls/2)
    p/=np.linalg.norm(p)
    if not pins:
        # Coherent edge bits and a fair seed. Keep words compatible with
        # endpoint XORs, then erase each edge by those two endpoint values.
        bits={tuple(t[i]^t[j] for i,j in edges) for t in spins}
        assert len(bits)==dim//2
        cut=sum(a**(len(z)-sum(z))*b**sum(z) for z in bits)
        even=sum(v**sum(z) for z in product((0,1),repeat=len(edges))
                 if all(sum(z[h] for h,e in enumerate(edges) if i in e)%2==0
                        for i in range(k)))
        near(cut,even*2**(k-1-len(edges)))
        near(p,np.sqrt(a**(len(edges)-walls)*b**walls/(2*cut)))
    ops,g,zero=prepare(q,physical)
    D=len(g)
    near(g.conj()@g,1.)
    radix=3 if physical else 2
    eta=r**6 if physical else 1.
    labels=[(i,coin,z) for i,coin in product(range(k),range(2))
            for z in product(range(radix),repeat=6)]
    lookup={t:l for l,t in enumerate(labels)}
    assert len(labels)==D
    K=np.eye(dim)
    perm=np.arange(dim*D)
    ok=np.zeros(D,dtype=bool)
    for u,t in enumerate(spins):
        neighbors=[tuple(t[j] for j in adj[i])+(0,)*pins.count(i) for i in range(k)]
        # Independent formula for the classical heat bath, including failures.
        for i,w in enumerate(q):
            z=neighbors[i]
            low=z.count(0)
            hi=len(z)-low
            weights=[a**low*b**hi,a**hi*b**low]
            flip=w*eta*C*weights[1-t[i]]/sum(weights)
            K[u,u]-=flip
            K[u^(1<<i),u]+=flip
        for l,(i,coin,z) in enumerate(labels):
            if 2 in z:
                continue
            centre,after,accept=direct6(t[i],neighbors[i],z,coin)
            target=u^((centre^t[i])<<i)
            assert walls[target]+sum(after)==walls[u]+sum(z)
            perm[u*D+l]=target*D+lookup[i,coin,after]
            if u==0:
                ok[l]=accept
            assert ok[l]==accept
    assert np.array_equal(perm[perm],np.arange(dim*D))
    assert np.array_equal(ok[perm%D],np.tile(ok,dim))
    near(abs(g[ok])@abs(g[ok]),eta*C)
    near(K.sum(axis=0),1.)
    near(K@p**2,p**2)
    near(K*p[None,:]**2,(K*p[None,:]**2).T)

    def collide(u):
        return u.reshape((dim*D,)+u.shape[2:])[perm].reshape(u.shape)

    def back(Y):
        return np.einsum('j,ijk->ik',g.conj(),Y)

    def front(F):
        return F[:,None,:]*g[None,:,None]

    I=np.eye(dim)
    J=front(I)
    V=collide(J)
    near(back(J),I)
    near(collide(p[:,None]*g),p[:,None]*g)
    for i in range(dim):
        near(V[i].conj().T@V[i],np.diag(K[i,:]))
    A=back(V)
    near(A,K*p[None,:]/p[:,None])
    near(A,A.conj().T)
    near(A@p,p)
    assert min(np.linalg.eigvalsh(A))>=1-eta*C-1e-11

    # Actual R U steps on all target columns, plus a separate run using
    # explicit P, U, P inverse, blank phase flip on a complex target state.
    Y=J.copy()
    f=np.arange(1,dim+1)*np.exp(.31j*np.arange(dim))
    f/=np.linalg.norm(f)
    L=np.zeros((dim,D),complex)
    L[:,zero]=f
    near(rotate(L,ops),f[:,None]*g)
    older,now=None,I
    ret=[]
    if not pins:
        S=p[:,None]*(2*np.asarray(spins)-1)
        pulse=[]
    for t in range(9):
        near(back(Y),now)
        near(np.linalg.norm(Y),sqrt(dim))
        if t<=3:
            near(L[:,zero],now@f)
            L=rotate(collide(rotate(L,ops)),ops,inverse=True)
            L*=-1
            L[:,zero]*=-1
        ret.append(now[1,1].real)
        if not pins and t<=2:
            pulse.append((S.T@back(Y)@S).real)
        older,now=now,(A if t==0 else 2*A@now-older)
        if t<8:
            Y=collide(Y)
            Y=2*front(back(Y))-Y
    m1,m2,m3=[np.linalg.matrix_power(K,j)[1,1] for j in (1,2,3)]
    near(ret[2],2*m2-1)
    near(ret[3],4*m3-3*m1)
    print(f'{name:14s} {dim*D:6d}  {eta*C:.8f}  {m2:.8f}  {ret[2]: .8f}  {ret[3]: .8f}')
    if not pins:
        diag=np.eye(k,dtype=bool)
        near((pulse[1]-pulse[0])[~diag],0.)
        adjacent=np.array([[j in adj[i] for j in range(k)] for i in range(k)])
        change=pulse[2]-pulse[0]
        if np.any(~(adjacent|diag)):
            near(change[~(adjacent|diag)],0.)
        assert np.all(change[adjacent] < -1e-10)
        if name in ('star','weighted ring','qutrit star'):
            print(f'  parity success {cut:.8f}, pulse shift edge 0-1 at t=2: {change[0,1]:.10f}')

    if name=='star':
        # Relative minus sign on rejection, no change to target populations.
        wrong=V*np.where(ok,1,-1)[None,:,None]
        for i in range(dim):
            near(wrong[i].conj().T@wrong[i],np.diag(K[i,:]))
        shifted=back(wrong)
        near(shifted,A-2*(1-C)*I)
        near(shifted@p,(2*C-1)*p)
        print(f'  reject-phase control: quiet bath return 1 -> {np.linalg.norm(shifted@p)**2:.8f}')
    if name=='pinned line':
        z=np.array(spins)*2-1.
        z-=p**2@z
        old=[]
        angles=[]
        for j in range(1,k+1):
            old.append(s-v*cos(j*pi/(k+1)))
            wave=p*(z@np.sin(np.arange(1,k+1)*j*pi/(k+1)))
            wave/=np.linalg.norm(wave)
            lam=1-C*old[-1]/(k*s)
            near(A@wave,lam*wave)
            angles.append(acos(lam))
        ratio=old[0]/old[1]
        near(ratio,(sin(angles[0]/2)/sin(angles[1]/2))**2)
        print(f'  waves loss ratio = squared half-sine ratio {ratio:.8f}, squared angle ratio {(angles[0]/angles[1])**2:.8f}')


print('n=3, m=4, v=0.96; target x=1 (low bit set). K acts on probability columns.')
print('graph           joint  activation  (K^2)xx   return t=2   return t=3')
path=[(0,1),(1,2)]
star=[(0,1),(0,2),(0,3)]
instance('path',3,path)
instance('star',4,star)
instance('triangle',3,path+[(2,0)])
instance('weighted ring',4,path+[(2,3),(3,0)],weighted=True)
instance('pinned line',3,path,pins=(0,2))
instance('qutrit star',4,star,physical=True)
print(f'Fixed exposure {tau:g}: ready={r:.8f}, six ready={r**6:.8f}, bank L=8 coverage={(1-(1-r)**8)**6:.8f}.')
print('PASS: all effects, equilibrium, discriminant, powers 0..8, explicit preparation and inverse 0..3.')
