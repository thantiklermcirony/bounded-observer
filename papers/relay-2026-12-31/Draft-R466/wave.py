"""R466. Compare one-tick predictions with the full twisted incidence matrix."""
import numpy as np
from scipy import sparse as sp
from scipy.sparse.linalg import expm_multiply

V=np.array([[1,0,0],[0,1,0],[0,0,-1],[8,-4,0],[-1,3,2]])
F=np.array([[[.6,.1],[.3,.8]],[[.15,0],[.7,.5]],[[.4,.3],[-.9,.14]],
            [[.05,.01],[.03,.02]],[[.25,.2],[-.06,-.08]]])
A=F.transpose(0,2,1)@F
d=2
def tensor(v=V,a=A):
    return np.einsum("ai,aj,abc->ibjc",v,v,a).reshape(6,6)

def prob(k,v=V,a=A,ports=False):
    z=4*np.sin(np.array(k)@v.T/2)**2
    m=np.einsum("...a,abc->...bc",z,a)
    lam,U=np.linalg.eigh(m)
    g=np.sqrt(np.maximum(0,lam))
    if ports:
        W=(U*np.sinc(g/np.pi)[...,None,:])@U.swapaxes(-1,-2)
        return z[...,None,None]*(W[...,None,:,:]@a@W[...,None,:,:])
    return (U*np.sin(g)[...,None,:]**2)@U.swapaxes(-1,-2)

def step(k,scale):
    n=4
    X=np.array(list(np.ndindex(n,n,n)))
    U=sp.eye(len(X),format="csr")
    rows=[]
    for v,b in zip(V,F*scale):
        Y=X+v
        Z=np.ravel_multi_index((Y%n).T,(n,n,n))
        phase=np.exp(1j*((Y//n)@(n*k)))
        rows.append(sp.kron(U-sp.diags(phase)@U[Z],b))
    C=sp.vstack(rows,format="csr")
    D=sp.bmat([[None,C.getH()],[C,None]],format="csr")
    f=np.zeros((D.shape[0],d),dtype=complex)
    f[:C.shape[1]]=np.kron(np.exp(1j*X@k)[:,None]/np.sqrt(len(X)),np.eye(d))
    y=expm_multiply(-1j*D,f)[C.shape[1]:].reshape(len(V),-1,d)
    return y.conj().transpose(0,2,1)@y,D.shape[0]

def run():
    rng=np.random.default_rng(4661)
    for s in [.4,1.,4.]:
        err=0.
        for k in [np.zeros(3),np.array([np.pi,0,0]),*rng.uniform(-np.pi,np.pi,(12,3))]:
            Y,size=step(k,s)
            err=max(err,abs(Y-prob(k,a=A*s*s,ports=True)).max(),
                    abs(Y.sum(0)-prob(k,a=A*s*s)).max())
        assert err < 2.e-12
        m=np.einsum("a,abc->bc",4*np.sin(np.pi*V[:,0]/2)**2,A*s*s)
        print("scale",s,"dimension",size,"frequency at pi",round(np.sqrt(np.linalg.norm(m,2)),5),
              "14 port and whole-edge comparisons below 2e-12")
        if s==4: assert np.linalg.norm(m,2)>np.pi**2
    print("Signed displacements, matrix-valued channels and multiple crossings checked.")

if __name__=="__main__":
    run()
