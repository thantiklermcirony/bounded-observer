"""R336. Propagation from coherent returns. No metric or cycles at the reader."""
import numpy as np
from numpy.linalg import eigh, eigvalsh, norm
from meshes import complex_data, incidence

def apparatus(kind,n,seed):
    P,D,B,F,ef,t=complex_data(kind,n)
    nv=len(t)//2
    c=np.ones(len(B))
    m=np.ones(nv)
    q=np.ones(len(t))
    if seed:
        rng=np.random.default_rng(seed)
        c,m,q=[np.exp(rng.uniform(-.9,.9,len(x))) for x in (c,m,q)]
    if kind=='flipped' and not seed:
        u=np.zeros(nv)
        i,j=P[1:3]
        for _ in range(24):
            r=np.exp(u)
            rho=np.sqrt(r[t].prod(1)/r[t].sum(1))
            a=2*np.arctan(rho[:,None]/r[t])
            K=2*np.pi-np.bincount(t.ravel(),weights=a.ravel())
            c=(abs(F)@rho)/(r[i]+r[j])
            if norm(K)<1e-12:break
            u[1:]+=np.linalg.solve((B.T@(c[:,None]*B))[1:,1:],-K[1:])
            u-=u.mean()
        assert norm(K)<1e-12
        q=rho*r[t].sum(1)
        m=np.bincount(t.ravel(),weights=(r[t]*rho[:,None]).ravel())
    return (P,D,B,F,ef,t),c,m,q

def incidence_blocks(mesh,c,m,q,seed=100):
    _,_,B,F,ef,t=mesh
    X=np.sqrt(c[:,None]/m[None,:])*B
    Y=F/np.sqrt(c[:,None]*q[None,:])
    if seed is not None:
        rng=np.random.default_rng(seed)
        phases=lambda n:np.exp(2j*np.pi*rng.random(n))
        g=phases(len(B))[:,None]
        X=g*X*phases(len(m))
        Y=g*Y*phases(len(q))
    return X,Y

def matrix(X,Y):
    cols=np.column_stack((X,Y))
    n,e=cols.shape[1],len(X)
    return np.block([[np.zeros((n,n)),cols.conj().T],[cols,np.zeros((e,e))]])

def spectrum(X,Y):
    T=matrix(X,Y)
    assert norm(X.conj().T@Y)<1e-10
    lam,U=eigh(T)
    gap=abs(lam)>1e-9
    assert (~gap).sum()==4
    h=(abs(U[:,~gap])**2).sum(1)
    return lam,U,h

def measures(X,Y,h):
    n=X.shape[1]
    l=n+Y.shape[1]
    A=(abs(X)**2)*h[None,:n]
    B=(abs(Y)**2)*h[None,n:l]
    for aa,cols in [(A,X),(B,Y)]:
        both=np.sort(aa,axis=1)[:,-2:]
        assert np.allclose(both[:,0],both[:,1]) and np.min(both)>0
        assert np.all((abs(cols)>0).sum(1)==2)
    return h[l:],A.max(1),B.max(1)

def areas(t):
    a,b,c=t.T
    v=2*(a*b+b*c+c*a)-(a*a+b*b+c*c)
    assert min(v)>0
    return np.sqrt(v)/4

def predict(ef,p,A,B):
    """Only face lists, stationary edge weight and port-resolved onset data."""
    assert np.ptp(A*B)<1e-11
    L2=p*np.sqrt(B/A)
    return areas(L2[ef]).sum(),L2

def wavelength(mesh,c,m,q,theta):
    P,D=mesh[:2]
    def low(web,g,mass):
        W=incidence(web,theta).toarray()
        C=(np.sqrt(g)[:,None]*W)/np.sqrt(mass)
        return eigvalsh(C.conj().T@C)[0]
    return np.sqrt(low(D,1/c,q)/low(P,c,m))

