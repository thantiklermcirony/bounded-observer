"""Tests beyond fixed curvature. Only the prepared affinity enters the spectral calculations."""
from cell_maps import *
from scipy.linalg import eigh,ldl
def evidence(folder,name,k,npc,sigma):
    print(name)
    f=folder/(name+'.csv')
    nfeat=len(f.read_text(encoding='utf8').splitlines()[0].split(','))-1
    X=np.loadtxt(f,delimiter=',',skiprows=1,usecols=range(nfeat))
    X=X[:,X.std(axis=0)>0]
    if npc:
        u,s,_=svd(X-X.mean(0),full_matrices=False)
        X=u[:,:npc]*s[:npc]
    R=target(X,k,sigma)
    n=len(X)
    logR=np.log(R)
    mu=logR.mean(axis=1)
    b=mu-.5*mu.mean()
    C=logR-b[:,None]-b[None,:]
    ev,U=eigh(C,driver="evd")
    neg=ev<-1e-7
    nz=abs(ev)>1e-7
    assert sum(~nz)==1
    print('log kernel inertia neg zero pos',sum(neg),sum(~nz),sum(ev>1e-7))
    print('least eigenvalue; least magnitude excluding null %.9g %.9g'%(ev.min(),abs(ev[nz]).min()))
    # Independent inertia check in a different basis e_i - e_n.
    W=logR[:-1,:-1]-logR[-1,:-1]-logR[:-1,-1:]+logR[-1,-1]
    L,B,perm=ldl(W,lower=True,overwrite_a=True,check_finite=True)
    from scipy.linalg import eigvalsh_tridiagonal
    vals=eigvalsh_tridiagonal(B.diagonal(),B.diagonal(1))
    assert sum(vals<0)==sum(neg) and min(abs(vals))>1e-9
    print('LDL agrees on differences',sum(vals<0))
    del W,L,B
    # Integer weights, centred exactly, with a large negative quadratic form.
    w=np.rint(U[:,0]*1e6).astype(np.int64)
    w[abs(w).argmax()]-=w.sum()
    assert sum(w)==0
    v=w/np.sum(abs(w))
    lower=-v@logR@v
    assert lower>1e-5
    print('integer witness worst log-entry lower bound %.9g; multiplicative factor %.8f'%(lower,np.exp(lower)))
    print('unrestricted logit reconstruction max discrepancy check')
    predicted=(U*ev.clip(min=0))@U.T
    predicted+=(U[:,neg]*ev[neg])@U[:,neg].T
    predicted+=b[None,:]
    predicted-=np.logaddexp.reduce(predicted,axis=1)[:,None]
    assert abs(predicted-logR).max()<1e-8
    print('complete signed dot-product model passes at 1e-8')
    # Project to positive spectrum only and see which question that answers.
    flat=(U*ev.clip(min=0))@U.T
    print('min centred log relative Frobenius error of any PSD kernel %.7f'%(np.linalg.norm(ev[neg])/np.linalg.norm(ev)))
    describe('positive projection, same column bias',R,norm(np.exp(flat-flat.max(axis=1)[:,None]),np.exp(b)))
if __name__=='__main__':
    p=Path(sys.argv[1]);verify(p)
    for ds in [('Olsson',15,20,1),('Moignard2015',10,0,1),('Paul',15,20,2)]:evidence(p,*ds)
