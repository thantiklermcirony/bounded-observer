"""Numerical test for the boundary moment argument. Synthetic examples only."""
import numpy as np
rng=np.random.default_rng(143)

def unit(q):
    return np.linalg.qr(rng.normal(size=(q,q))+1j*rng.normal(size=(q,q)))[0]

def block(v,q): return slice(v*q,(v+1)*q)

def network(v,q,edges,pot):
    h=np.kron(np.diag(pot),np.eye(q,dtype=complex))
    weights=np.zeros((v,v))
    for a,b,t,u in edges:
        assert not weights[a,b] and a!=b and t>0
        h[block(b,q),block(a,q)]=t*u
        h[block(a,q),block(b,q)]=t*u.conj().T
        weights[a,b]=weights[b,a]=t
    return h,weights

def measure(h,b,q,k):
    seed=np.eye(len(h),dtype=complex)[:,:b*q]
    a=seed.copy()
    m=[]
    for _ in range(k+1):
        m.append(a[:b*q].copy())
        a=h@a
    return m

def reconstruct(m,w):
    # w is only an adjacency mask. No hidden block from the original operator enters this function.
    n=len(w)
    q=max(1,int(round(np.trace(m[0]).real/2))) # two calibrated boundary sites
    assert m[0].shape==(2*q,2*q)
    e=np.eye(2*q)
    rep={0:[e[:,:q]],1:[e[:,q:]]}
    parent={}
    def val(u,v):
        return sum(x.conj().T@m[i+j+1]@y
                   for i,x in enumerate(rep[u]) for j,y in enumerate(rep[v]))
    while len(rep)<n:
        pending={}
        for u in rep:
            unknown=[v for v in range(n) if w[u,v]>0 and v not in rep]
            if len(unknown)!=1: continue
            v=unknown[0]
            if v in pending:continue
            coeff=[np.zeros((2*q,q),dtype=complex) for _ in range(2+max(len(r)-1 for r in rep.values()))]
            for k,a in enumerate(rep[u]):coeff[k+1]+=a
            for p in rep:
                if u!=p and w[u,p]==0:continue
                coupling=val(p,u)
                for k,a in enumerate(rep[p]):coeff[k]-=a@coupling
            gram=sum(a.conj().T@m[i+j]@b for i,a in enumerate(coeff)
                     for j,b in enumerate(coeff))
            g,t=np.linalg.eigh((gram+gram.conj().T)/2)
            assert g.min()>0
            pending[v]=[a@(t*g**(-.5))@t.conj().T for a in coeff]
            parent[v]=u
        assert pending
        rep.update(pending)
    return np.block([[val(u,v) for v in range(n)] for u in range(n)]),parent

# Two rails with rungs at arbitrary levels. Every depth adds two new vertices.
def run(d,q,matrix):
    n=2*(d+1)
    edges=[(j,j+2,rng.uniform(.6,.85),unit(q)) for j in range(n-2)]
    edges+=[(j,j+1,rng.uniform(.2,.7),unit(q)) for j in range(0,n,2)]
    h,w=network(n,q,edges,rng.uniform(-.2,.2,n))
    if matrix:
        for i in range(n):
            a=block(i,q)
            onsite=unit(q)
            h[a,a]+=.1*(onsite+onsite.conj().T)
        for i,j,_,_ in edges:
            a,b=block(i,q),block(j,q)
            h[b,a]=h[b,a]@np.diag(rng.uniform(.85,1.15,q))
            h[a,b]=h[b,a].conj().T
    m=measure(h,2,q,2*d+1)
    recovered,parent=reconstruct(m,w>0)
    frame=np.eye(n*q,dtype=complex)
    for v,u in parent.items():
        a,b=block(v,q),block(u,q)
        # Independent polar normalization using the known full matrix for testing.
        l,_,r=np.linalg.svd(h[a,b]@frame[b,b])
        frame[a,a]=l@r
    return np.max(abs(recovered-frame.conj().T@h@frame))

def sharp(d,q):
    n=2*(d+1)
    I=np.eye(q)
    X=I[::-1]
    def moments(U):
        edges=[(j,j+2,1,I) for j in range(n-2)]+[(0,1,1,I),(n-2,n-1,1,U)]
        h,_=network(n,q,edges,np.zeros(n))
        return measure(h,2,q,2*d+1)
    a,b=moments(I),moments(X)
    assert all(np.array_equal(i,j) for i,j in zip(a[:-1],b[:-1]))
    assert np.array_equal(a[-1][:q,q:]-b[-1][:q,q:],I-X)

def triangle():
    # Scalar flux +i with two identical channels vs +i and -i channels.
    # The 3 by 3 matrix has distinct real site potentials.
    I=np.eye(2); X=I[::-1]
    h,_=network(3,1,[(0,1,.8,np.eye(1)),(1,2,.6,np.eye(1)),(2,0,.7,1j*np.eye(1))],[.1,.3,-.6])
    ev,f=np.linalg.eigh(h)
    # Match the phase of the primitive eigenfunctions at root 0.
    g=f.conj()*(f[0]/f[0].conj())[None,:]
    u=g@f.conj().T
    W=np.kron(np.eye(3),(I+X)/2)+np.kron(u,(I-X)/2)
    A=np.kron(h,I)
    B=np.kron(h,(I+X)/2)+np.kron(h.conj(),(I-X)/2)
    assert np.linalg.norm(W@W.conj().T-np.eye(6))<1.e-12
    assert np.linalg.norm(W[:,:2]-np.eye(6)[:,:2])<1.e-12
    assert np.linalg.norm(W@A@W.conj().T-B)<1.e-12
    assert np.linalg.norm(W[2:4,4:6])>.01
    # With two boundary sites at 0 and 1, a second moment separates the devices.
    assert abs(np.linalg.norm((A@A-B@B)[:2,2:4],2)-.84)<1.e-12
    for _ in range(40):
        delta=unit(2)
        control=np.zeros((6,6),complex)
        control[:2,:2]=delta+delta.conj().T
        assert np.linalg.norm(W@(A+control)@W.conj().T-(B+control))<1.e-11

if __name__=='__main__':
    triangle()
    print('One mixing unitary fixes the whole two-dimensional root on the complex triangle. 40 root perturbations passed.')
    print('Second site available. Difference at moment two has block norm 0.84.')
    for d in range(1,13):sharp(d,2)
    print('Two arms and a closing link. First difference at moment 2d+1 for all d from 1 through 12.')
    for d in range(1,6):
        errors=[run(d,q,matrix) for q in (1,2,3,5) for matrix in [False,True] for _ in range(5)]
        print('Depth',d,'20 unitary-weighted and 20 general block ladders reconstructed within 1e-7.')
        assert max(errors)<1.e-7
    for d in (1,2,4,6):
        tau=.25
        I=np.eye(2)
        edges=[(i,i+2,tau,I) for i in range(2*d)]+[(0,1,1,I)]
        def last(u):
            h,_=network(2*d+2,2,edges+[(2*d,2*d+1,1,u)],np.zeros(2*d+2))
            return measure(h,2,2,2*d+1)[-1]
        gap=np.linalg.norm(last(I)-last(I[::-1]),2)
        assert abs(gap-2*tau**(2*d))<1.e-14
        print('Depth',d,'moment gap for quarter-strength arms %.7g'%gap)
