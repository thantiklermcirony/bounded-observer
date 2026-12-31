"""Finite path histories. Python 3.11 + NumPy. Columns are the observations."""
import numpy as np

def real_gram(a,b):
    v=np.column_stack((a,b[:,1:]))
    return (v.conj().T@v).real

def family(G,tol=1e-9):
    G=np.asarray(G,float)
    n=len(G)
    if n<3 or n%2!=1 or G.shape!=(n,n) or not np.isfinite(G).all():
        raise ValueError("Expected an odd square matrix on h,a1,...,aM,b1,...,bM")
    if np.max(abs(np.diag(G)-1))>tol or np.max(abs(G-G.T))>tol:
        raise ValueError("Not a real unit-vector table")
    m=n//2
    ix=list(range(m+1))
    iy=[0]+list(range(m+1,n))
    for idx in [ix,iy]:
        k=G[np.ix_(idx,idx)]
        if np.max(abs(k[:-1,:-1]-k[1:,1:]))>tol:
            raise ValueError("Within-family lag mismatch")
    e,v=np.linalg.eigh((G+G.T)/2)
    if e[0]<-tol: raise ValueError("Negative Gram direction")
    x=np.sqrt(e[e>tol])[:,None]*v[:,e>tol].T
    return x[:,ix],x[:,iy]

def basis(x):
    a,s,_=np.linalg.svd(x,full_matrices=True)
    r=int(np.sum(s>1e-8))
    return a[:,:r],a[:,r:]

def extend_shift(x):
    a,b=x[:,:-1],x[:,1:]
    if np.linalg.norm(a.T@a-b.T@b)>2e-7:raise ValueError("Invalid shift")
    _,p=basis(a)
    _,q=basis(b)
    r=b@np.linalg.pinv(a,rcond=1e-8)+q@p.T
    assert np.linalg.norm(r@a-b)<2e-7
    assert np.linalg.norm(r.T@r-np.eye(len(r)))<2e-7
    return r

def realise(a,b):
    assert np.linalg.norm(a[:,0]-b[:,0])<1e-7
    z=np.zeros((len(a),len(a)))
    i=np.eye(len(a))
    u=np.block([[extend_shift(b),z],[z,extend_shift(a)]])
    s=np.block([[z,i],[i,z]])
    x=np.r_[np.zeros(len(a)),a[:,0]]
    left=[];right=[]
    y=s@x
    for _ in range(a.shape[1]):
        left.append(s@x)
        right.append(y)
        x=u@x
        y=u@y
    assert np.linalg.norm(np.array(left).T[:len(a)]-a)<1e-6
    assert np.linalg.norm(np.array(right).T[:len(a)]-b)<1e-6
    return np.linalg.norm(np.array(left)-right,axis=1)**2/4

def residual(x):
    _,n=basis(x[:,:-1])
    return np.linalg.norm(n.T@x[:,-1])

def unique(a,b,k):
    m=a.shape[1]-1
    if k<=m:return True
    ra=residual(a)>1e-7
    rb=residual(b)>1e-7
    if ra and rb:return False
    if not (ra or rb):return True
    if rb: a,b=b,a
    if k>2*m:return False
    y=np.linalg.matrix_power(extend_shift(b),k)@b[:,0]
    _,n=basis(a[:,k-m:])
    return np.linalg.norm(n.T@y)<1e-7

def qr(n,rng):
    a=rng.normal(size=(n,n))+1j*rng.normal(size=(n,n))
    return np.linalg.qr(a)[0]

def sample(n,m,rng):
    u,s=qr(n,rng),qr(n,rng)
    x=qr(n,rng)[:,0]
    y=s@x
    a=[];b=[]
    for _ in range(m+1):
        a.append(s@x);b.append(y)
        x=u@x;y=u@y
    return np.array(a).T,np.array(b).T

def main():
    rng=np.random.default_rng(5453)
    for n in range(1,8):
        for m in range(1,9):
            x,y=sample(n,m,rng)
            g=real_gram(x,y)
            a,b=family(g,tol=1e-11)
            assert np.linalg.norm(real_gram(a,b)-g)<1e-8
            z=realise(a,b)
            assert np.max(abs(z-np.linalg.norm(x-y,axis=0)**2/4))<1e-6
    print("56 complex histories realized again with a single real step and exchange")
    for t in [0.,.1,.25,.5,.9,1.]:
        for m in range(1,11):
            x=np.sqrt(t)*np.eye(m+2)[:,1:]
            x[0]=np.sqrt(1-t)
            r=residual(x)
            h=basis(x[:,:-1])[0]
            mu=x[:,1:]@np.linalg.pinv(x[:,:-1])@x[:,-1]
            assert abs(r*r-t*(1+m*(1-t))/(1+(m-1)*(1-t)))<2e-9
            v=basis(x)[1][:,0]
            u=extend_shift(np.column_stack((x,mu+r*v)))
            for frac in [0,.2,.7,1]:
                s=np.eye(m+2)+(np.exp(2j*np.arcsin(np.sqrt(frac)))-1)*np.outer(v,v)
                probs=[np.linalg.norm((s@np.linalg.matrix_power(u,k)-np.linalg.matrix_power(u,k)@s)@x[:,0])**2/4 for k in range(m+2)]
                assert max(probs[:-1])<1e-16 and abs(probs[-1]-r*r*frac)<1e-8
            if m==3:print("M=3 t=%.2f quiet interval [0,%.8f]"%(t,r*r))
    print("240 quiet continuations in M+2 dimensions")
    h=np.eye(4)
    a=h[:,:3];b=h[:,[0,1,0]]
    assert [unique(a,b,k) for k in [3,4,5]]==[True,False,False]
    for sign in [1,-1]:
        z=realise(np.column_stack((a,h[:,3],sign*h[:,0])),h[:,[0,1,0,1,0]])
        print("Fixed third and ambiguous fourth",np.round(z,4).tolist())
    for m in range(2,7):
        # A free family can vary the new lag without breaking old comparisons.
        # Here the other list cycles from index 0 through m-1.
        e=np.eye(2*m+3)
        a=e[:,:m+1]
        b=e[:,[j%m for j in range(m+1)]]
        for k in range(m+1,2*m+3):
            assert unique(a,b,k)==(k<2*m)
    for bad in [np.array([[1.,1.,1.],[1.,1.,-1.],[1.,-1.,1.]]),np.eye(5)+np.diag([.2,0,0,0],1)+np.diag([.2,0,0,0],-1)]:
        try:family(bad)
        except ValueError:continue
        raise AssertionError("infeasible table passed")
    print("Two inconsistent tables correctly rejected")
if __name__=="__main__":
    main()
