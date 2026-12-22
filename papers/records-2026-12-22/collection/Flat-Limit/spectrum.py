"""Check whether the unmodified intrinsic distance can be a squared Euclidean distance."""
from cell_maps import *
def test(folder,name,k,npc,sigma):
    print(name)
    f=folder/(name+'.csv')
    nfeat=len(f.read_text(encoding='utf8').splitlines()[0].split(','))-1
    X=np.loadtxt(f,delimiter=',',skiprows=1,usecols=range(nfeat))
    X=X[:,X.std(axis=0)>0]
    if npc:
        u,s,_=svd(X-X.mean(0),full_matrices=False)
        X=u[:,:npc]*s[:npc]
    R=target(X,k,sigma)
    D=dist(R)
    print('test of squared Euclidean interpretation')
    b=D.mean(axis=1)
    G=-.5*(D-b[:,None]-b[None,:]+b.mean())
    vals=eigvalsh(G,overwrite_a=True)
    print('centred first-power kernel min, second min, negative and positive counts','%.7g %.7g'%(vals[0],vals[1]),sum(vals<-1e-8),sum(vals>1e-8))
    # find small obstructions within first 256, eliminate smallest components
    for hyp in [False,True]:
        ids=np.arange(min(len(X),256))
        def defect(i):
            v=D[np.ix_(i,i)]
            h=np.eye(len(i))-1/len(i)
            if hyp:
                e,U=np.linalg.eigh(np.cosh(v))
                return e[-2],np.sqrt(U[:,-2]**2+U[:,-1]**2)
            e,U=np.linalg.eigh(-.5*h@(v*v)@h)
            return -e[0],abs(U[:,0])
        while len(ids)>3:
            e,w=defect(ids)
            for i in np.argsort(w):
                alt=np.delete(ids,i)
                if defect(alt)[0]>1e-6:
                    ids=alt
                    break
            else:break
        print('cosh' if hyp else 'flat','greedy witness',len(ids),'margin %.7g'%defect(ids)[0],'rows',*ids)
        if len(ids)==4:print('four min error %.8g'%solve(D[np.ix_(ids,ids)])[0])
if __name__=='__main__':
    p=Path(sys.argv[1]);verify(p)
    for ds in [('Olsson',15,20,1),('Moignard2015',10,0,1),('Paul',15,20,2)]:test(p,*ds)
