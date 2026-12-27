"""Causal tester for R288. Compare literal coherent feedback with a
normalized Choi network, checking the good past argument at each cut.
All matrices may be complex. Standard input dimension 4, retained qubit.
"""
from probe import sectors
import numpy as np

def haar(n,rng):
    a=rng.normal(size=(n,n))+1j*rng.normal(size=(n,n))
    q,r=np.linalg.qr(a)
    return q*np.sign(r.diagonal().real)

def process(u,n):
    D=u.shape[2]
    z=np.eye(D)[None,:,:]/np.sqrt(D)
    out=[z.reshape(1,-1)]
    for _ in range(n):
        z=np.einsum('xaji,pib->pxajb',u,z).reshape(-1,D,D)/2
        out.append(z.reshape(-1,D*D))
    return out

def policy(n,rng):
    # Controller maps all previous outputs coherently into later inputs.
    # Axes before each interaction are (previous pairs, input, memory).
    start=haar(8,rng)[:,0].reshape(4,2)
    gates=[haar(8,rng).reshape(4,2,4,2) for _ in range(n-1)]
    X=start[None,:,:]
    B=[np.ones((1,1))]
    for t in range(n):
        L=np.einsum('par,jx->jrpxa',X,np.eye(4)).reshape(8,-1)
        B.append(2**(t+1)*L)
        if t+1<n:
            X=(gates[t].reshape(8,8)@L).T.reshape(-1,4,2)
    return B,start,gates

def direct(u,start,gates):
    D=u.shape[2]
    state=np.einsum('ar,ib->arib',start,np.eye(D)/np.sqrt(D))
    for t in range(1+len(gates)):
        out=np.einsum('xaji,arib->xrjb',u,state)
        if t<len(gates):
            state=np.einsum('arxs,xsjb->arjb',gates[t],out)
    return out.reshape(8,D*D)

def basis(x):
    u,s,v=np.linalg.svd(x,full_matrices=False)
    assert not np.any((s>1.e-12)&(s<1.e-7))
    return u[:,s>1.e-9],np.min(s[s>1.e-9])**2

def cut(U,x):
    z=x.reshape(U.shape[0],-1)
    return (U@(U.conj().T@z)).reshape(x.shape)
def norm(x):return np.linalg.norm(x)
def test(S,n,rng,theta):
    u=sectors(S)
    v=u.astype(complex)
    v[:,1]*=np.exp(1j*theta)
    T=process(u,n)
    Y=process(v,n)
    B,a,g=policy(n,rng)
    np.testing.assert_allclose(B[n]@Y[n],direct(v,a,g),atol=2.e-14)
    np.testing.assert_allclose(B[n]@T[n],direct(u,a,g),atol=2.e-14)
    P,c=zip(*(basis(t) for t in T))
    E=haar(8,rng)[:3,:]
    y=Y[n]
    loss=0.;cost=0.;miss=np.zeros_like(y)
    for t in range(1,n+1):
        q=cut(P[t-1],y)-cut(P[t],y)
        r=cut(P[t-1],Y[t])-cut(P[t],Y[t])
        assert abs(norm(q)-norm(r))<2.e-12
        # Sum all future observations after a prefix intervention.
        assert abs(norm(B[n]@q)-norm(B[t]@r))<2.e-12
        assert norm(E@B[n]@q)<=4*norm(r)/np.sqrt(c[t-1])+2.e-12
        # Also test the identity for a separate non-projective filter.
        l=P[t-1].shape[1]
        f=rng.normal(size=(l,1))+1j*rng.normal(size=(l,1))
        f=.73*(P[t-1]@f)/norm(f)
        assert abs(norm(B[n]@cut(f,y))-norm(B[t-1]@cut(f,Y[t-1])))<2.e-12
        loss+=norm(r)**2
        cost+=norm(E@B[n]@q)
        miss+=q
    assert abs(norm(miss)**2-loss)<2.e-12
    assert norm(E@B[n]@miss)<=cost+2.e-12
    assert cost<=4*np.sqrt(n*loss/min(c))+2.e-12
    assert norm(E@B[n]@P[n])<=1/np.sqrt(c[n])+2.e-12
    # Compressed event bound and actual discrepancy.
    full=E@B[n]@y
    ideal=E@B[n]@T[n]
    good=E@B[n]@cut(P[n],y)
    z=np.column_stack([T[n],y])
    _,W=np.linalg.qr(z,mode='reduced')
    w=W.shape[1]//2
    tr=np.abs(np.linalg.eigvalsh(W[:,:w]@W[:,:w].conj().T-W[:,w:]@W[:,w:].conj().T)).sum()/2
    assert abs(norm(ideal)**2-norm(good)**2)<=tr/c[n]+1.e-11
    delta=abs(norm(ideal)**2-norm(full)**2)
    assert delta<=tr/c[n]+(2+cost)*cost+2.e-12
    return delta

if __name__=='__main__':
    rng=np.random.default_rng(287)
    tests=cuts=0
    for s in (1,2,3,4):
        for n in (1,2,3):
            for theta in (0,.02,.71):
                x=test(s,n,rng,theta)
                if not theta:assert x<1.e-12
                tests+=1;cuts+=n
    print(tests,'coherent controllers matched direct evolution.')
    print(cuts,'prefix cuts passed both projection and independent filter checks.')
    print('All amplitude and event bounds passed.')
