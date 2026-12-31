"""Finite groups, full record overlap, reflected alias and the three-phase clock."""
from tables import np,four,three,coeff,gates,pi
def wrap(F,d,dims,mapto):
    pts=list(np.ndindex(*dims))
    T=np.zeros((len(pts),d,len(pts),d),complex)
    for j,q in enumerate(pts):
        for n,u in F.items():
            k=tuple((np.array(q)+mapto(n))%np.array(dims))
            T[pts.index(k),:,j,:]+=u
    return T.reshape(d*len(pts),d*len(pts))
def score(A,B,d):
    return abs(np.trace(A[:,:d].conj().T@B[:,:d])/d)**2
def check():
    for fun,dim,l,dims,m in [(three,3,1,(3,2),lambda n:np.array([n[0]+2*n[1],n[2]])),
                     (four,4,2,(3,3,3),np.array)]:
        F=coeff(fun,dim,5)
        T=wrap(F,dim,dims,m)
        n=len(T)
        assert np.linalg.norm(T.conj().T@T-np.eye(n))<1e-12
        assert abs(score(T,T,l)-1)<1e-12
        B=wrap(coeff(lambda x,y,z:fun(x,y,0),dim,5),dim,dims,m)
        s=score(T,B,l)
        assert s<.98
        print("states",dim,"room dimension",n,"local source return 1.0 frozen-axis score %.8f"%s)
        if dim==3:continue
        for j in range(3):
            def flip(*xyz):
                args=list(xyz);args[j]*=-1
                return fun(*args)
            H=coeff(flip,dim,5)
            small=list(dims);small[j]=2
            assert np.linalg.norm(wrap(H,dim,small,m)-wrap(F,dim,small,m))<1e-12
            print("axis",j,"side two reflected law identical, side three score %.8f"%score(T,wrap(H,dim,dims,m),l))
        auto=np.zeros((3*n,3*n),complex)
        for j in range(3):
            G=coeff(lambda *k:gates(*k)[j],4,5)
            a=(j+1)%3
            auto[n*a:n*(a+1),n*j:n*(j+1)]=wrap(G,4,dims,m)
        assert np.linalg.norm(auto.conj().T@auto-np.eye(3*n))<1e-12
        assert np.linalg.norm(np.linalg.matrix_power(auto,3)[:,:n]-np.vstack([T,np.zeros((2*n,n))]))<1e-12
        print("clocked dimension",3*n,"unconditional third power restores clock and implements full table")
if __name__=="__main__":check()