def angular(B,F,ef,t,C,L2):
    # Project the real stationary sector on a uniform circle.
    w,Q=eigh(C)
    assert np.max(abs(w[:-2]))<1e-10 and w[-2]>.001
    z=Q[:,-2:]*np.sqrt(w[-2:])
    assert norm(F.T@z)<1e-11
    err=[]
    totals=np.zeros(len(t)//2)
    v=[]
    for f,edges in enumerate(ef):
        vec=F[edges,f,None]*z[edges]
        for k,e in enumerate(edges):
            u=vec[k-2]
            w=vec[k-1]
            obs=1-np.arccos(np.clip((w@u)/(norm(u)*norm(w)),-1,1))/np.pi
            i,j,h=L2[edges[[k-2,k-1,k]]]
            ref=np.arccos(np.clip((i+j-h)/(2*np.sqrt(i*j)),-1,1))/np.pi
            vertex=next(x for x in t[f] if B[e,x]==0)
            err.append(abs(obs-ref))
            totals[vertex]+=obs
            v.append(obs)
    assert max(err)<1e-10 and max(abs(totals-2))<1e-10
    return np.array(v)

def stationary(mesh,c,m,q,L2,seed):
    P,D,B,F,ef,t=mesh
    X,Y=incidence_blocks(mesh,c,m,q,None)
    lam,U,h=spectrum(X,Y)
    Z=U[len(B):,abs(lam)<1e-8]/np.sqrt(c)[:,None]
    C=Z@Z.T
    assert norm(np.diag(C)*np.sqrt(m.sum()/q.sum())-L2)<1e-11
    assert norm(F.T@C)<1e-11 and norm(B.T@(c[:,None]*C))<1e-11
    prob=angular(B,F,ef,t,C,L2)
    j=C@np.random.default_rng(seed).normal(size=len(C))
    assert min(abs(j))>1e-12
    edges=F.T*j
    assert np.max(abs(edges.sum(1)))<1e-10
    middles=np.zeros(len(m),dtype=int)
    for a,face in enumerate(t):
        for i in face:
            s=edges[a,ef[a]]
            mask=B[ef[a],i]!=0
            if np.prod(s[mask])>0:middles[i]+=1
    assert (middles==2).all()
    W=P[-1]
    # Explicit two period sums via harmonic winding dual matrix D[-1].
    assert norm(D[-1].T@j)>1e-10
    return prob,j

def case(kind,n,seed,show=False):
    mesh,c,m,q=apparatus(kind,n,seed)
    X,Y=incidence_blocks(mesh,c,m,q,seed+787)
    lam,U,h=spectrum(X,Y)
    p,A,B=measures(X,Y,h)
    assert abs(p.sum()-2)<1e-10
    ratio,L2=predict(mesh[4],p,A,B)
    prob,j=stationary(mesh,c,m,q,L2,seed)
    observed=[]
    for vec in ((1,0),(0,1),(1,.8),(.2,-1)):
        th=np.asarray(vec)*.04
        a=wavelength(mesh,c,m,q,th)
        b=wavelength(mesh,c,m,q,th/2)
        observed.append((4*b-a)/3)
    err=max(abs(z/ratio-1) for z in observed)
    assert err<1e-6,(ratio,observed,err)
    if show:
        print('%-8s %3d %4d    %.8f    %.8f    %.8f'%(kind,len(m),seed,ratio,min(observed),max(observed)))
    return ratio,err

def controls():
    mesh,c,m,q=apparatus('flipped',5,71)
    X,Y=incidence_blocks(mesh,c,m,q)
    lam,U,h=spectrum(X,Y)
    _,_,h2=spectrum(X,Y/3)
    assert max(abs(h2-h))<1e-10
    t=mesh[4]
    r,_=predict(t,*measures(X,Y,h))
    s,_=predict(t,*measures(X,Y/3,h2))
    assert abs(3*s-r)<1e-10
    assert abs(wavelength(mesh,c,m,9*q,np.array([.06,.02]))/wavelength(mesh,c,m,q,np.array([.06,.02]))-1/3)<1e-8
    print('Control. Identical stationary weights, face amplitudes divided by 3, predicted ratio %.8f -> %.8f.'%(r,s))
    # A single phase shift destroys corner cancellation while onsets stay fixed.
    Y1=Y.copy()
    a,b=np.nonzero(Y1)
    Y1[a[0],b[0]]*=1j
    assert np.allclose(abs(Y1),abs(Y)) and norm(X.conj().T@Y1)>.01
    print('Control. One phase change preserved all short-time strengths and broke two-step cancellation.')

def main():
    print('layout    sites seed    returns       slopes min    slopes max')
    assert abs(case('even',5,0,True)[0]-1/np.sqrt(6))<1e-10
    assert abs(case('refined',4,0,True)[0]-np.sqrt(3/50))<1e-10
    assert abs(case('flipped',5,0,True)[0]-1)<1e-10
    tests=[]
    for k in ('even','flipped','refined'):
        for seed in range(1,11):
            tests.append(case(k,4,seed,seed in (1,10)))
    print('30 further heterogeneous networks at four directions, extrapolated slope error < 1e-6.')
    print('All 33 share two middle marks per vertex per checked pulse. All face angles agree to < 1e-10.')
    controls()
    print('All data simulated. Slope checks use independently twisted vertex and face operators.')

if __name__=='__main__':
    main()
