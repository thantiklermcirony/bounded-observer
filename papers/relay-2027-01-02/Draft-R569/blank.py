"""Blank.md. A finite controller, including coherent scratch and a passive reference."""
import os
for key in ('OPENBLAS_NUM_THREADS','MKL_NUM_THREADS','OMP_NUM_THREADS'):
    os.environ[key]='1'
import numpy as np
if not __debug__: raise RuntimeError('Enable assertions')
rng=np.random.default_rng(56974)
adj=lambda x:x.conj().swapaxes(-1,-2)
op=lambda x:np.linalg.norm(x,2)
def close(x,y,tol=2.e-10):
    err=np.max(abs(x-y))
    assert err<tol,err

def channel(q):
    # Nine constructed letters, their inverses and an idle branch.
    v=rng.normal(size=(9,q,q))+1j*rng.normal(size=(9,q,q))
    u,r=np.linalg.qr(v)
    p=r.diagonal(axis1=-2,axis2=-1)
    u=u*(p/abs(p))[:,None,:]
    letters=np.concatenate((np.eye(q)[None],u,adj(u)))
    weights=np.array([18]+[1]*18)/36
    pair=np.stack([np.kron(x,x.conj()) for x in letters])
    E=np.einsum('a,aij->ij',weights,pair)
    d=q*q
    omega=np.eye(q).reshape(-1)/np.sqrt(q)
    P=np.outer(omega,omega)
    close(E,adj(E)); close(E@omega,omega)
    close(pair@P,P); close(P@pair,P)
    X=(u[0]+1j*u[2]).reshape(-1)
    energy=sum(np.linalg.norm(a@X.reshape(q,q)-X.reshape(q,q)@a)**2 for a in u)/36
    close(np.vdot(X,X-E@X),energy)
    lam=np.linalg.eigvalsh(E)
    assert lam[0]>=-1.e-12 and 0<lam[-2]<1
    rho=lam[-2]
    close(op(E-P),rho)
    k=int(np.ceil(np.log(q**-6)/np.log(rho)))
    ell=int(np.ceil(np.log(q**-4/2)/np.log(rho)))
    H=np.linalg.matrix_power(E,k).reshape(q,q,q,q).transpose(0,2,1,3).reshape(d,d)/q
    # Independently apply the channel to just the first factor.
    left=np.stack([np.kron(x,np.eye(q)) for x in letters])
    h=P
    for _ in range(k):
        h=np.einsum('a,aij->ij',weights,adj(left)@h@left)
    close(h,H)
    delta=H-np.eye(d)/d
    assert np.linalg.norm(delta)<=rho**k+1.e-12
    assert np.sum(abs(np.linalg.eigvalsh(delta)))<=q*rho**k+1.e-12
    # Selector preparation by a real Householder reflection.
    e=np.eye(19)[0]-np.sqrt(weights)
    e/=np.linalg.norm(e)
    close(np.eye(19)[0]-2*e[0]*e,np.sqrt(weights))
    def stage(y,step,inverse=False):
        # y axes [scratch sector, pair, remaining registers flattened].
        # Only clean and one currently selected failure sector participate.
        ix=np.r_[0,1+18*step:1+18*(step+1)]
        x=y[ix]
        def mix(z):
            a=z.reshape(19,-1)
            return (a-2*e[:,None]*(e@a)).reshape(z.shape)
        y[ix]=mix((adj(pair) if inverse else pair)@mix(x))
    def sign(y,check=False):
        for t in range(ell): stage(y,t)
        if check: close(y[0],np.linalg.matrix_power(E,ell))
        y[0]*=-1
        for t in reversed(range(ell)): stage(y,t,True)
    sectors=1+18*ell
    Y=np.zeros((sectors,d,d),complex)
    Y[0]=np.eye(d)
    sign(Y,True)
    out=Y.reshape(-1,d)
    close(adj(out)@out,np.eye(d))
    Y[0]-=np.eye(d)-2*P
    defect=Y.reshape(-1,d)
    close(defect@omega,0)
    err=op(defect)
    close(err,2*rho**ell)
    assert err<=q**-4+1.e-12
    print(f'{q:2}  {rho:.6f}   {k:2}   {ell:2}    {op(delta):.3e}   {err:.3e}')
    def table(N):
        W=np.broadcast_to(np.eye(q),(N,q,q))
        for _ in range(k):
            W=letters[rng.choice(19,size=N,p=weights)]@W
        return np.kron(W,np.eye(q))
    return omega,table,sectors,sign,err

