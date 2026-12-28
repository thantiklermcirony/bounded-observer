"""R337. Full accessible dynamics for d=2. No on-resonance truncation.
Only components exactly orthogonal to every launched/contact vector are omitted.
"""
import numpy as np
from numpy.linalg import norm,eigh
from math import pi,sqrt

N=3
nv,nf,ne=9,18,27
dim=nv+nf+ne
lam=np.array([6.,3+sqrt(3),3.,3-sqrt(3)])
aliases=np.sqrt(6/lam)
eps=1e-4

def lattice():
    idx=lambda x,y: N*(x%N)+(y%N)
    faces=[]
    for x in range(N):
        for y in range(N):
            i,j,h,l=idx(x,y),idx(x+1,y),idx(x+1,y+1),idx(x,y+1)
            faces.extend([(i,j,h),(i,h,l)])
    es={}
    D=np.zeros((ne,nf))
    for k,(i,j,h) in enumerate(faces):
        for a,b in ((i,j),(j,h),(h,i)):
            e=es.setdefault(tuple(sorted((a,b))),len(es))
            D[e,k]=1 if a<b else -1
    B=np.zeros((ne,nv))
    for (i,j),e in es.items():B[e,i],B[e,j]=-1.,1.
    assert not (B.T@D).any() and (D.T@D)[0,1]==-1
    assert np.all((D!=0).sum(1)==2)
    return B,D
B,D=lattice()
def hop(R):
    Q=np.column_stack([B,sqrt(6)*R*D])
    z=np.zeros_like(Q)
    return np.block([[z,Q.T],[Q,z]])

def ports():
    f,h=np.eye(dim)[nv:nv+2]
    return [f]+[(f+h)/sqrt(2*(2-a/3)) for a in lam[1:]]

def spectral(H,w):
    x,V=eigh(H)
    cols=[]
    vals=[]
    for block in np.split(np.arange(len(x)),np.flatnonzero(np.diff(x)>1e-8)+1):
        Q=V[:,block]
        v=Q@(Q.T@w)
        if norm(v)>1e-9:
            vals.append(x[block].mean())
            cols.append(v/norm(v))
    U=np.column_stack(cols)
    vals=np.array(vals)
    assert norm(U.T@U-np.eye(len(vals)))<1e-11
    assert norm(U@(U.T@w)-w)<1e-11
    assert norm(H@U-U*vals)<1e-10
    return vals,U

i=np.eye(dim)[0]
x,W=spectral(hop(0.),i)
v=W[:,-1]
assert abs(x[-1]-3)<1e-12 and abs(v@i-1/3)<1e-12
assert len(x)==5
# All 25 vertex-pair combinations are kept, including repeated energies.
A=np.kron(W,W)
ea=(x[None,:]+x[:,None]).ravel()
h=np.kron(i,i)
overlap=A.T@h
assert abs(overlap[-1]-1/9)<1e-12
assert np.allclose(A[:,-1],np.kron(v,v))

def full(R,u):
    H=hop(R)
    assert norm(H@W-W*x)<1e-10
    y,Z=spectral(H,u)
    # Algebraic check of embedding into the original one/two-pulse operator.
    AA=A.reshape(dim,dim,len(ea))
    acted=np.einsum('il,ljk->ijk',H,AA)+np.einsum('jl,ilk->ijk',H,AA)
    assert norm(acted.reshape(A.shape)-A*ea)<1e-10
    assert norm(A@overlap-h)<1e-11 and norm(Z@(Z.T@u)-u)<1e-11
    G=eps*np.outer(overlap,Z.T@u)
    K=np.block([[np.diag(ea-6),G],[G.T,np.diag(y-6)]])
    vals,U=eigh(K)
    a=U[len(ea)-1]
    assert abs((a*a)@vals)<1e-12
    assert abs(norm(a*vals)-eps*norm(u)/9)<1e-13
    return vals,U,a
def prob(R,u,phases):
    w,U,a=full(R,u)
    z=U@(a[:,None]*np.exp((-1j*54/eps)*np.outer(w,phases)))
    assert np.max(abs((abs(z)**2).sum(0)-1))<1e-11
    return (abs(z[len(ea):])**2).sum(0)

def clock(phases,m=64):
    n=np.arange(m)
    a=np.sqrt(2/(m+1))*np.sin((n+1)*np.pi/(m+1))
    return abs(((-1.)**n*a)@np.exp(-2j*np.outer(n,phases)))**2/m

def test():
    samples=4096
    t=np.arange(samples)*pi/samples
    weight=clock(t)
    assert abs(weight.mean()-1/64)<1e-12
    assert abs(np.average(np.cos(t)**2,weights=weight)-np.sin(pi/130)**2)<1e-12
    print('Side 3, d=2. Accessible subspace verified in the full 2970-dimensional device.')
    print('4096 common phases. Unconditioned probability of selected clock label = 1/64.')
    for a,R in enumerate(aliases):
        H=hop(R)
        mu,S=spectral(H,ports()[0])
        y=S[:,np.argmin(abs(mu-6))]
        assert abs(H@y-6*y).max()<1e-11
        assert abs((ports()[0]@y)**2-[1,6,4,6][a]/36)<1e-11
        if a==0:
            assert all(abs(u@y)<1e-10 for u in ports()[1:])
        else:
            # Degenerate eigenspaces generally see different bright directions.
            mu2,S2=spectral(H,ports()[a])
            y2=S2[:,np.argmin(abs(mu2-6))]
            assert abs(H@y2-6*y2).max()<1e-11
            assert abs(abs(ports()[a]@y2)-abs(ports()[0]@y))<1e-10
    print('R            primary peak   accepted answer "same" at clock label 32 (quadrature)')
    for R in [.5,1-1/600,1-1e-6,1.,1+1e-6,1+1/600,*aliases[1:],2.,3.]:
        p=np.array([prob(R,u,t) for u in ports()])
        acc=(p[0]*np.prod(1-p[1:],axis=0))**4
        ans=np.average(acc,weights=weight)
        print('%11.8f     %.7f                 %.7f'%(R,p[0].max(),ans))
        if R==1:
            assert np.max(abs(p[0]-np.sin(t)**2))<.001
            assert min(acc[abs(t-pi/2)<=.04])>1-.0086 and ans>1-.0038
        elif abs(R-1)>.0016:assert max(acc)<.0083
        if min(abs(R-aliases[1:]))<1e-12:
            a=np.argmin(abs(R-aliases))
            assert p[0].max()>.999 and max(abs(p[0]-p[a]))<.001
    print('Values near 1 illustrate finite resolution. The numerical average is a sample grid.')
    print('Bounds for continuous time come from the written estimates and bounds.py.')

if __name__=='__main__':test()
