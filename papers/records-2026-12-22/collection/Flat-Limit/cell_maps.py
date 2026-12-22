"""Rebuild distance targets from three Meta PoincareMaps numerical tables."""
import numpy as np
import sys,hashlib
from pathlib import Path
from scipy.spatial.distance import cdist
from scipy.linalg import solve as lin, svd, eigvalsh
from scipy.sparse.csgraph import connected_components, laplacian
from four import report,solve,sample,hyper,idx
def verify(folder):
    for line in Path(__file__).with_name('inputs.txt').read_text().splitlines():
        h,f=line.split('  ')
        if f.endswith('.csv'):assert hashlib.sha256((folder/f).read_bytes()).hexdigest()==h
def target(X,k,sigma):
    # Union of directed k-nearest-neighbour sets, exact ties by column order.
    D=cdist(X,X)
    n=len(D)
    D[np.diag_indices(n)]=np.inf
    nearest=np.argsort(D,axis=1,kind="stable")[:,:k+1]
    ties=np.sum(D[np.arange(n),nearest[:,k-1]]==D[np.arange(n),nearest[:,k]])
    mask=np.zeros_like(D,dtype=bool)
    mask[np.arange(n)[:,None],nearest[:,:k]]=True
    A=np.where(mask|mask.T,D,0)
    del mask
    num,lab=connected_components(A,directed=False)
    print('components and tied cutoffs',num,ties)
    while num>1:
        i,j=np.flatnonzero(lab==0),np.flatnonzero(lab!=0)
        Z=D[np.ix_(i,j)]
        u,v=np.nonzero(Z==Z.min())
        assert Z.min()>0
        A[i[u],j[v]]=A[j[v],i[u]]=Z.min()
        num2,lab=connected_components(A,directed=False)
        assert num2<num
        num=num2
    del D
    S=np.exp(-A/(sigma*X.shape[1]))
    S[A==0]=0
    del A
    L=laplacian(S,normed=False);del S
    L[np.diag_indices(n)]+=1
    R=lin(L,np.eye(n),assume_a='pos',overwrite_a=True)
    assert abs(R.sum(1)-1).max()<1e-8 and R.min()>0
    return (R+R.T)*.5
def dist(R):
    w=np.sqrt(R.diagonal())
    d=-.5*np.log(R/(w[:,None]*w[None,:]))
    np.fill_diagonal(d,0)
    return d
def describe(name,P,Q):
    # Symmetric loss with log clamp at the source code's 1e-20.
    loss1=loss2=0.
    for j in range(0,len(P),128):
        p,q=P[j:j+128],Q[j:j+128]
        lograt=np.log(p.clip(min=1e-20))-np.log(q.clip(min=1e-20))
        loss1+=np.sum(p*lograt)
        loss2+=np.sum((p-q)*lograt)
    print(name,'forward, symmetric KL, worst column imbalance','%.8f %.8f %.8f'%(loss1/len(P),loss2/len(P),abs(Q.sum(axis=0)-1).max()))
    return loss1/len(P),loss2/len(P)
def norm(K,a):
    Q=K*a[None,:]
    Q/=Q.sum(axis=1,keepdims=True)
    return Q
def run(folder,name,k,npc,sigma=1):
    print(name)
    f=folder/(name+'.csv')
    nfeat=len(f.read_text(encoding='utf8').splitlines()[0].split(','))-1
    X=np.loadtxt(f,delimiter=',',skiprows=1,usecols=range(nfeat))
    X=X[:,X.std(axis=0)>0]
    if npc:
        u,s,_=svd(X-X.mean(0),full_matrices=False)
        X=u[:,:npc]*s[:npc]
    z=np.loadtxt(next(folder.glob(name+'_MFI*.csv')),delimiter=',')
    n=len(X)
    assert z.shape==(n,2)
    print('N, features, k, max norm',n,X.shape[1],k,'%.6f'%np.linalg.norm(z,axis=1).max())
    R=target(X,k,sigma)
    r=R.diagonal().copy()
    print('diagonal min max ratio %.7f %.7f %.7f'%(r.min(),r.max(),r.max()/r.min()))
    V=hyper(z);K=np.exp(-2*V)
    old=describe('saved coordinates',R,norm(K,np.ones(n)))
    describe('direct diagonal bias',R,norm(K,np.sqrt(r)))
    a=np.ones(n)
    for i in range(1000):
        row=a*(K@a)
        if abs(row-1).max()<1e-11:break
        a/=np.sqrt(row)
    assert i<999
    new=describe('balanced optimum',R,norm(K,a))
    predicted=np.log(a*a*K.sum(axis=1)).mean()
    print('predicted absolute change, observed, relative symmetric reduction (percent) %.12f %.12f %.6f'%(predicted,old[0]-new[0],100*(1-new[1]/old[1])))
    assert abs(predicted-(old[0]-new[0]))<1e-10
    if name=='Paul':
        plan=Path(__file__).with_name('before.txt').read_text().splitlines()[1]
        assert abs(float(plan.split()[-1])-predicted)<1e-10
    del K
    D=dist(R)
    assert np.max(abs(norm(np.exp(-2*D),np.sqrt(r))-R))<1e-10
    print('reconstructed weighted intrinsic kernel passes at 1e-10')
    del R
    rng=np.random.default_rng(241221)
    inds=np.array([rng.choice(n,4,replace=False) for _ in range(10000)])
    for label,mat in [('input',cdist(X,X)),('affinity',D),('output',V)]:
        q=sample(mat,inds)
        er=solve(q)
        report(label,er)
        if label!='input':
            j=er.argmax()
            print('sample high, row indices zero-based',*inds[j], 'six distances',' '.join('%.6g'%x for x in q[j][idx]))
    del V
    # Exact embedding requires PSD for classical Gram and <=1 positive cosh eigenvalue.
    nsub=min(n,256)
    T=D[:nsub,:nsub]
    H=np.eye(nsub)-1/nsub
    for typ,mat in [('centred Euclidean',-.5*(H@(T*T)@H)),('cosh at decoder scale',np.cosh(T))]:
        ev=eigvalsh(mat)
        print(typ,'principal size',nsub,'pos, neg, min, second highest',sum(ev>1e-7),sum(ev<-1e-7),'%.7f %.7f'%(ev[0],ev[-2]))
    print()
if __name__=='__main__':
    folder=Path(sys.argv[1])
    verify(folder)
    run(folder,'Olsson',15,20)
    run(folder,'Moignard2015',10,0)
    run(folder,'Paul',15,20,2)