def amplify(omega,W,sectors,sign,err,scratch=False):
    # The columns of X are a passive reference. X=I/sqrt(d) probes all
    # inputs simultaneously, including a maximally mixed pair marginal.
    N,d,_=W.shape
    q=round(np.sqrt(d)); j=round(np.pi*q/4-.5)
    X=np.eye(d)/np.sqrt(d)
    B=(omega@W)/np.sqrt(N)
    H=adj(B)@B
    close(H,np.mean(adj(W)@np.outer(omega,omega)@W,axis=0))
    vals,V=np.linalg.eigh(H)
    assert min(vals)>0 and max(vals)<1
    s=np.sqrt(vals); theta=np.arcsin(s)
    J=(B@V/s)@adj(V)
    close(adj(J)@J,np.eye(d))
    def prepare(x):return (W@x)/np.sqrt(N)
    def reflect(y):
        # Undo each route, reflect about the uniform label, then reapply
        # the routes. This acts separately in each scratch sector.
        x=adj(W)@y
        return W@(2*x.mean(axis=-3,keepdims=True)-x)
    y=prepare(X)
    if scratch:
        z=np.zeros((sectors,N,d,d),complex)
        z[0]=y
    for t in range(j+1):
        good=omega@y
        pred=np.sin((2*t+1)*theta)
        close(good, (J@V*pred)@adj(V)@X)
        close(np.linalg.norm(good)**2,np.mean(pred**2))
        c=np.cos((2*t+1)*theta)/np.sqrt(1-vals)
        bad=prepare((V*c)@adj(V)@X)
        close(y,omega[None,:,None]*(good-omega@bad)[:,None,:]+bad)
        if t==j: break
        y=reflect(y-2*omega[None,:,None]*good[:,None,:])
        if scratch:
            # Same scratch reused. Never discard residual failure amplitudes.
            a=z.transpose(0,2,1,3).reshape(sectors,d,-1).copy()
            sign(a)
            z=reflect(a.reshape(sectors,d,N,d).transpose(0,2,1,3))
    target=omega[None,:,None]*(J@X)[:,None,:]
    worst=op((y-target).reshape(-1,d))*np.sqrt(d)
    close(worst,np.sqrt(2-2*min(pred)))
    if scratch:
        close(np.linalg.norm(z),1.)
        z[0]-=y
        dev=op(z.reshape(-1,d))*np.sqrt(d)
        assert dev<=j*err+1.e-12
        print(f'Reused scratch, q={q}, N={N}, j={j}. Operator error {dev:.3e} <= {j*err:.3e}')
    else:
        print(f'{q:2}   {N:4}   {j:2}   {max(abs(d*vals-1)):.6f}    {min(pred**2):.6f}    {worst:.6f}')

if __name__=='__main__':
    print(' q   rho         k    l    frame bias  sign error')
    cases=[channel(q) for q in (2,3,4)]
    print(' q     N     j    rel frame   min success  max vector error')
    for omega,table,sectors,sign,err in cases:
        amplify(omega,table(256*len(omega)),sectors,sign,err)
    omega,table,sectors,sign,err=cases[1]
    amplify(omega,table(48),sectors,sign,err,True)
    print('Finite tables chosen for the check. Synthetic letters only.')
