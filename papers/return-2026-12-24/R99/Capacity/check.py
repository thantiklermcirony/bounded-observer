"""Observer register between two excitation-preserving echoes. Synthetic."""
from pathlib import Path
import runpy
if not __debug__:raise RuntimeError('Enable assertions')
globals().update({k:v for k,v in runpy.run_path(str(Path(__file__).resolve().parents[1]/'Dynamics/check.py')).items() if not k.startswith('_')})
def dist(a,b):return ns(a-b)/2
def echo(sig,T):
    H=ham(0,0,1,sig/4)
    def wait(t):return evolve(H,t*pi/2)
    z=K(Z,I)
    return z@wait((T-1)/2)@z@wait((T+1)/2)
def store(U,m):
    return K(U,I).reshape(2,m,2,2,m,2).transpose(0,2,1,3,5,4).reshape(4*m,4*m)
def mix(W,tau,l):
    return sum(bath(act(w,K((I+l*Z)/2,tau))) for w in W)
def path(sig,r,tau,W):
    m=len(tau)
    a=act(echo(sig,8),K((I+r*X)/2,I/2))
    same(a,(np.eye(4)-r*K(Z,Y))/4)
    b=sum(act(store(w,m),K(a,tau)) for w in W)
    c=act(K(echo(sig,2),np.eye(m)),b)
    reduced=np.trace(c.reshape(2,2,m,2,2,m),axis1=1,axis2=4).reshape(2*m,2*m)
    p,n=mix(W,tau,1),mix(W,tau,-1)
    same(reduced,(K(I,p+n)-sig*r*K(Y,p-n))/4)
    return reduced
def encode(m):
    # Two disjoint memory blocks and one shared level if odd.
    k=m//2
    left=[s*m+j for s in (0,1) for j in range(k)]
    right=[s*m+j for s in (0,1) for j in range(k,2*k)]
    if m%2:
        left.append(m-1)
        right.append(2*m-1)
    return np.eye(2*m)[:,left+right]
print('m  optimal TV at r=1, maximally mixed memory / triangular spectrum')
for m in range(1,11):
    P=encode(m)
    same(P@P.T,np.eye(2*m))
    if m<=7:
        best=max(sum(abs(int(j in sel)-int(m+j not in sel)) for j in range(m))
                 for sel in combinations(range(2*m),m))
        assert best==2*(m//2)
    caps=[]
    for p in (np.ones(m)/m,2*np.arange(m,0,-1)/(m*(m+1)),np.eye(m)[0]):
        cap=1-(m%2)*min(p)
        caps.append(cap)
        V=rndunit(m)
        tau=act(V,np.diag(p))
        for r in (1,.43,0):
            for j in (0,1):
                W=[P@K(I,adj(V))] if j==0 else [np.sqrt(t)*rndunit(2*m) for t in (.24,.76)]
                u,v=[path(sig,r,tau,W) for sig in (1,-1)]
                D=dist(u,v)
                same(D,r*dist(mix(W,tau,1),mix(W,tau,-1)))
                assert D<=r*cap+1e-10
                if j==0:same(D,r*cap)
    print(f'{m:2d}    {caps[0]:.6f}   {caps[1]:.6f}')
# A literal exchange. Memory and final probe separately look uniform.
W=[np.eye(4)[:,[0,2,1,3]]]
for r in (1,0.6,0):
    for sig in (1,-1):
        out=path(sig,r,I/2,W)
        same(out,(np.eye(4)-sig*r*K(Y,Z))/4)
        for i in (0,1):
            same(np.trace(out.reshape(2,2,2,2),axis1=i,axis2=i+2),I/2)
        corr=np.trace(out@K(-Y,Z)).real
        same(corr,sig*r)
        print(f'r={r:.1f}, sign {sig:+d}, mean product {corr:+.3f}')
print('180 paired protocols and 6 exchange circuits passed.')
