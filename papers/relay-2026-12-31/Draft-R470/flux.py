"""Outward oriented cubical meshes projected to a sphere. Use full 8x8 eigenspaces."""
from matched import np,pi,node,walk,amp,linear
def charge(s,r,n,fun=walk):
    eig={}
    for v in np.ndindex((n+1,)*3):
        a=np.array(v)*2-n
        if max(abs(a))!=n:continue
        k=node(s)+a/np.linalg.norm(a)*r
        M=fun(*k)
        w,u=np.linalg.eig(M)
        j=np.argsort(abs(w-s*np.exp(1j*r)))
        assert abs(w[j[0]]-s*np.exp(1j*r))<np.sin(r)
        assert abs(w[j[1]]-s*np.exp(1j*r))>np.sin(r)
        eig[v]=u[:,j[0]]/np.linalg.norm(u[:,j[0]])
    total=0.
    maxface=0.
    for i in range(3):
        for side in (0,n):
            for j in range(n):
                for k in range(n):
                    ids=[(j,k),(j+1,k),(j+1,k+1),(j,k+1)]
                    if side==0:ids=ids[::-1]
                    uu=[eig[tuple(np.roll([side,x,y],i))] for x,y in ids]
                    w=np.prod([np.vdot(v,t) for v,t in zip(uu,uu[1:]+uu[:1])])
                    assert abs(w)>.75
                    total+=np.angle(w)
                    maxface=max(maxface,abs(np.angle(w)))
    return total/(2*pi), maxface
def perturbed(x,y,z):
    return noise@walk(x,y,z)
W=np.eye(8,dtype=complex)
W[[0,3]]=W[[3,0]]
noise=np.cos(.0027)*np.eye(8)+1j*np.sin(.0027)*W
assert np.linalg.norm(noise-np.eye(8),ord=2)<.003
if __name__=="__main__":
    for s in (1,-1):
        dim=8-np.linalg.matrix_rank(amp(*node(s))-s*np.eye(8),tol=1e-10)
        dim2=8-np.linalg.matrix_rank(walk(*node(s))-s*np.eye(8),tol=1e-10)
        print("sign %+d  eigenspace before %d  after %d"%(s,dim,dim2))
        assert dim2==2
        if s==1:assert dim>2
        for fn in (walk,perturbed):
            for n in (6,10):
                q,e=charge(s,.006,n,fn)
                assert abs(q-1)<1.e-8
                print("%s  %d faces   oriented phase %.8f   max face angle %.6f"%(fn.__name__,6*n*n,q,e))
