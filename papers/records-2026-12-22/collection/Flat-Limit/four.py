"""Sharp scale-free uniform Euclidean distance error for four-point metrics."""
import numpy as np
from itertools import combinations
from scipy.spatial.distance import cdist
Z=np.vstack((np.eye(3),-np.ones(3)))
idx=np.triu_indices(4,1)
edges=list(zip(*idx))
def gram(d2):
    return -.5*(Z.T@d2@Z)
def table(points):
    return cdist(points,points)
def sample(matrix,quads):
    return matrix[quads[:,:,None],quads[:,None,:]]
def solve(D,detail=False):
    D=np.asarray(D,dtype=float)
    if D.ndim==2:D=D[None]
    assert D.shape[1:]==(4,4) and np.isfinite(D).all() and D.min()>=0
    assert np.allclose(D,D.transpose(0,2,1)) and np.allclose(D.diagonal(axis1=1,axis2=2),0)
    U=D.max(axis=(1,2),keepdims=True)
    T=D/np.where(U>0,U,1)
    for j in range(4):assert (T-T[:,:,j,None]-T[:,None,j,:]).max()<2e-8
    G=gram(T*T)
    val,vec=np.linalg.eigh(G)
    res=np.zeros(len(D))
    q=np.flatnonzero(val[:,0]<-1e-10)
    if detail:
        outD=D.copy()
        witnesses=np.zeros((len(T),4))
    if len(q):
        W=vec[q,:,0]@Z.T
        cross=(W[:,:,None]*W[:,None,:])<0
        B=gram(T[q]**2*cross)
        # The first positive root of det(G + h B) makes the form PSD.
        E=np.linalg.eigvals(np.linalg.solve(-G[q],B))
        modes=np.where(abs(E.imag)<1e-6*np.maximum(1,abs(E.real)),E.real,-np.inf)
        e=modes.max(axis=1)
        assert np.all(e>0)
        h=1/e
        e1=np.sqrt(1+h)
        eps=h/(1+e1)**2
        fitted=T[q]*(1+np.where(cross,1.,-1.)*eps[:,None,None])
        check,basis=np.linalg.eigh(gram(fitted**2))
        assert np.max(abs(check[:,0]))<1e-7
        assert np.min(check[:,0])>-1e-7
        c=basis[:,:,0]@Z.T
        products=c[:,:,None]*c[:,None,:]
        wa=products*T[q]**2
        rat=wa.clip(min=0).sum((1,2))/(-wa.clip(max=0).sum((1,2)))
        assert abs(rat-(1+h)).max()<1e-6
        res[q]=eps
        if detail:
            outD[q]=fitted*U[q]
            witnesses[q]=c/abs(c).sum(axis=1,keepdims=True)*2
    if detail:return res,outD,witnesses
    return res

def hyper(p):
    delta=table(p)
    w=1-np.sum(p*p,axis=1)
    assert w.min()>0
    return 2*np.arcsinh(delta/np.sqrt(w[:,None]*w[None,:]))

def report(name,v):
    print(name,len(v),'nonflat',int(np.sum(v>1e-7)),'percentiles 5,50,95,max (%)',
          ' '.join('%.6f'%x for x in np.percentile(v*100,[5,50,95,100])),
          'above 1%,5%',int(np.sum(v>.01)),int(np.sum(v>.05)))

if __name__=="__main__":
    import math
    print('Three equal spokes separated by 120 degrees. R, edge, minimum percentage error')
    for R in [.01,.1,.3,.5,1,2,5,10]:
        edge=2*math.asinh(math.sqrt(.75)*math.sinh(R))
        t=np.array([[0,R,R,R],[R,0,edge,edge],[R,edge,0,edge],[R,edge,edge,0]])
        exact=(edge-math.sqrt(3)*R)/(edge+math.sqrt(3)*R)
        assert abs(solve(t)[0]-exact)<1e-8
        print(R,'%.8f %.7f'%(edge,100*exact))
    one=np.ones((4,4))-np.eye(4)
    star=one.copy();star[1:,1:]*=2
    loop=one.copy();loop[0,2]=loop[2,0]=loop[1,3]=loop[3,1]=2
    for n,m,c in [('regular',one,1),('tree',star,2/math.sqrt(3)),('cycle',loop,math.sqrt(2))]:
        err=solve(m)[0]
        print(n,'%.8f'%err)
        assert abs(err-(c-1)/(c+1))<1e-10
    for k in [.0,.1,1.0]:
        l=1.
        half=math.acosh(math.cosh(k*l)**2)/2/k if k else l/math.sqrt(2)
        mid=math.acosh(math.cosh(k*l)/math.cosh(k*half))/k if k else half
        m=[[0,1,2*half,half],[1,0,1,mid],[2*half,1,0,half],[half,mid,half,0]]
        print('right tri k, half, median, min error %.2f %.8f %.8f %.8f'%(k,half,mid,solve(m)[0]))
    rng=np.random.default_rng(20261221)
    for dim in [2,3,6]:
        assert max(solve(np.array([table(rng.normal(size=(4,dim))) for _ in range(100)])))==0
    x=rng.uniform(.01,3,(2500,4,4));x=x+x.transpose(0,2,1)
    x[:,range(4),range(4)]=0
    for i in range(4):x=np.minimum(x,x[:,i,None,:]+x[:,:,i,None])
    result=solve(x)
    print('random metrics checked',len(x),'nonflat',sum(result>1e-7))
