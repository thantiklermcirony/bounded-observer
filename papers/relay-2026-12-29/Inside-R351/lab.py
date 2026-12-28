"""Independent wave propagation on the actual incidence graph. NumPy + SciPy."""
import os
for k in ('OPENBLAS_NUM_THREADS','OMP_NUM_THREADS','MKL_NUM_THREADS'):os.environ[k]='1'
import numpy as np
from scipy import sparse
from scipy.sparse.linalg import expm_multiply
from web import generate,node,classes,N
if not __debug__:raise RuntimeError("Enable assertions.")

def build(e,f,g,defect=False,weighted=False):
    adj=generate(e,f,g)
    if defect:
        adj[0].remove(120);adj[120].remove(0)
    edges=sorted((i,j) for i,row in enumerate(adj) for j in row if i<j)
    # Reproducible positive changes, different for every layer transition.
    weights=1+0.11*np.sin(np.arange(18)*7.23) if weighted else np.ones(18)
    k=np.zeros((17,17))
    for j,c in enumerate(weights[1:-1]):
        k[j:j+2,j:j+2]+=c*np.array([[10,-4],[-4,10]])
    k[0,0]+=10*weights[0];k[-1,-1]+=10*weights[-1]
    arr=np.array(edges)
    layer=arr//120
    d=layer[:,1].copy()
    d[(layer[:,0]==16)]=17
    w=np.repeat(np.sqrt(weights[d]),2)*np.tile([1,-1],len(edges))
    b=sparse.coo_matrix((w,(np.repeat(np.arange(len(edges)),2),arr.ravel())),shape=(len(edges),N)).tocsr()
    # Sites then edges. Physical edge vector is -i times real coordinates.
    skew=sparse.bmat([[None,-b.T],[b,None]],format="csr")
    inp=N+edges.index((node(0,e,0,0),node(0,e,1,0)))
    return skew,inp,k,weights[0]

def test(s,defect=False,weighted=False,t=21.5):
    e,f,g=s
    z=classes(*s)
    C,i,K,r=build(*s,defect=defect,weighted=weighted)
    x=np.zeros(C.shape[0]);x[i]=1
    y=expm_multiply(C*t,x,traceA=0)
    assert abs(y@y-1)<1e-10
    Y=y[N-120:N].reshape(3,10,4)
    u=np.zeros_like(Y);u[z,e]=np.array([1,1,-1,-1])/2
    w,M=np.linalg.eigh(K)
    expected=-np.sqrt(r)*(M[-1]*M[0]@(np.sin(t*np.sqrt(w))/np.sqrt(w)))*u
    p=np.sum(Y**2,axis=(1,2))
    if defect:
        assert p[0]>1e-10
        print("Missing (0,120), star | output probabilities P,S,T",*(f"{q:.9f}" for q in p))
    else:
        assert np.linalg.norm(Y-expected)<1e-10
        print("PST"[z],"varied" if weighted else "uniform","| correct output probability",f"{p[z]:.9f}")
    return C,i,u
def main():
    k=np.arange(1,18)
    w=np.sqrt(20-8*np.cos(k*np.pi/18))
    a=np.sin(k*np.pi/18)**2/9
    assert abs(sum(a*a)/2-1/24)<1e-14
    print("Bond first-trial long-time mean",f"{sum(a*a/(2*w*w)):.12f}","| four-site mean 1/24")
    for s in ((0,1,2),(0,1,3),(0,1,4),(0,1,5)):
        test(s,weighted=True)
        C,i,u=test(s)
        # Repeated tests keep the whole miss subspace, plus an explicit reset event.
        x=np.zeros(C.shape[0]);x[i]=1
        for t in (12,9,17,5):
            y=expm_multiply(C*t,x,traceA=0)
            v=y[N-120:N]
            assert np.linalg.norm(v-u.ravel()*(u.ravel()@v))<1e-10
            y[i]=0;v[:]=0
            x=y/np.linalg.norm(y)
    test((0,1,2),defect=True)
    print("Four input geometries | all ideal endpoint vectors within 1e-10 | four successive miss branches each")
    # A point launch at site zero can excite undesired addresses.
    C,i,u=test((0,1,2))
    x=np.zeros(C.shape[0]);x[0]=1
    y=expm_multiply(C*21.5,x,traceA=0)
    p=np.sum(y[N-120:N].reshape(3,10,4)**2,axis=(1,2))
    assert min(p)>0
    print("Raw site to site, star | output probabilities P,S,T",*(f"{q:.9f}" for q in p))
if __name__=="__main__":main()
