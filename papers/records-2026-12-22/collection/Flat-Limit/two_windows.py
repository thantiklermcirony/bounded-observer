"""Exact closure diagnostic for self-adjoint graph dynamics and known group sizes.
The time parameters are graph smoothing windows, not laboratory times.
"""
from cell_maps import *
def restore(R,h):
    w=np.sqrt(R.diagonal())
    C=R/w[:,None]/w
    a=h.copy()
    for _ in range(1000):
        f=a*(C@a)/(h*h)
        if abs(f-1).max()<1e-12:break
        a/=np.sqrt(f)
    est=C*(a/h)[:,None]*(a/h)
    assert abs(est-R).max()<1e-10
    return est
def compare(R,X,counts):
    h=np.sqrt(counts)
    S=restore(X.T@R@X,h)
    Y=lin(2*np.eye(len(R))-R,R@X,assume_a='pos')
    T=restore(X.T@Y,h)
    I=np.eye(len(h))
    A=np.linalg.inv(S)-I
    B=(np.linalg.inv(T)-I)/2
    defect=A-B
    ev=eigvalsh(defect)
    assert ev[0]>-1e-8 and abs(defect@h).max()<1e-7
    return (np.sum(ev>1e-7),np.trace(defect),np.linalg.norm(np.linalg.inv(I+2*A)-T)/np.linalg.norm(T))
def run2(folder,name,k,npc,sigma):
    f=folder/(name+'.csv')
    rows=f.read_text(encoding='utf8').splitlines()
    X=np.loadtxt(f,delimiter=',',skiprows=1,usecols=range(len(rows[0].split(','))-1))
    X=X[:,X.std(axis=0)>0]
    if npc:
        u,s,_=svd(X-X.mean(0),full_matrices=False)
        X=u[:,:npc]*s[:npc]
    labels=[s.rsplit(',',1)[-1] for s in rows[1:]]
    _,z,c=np.unique(labels,return_inverse=True,return_counts=True)
    P=np.eye(len(c))[z]/np.sqrt(c)
    W=compare(target(X,k,sigma),P,c)
    print(name,'groups',len(c),'rank, trace, relative second-window error %d %.8f %.8f'%W)
if __name__=='__main__':
    p=Path(sys.argv[1]);verify(p)
    P=np.array([[1,0],[1,0],[0,1],[0,1]])/np.sqrt(2)
    for weights in [(1,1),(1,2)]:
        L=np.zeros((4,4))
        for i,j,w in [(0,1,1),(2,3,1),(0,2,weights[0]),(1,3,weights[1])]:
            L[i,i]+=w;L[j,j]+=w;L[i,j]-=w;L[j,i]-=w
        R=np.linalg.inv(np.eye(4)+L)
        z=compare(R,P,[2,2])
        assert z[0]==(weights[0]!=weights[1])
        M=np.linalg.inv(P.T@R@P)-np.eye(2)
        assert M[0,1]<0 and abs(M.sum(axis=0)).max()<1e-12
        print('control',weights,'effective edge %.8f rank %d trace %.8f error %.8f'%(-M[0,1],*z))
    for ds in [('Olsson',15,20,1),('Moignard2015',10,0,1),('Paul',15,20,2)]:run2(p,*ds)
