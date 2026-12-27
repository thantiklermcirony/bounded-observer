"""R265. Exact path geometry via direct two-body evolution with unresolved labels."""
import numpy as np

def coin(c):
    s=np.sqrt(1-c*c)
    return np.array([[c,s],[s,-c]])

def unitary(rng,d):
    z=rng.normal(size=(d,d))+1j*rng.normal(size=(d,d))
    q,r=np.linalg.qr(z)
    return q*(np.diag(r)/abs(np.diag(r)))

def sample_links(rng,d):
    cache={}
    def U(t,x,i):
        if (t,x,i) not in cache:
            cache[t,x,i]=unitary(rng,d)
        return cache[t,x,i]
    return U

def links_to_gate(c,d,U):
    def step(t,x):
        blocks=np.stack([U(t,x,i) for i in (0,1)])
        return np.einsum("ij,iab->iajb",coin(c),blocks).reshape(2*d,2*d)
    return step

def pair(a,b,da,db,alpha,beta):
    return np.kron(np.kron((coin(a)@alpha)[:,None],np.eye(da)),
                   np.kron((coin(b)@beta)[:,None],np.eye(db)))

def walk(A,B,da,db,x,y,T,N=None,launch=None):
    # Evolution on integer sites, or modulo N. Retain *all* source columns.
    m=4*da*db
    if launch is None:launch=np.eye(m,dtype=complex)
    n=launch.shape[1]
    w={(x,y):launch}
    tags={}
    zero=lambda: np.zeros((m,n),complex)
    for t in range(T):
        u={}
        for (i,j),inp in w.items():
            v=(np.kron(A(t,i),B(t,j))@inp).reshape(2,da,2,db,n)
            for r,di in enumerate((1,-1)):
                for s,dj in enumerate((1,-1)):
                    p,q=i+di,j+dj
                    if N is not None:p,q=p%N,q%N
                    h=v[r,:,s]
                    if p==q:
                        assert r!=s
                        key=(t+1,p,r)
                        assert key not in tags
                        tags[key]=h.reshape(da*db,n).copy()
                    else:
                        if (p,q) not in u:u[p,q]=zero()
                        u[p,q].reshape(2,da,2,db,n)[r,:,s]+=h
        w=u
    total=sum(x.conj().T@x for x in list(w.values())+list(tags.values()))
    assert np.max(abs(total-launch.conj().T@launch))<2e-11
    return tags

def average(H):
    return np.sum(abs(H)**2)/H.shape[1]

def delta(U,x):
    return average(U(1,x+1,1)@U(0,x,0)-U(1,x-1,0)@U(0,x,1))

def dark(a,b,da,db):
    return pair(a,b,da,db,np.array([a,-np.sqrt(1-a*a)]),np.array([np.sqrt(1-b*b),b]))

def local_tests():
    rng=np.random.default_rng(265)
    tests=0
    for da,db in ((1,1),(2,2),(3,2),(4,1)):
        for _ in range(8):
            a,b=rng.uniform(.13,.97,2)
            U=sample_links(rng,da)
            V=sample_links(rng,db)
            A=links_to_gate(a,da,U)
            B=links_to_gate(b,db,V)
            h=walk(A,B,da,db,0,4,3,launch=dark(a,b,da,db))
            p,q=[average(h[3,x,0]) for x in (1,3)]
            assert abs(p-a*a*(1-a*a)**2*b**6*delta(U,0))<1e-13
            assert abs(q-b*b*(1-b*b)**2*a**6*delta(V,4))<1e-13
            # Before tick three even a joint input cannot tell these gates apart by tags.
            RefA=links_to_gate(a,da,lambda *args:np.eye(da))
            RefB=links_to_gate(b,db,lambda *args:np.eye(db))
            for L in (1,2):
                hits=walk(A,B,da,db,0,2*L,2)
                ref=walk(RefA,RefB,da,db,0,2*L,2)
                for k,H in hits.items():
                    F=ref[k]
                    assert np.max(abs(H.conj().T@H-F.conj().T@F))<1e-13
            tests+=1
    print(tests,"random pairs passed both dark outputs and all earlier source-effect comparisons.")
    c=np.sqrt(2/3)
    X=np.array([[0,1],[1,0]],complex)
    Z=np.diag([1.,-1.])
    for left in (np.eye(2),Z):
        U=lambda t,x,i: X if i==0 else left
        V=lambda *args:np.eye(1)
        A=links_to_gate(c,2,U)
        B=links_to_gate(c,1,V)
        h=walk(A,B,2,1,0,4,3,launch=dark(c,c,2,1))
        p=average(h[3,1,0])
        assert abs(p-16/729*delta(U,0))<1e-13
        print("First species squared mismatch %.5f   third tick %.10f"%(delta(U,0),p))
    # Direction-only calibration via a bright port.
    for da,db in ((2,3),(3,2)):
        U,V=sample_links(rng,da),sample_links(rng,db)
        A=links_to_gate(.5,da,U)
        B=links_to_gate(.8,db,V)
        z=pair(.5,.8,da,db,np.array([1.,0]),np.array([0.,1.]))
        assert abs(average(walk(A,B,da,db,0,2,1,launch=z)[1,1,0])-1)<1e-13
        W=unitary(rng,2*da)
        bad=average(walk(lambda t,x:W,B,da,db,0,2,1,launch=z)[1,1,0])
        assert bad<.95
        print("Bright calibration, reference 1.000000   unrestricted gate %.6f"%bad)
    # Unknown frames on the line with arbitrary full-rank probes.
    for da,db in ((2,1),(2,2)):
        def pure(d):
            F=sample_links(rng,d)
            return lambda t,x,i:F(t+1,x+1-2*i,0)@F(t,x,0).conj().T
        A=links_to_gate(.53,da,pure(da))
        B=links_to_gate(.79,db,pure(db))
        ref=walk(links_to_gate(.53,da,lambda *args:np.eye(da)),
                 links_to_gate(.79,db,lambda *args:np.eye(db)),da,db,-3,3,10)
        h=walk(A,B,da,db,-3,3,10)
        for k,H in h.items():
            assert np.max(abs(H.conj().T@H-ref[k].conj().T@ref[k]))<1e-12
    print("Varying pure frames reproduced every site and time effect through tick ten.")

if __name__=='__main__':
    local_tests()
