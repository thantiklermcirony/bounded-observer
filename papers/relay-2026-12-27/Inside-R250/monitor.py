"""Monitored forward steps. Independent direct probabilities vs the hidden product."""
import numpy as np
from reuse import block,mix
from scipy.linalg import eigh_tridiagonal
from bounds import rate

def losses(A):
    return -2*np.log(np.linalg.svd(A,compute_uv=False)[::-1])
def registers(rng,W,D,n):
    U=[]
    for _ in range(n):
        z=rng.normal(size=(W+D,W+D))+1j*rng.normal(size=(W+D,W+D))
        U.append(np.linalg.qr(z)[0])
    return U

def test(U,W):
    n=len(U);D=len(U[0])-W
    q=t=c=0.
    for j,A in enumerate(U):
        H=A[W:,:W]
        q+=np.linalg.norm(H)**2
        for M in U[j+1:]:
            out=M[:,W:]@H
            c+=np.linalg.norm(out[:W])**2
            H=out[W:]
        t+=np.linalg.norm(H)**2
    X=np.eye(D)
    for M in U:X=M[W:,W:]@X
    assert abs(q-c-t)<1e-11 and abs(t-(D-np.linalg.norm(X)**2))<1e-11
    a=np.sort(np.hstack([losses(M[:W,:W]) for M in U]))[::-1]
    v=losses(X)
    l=max(len(a),len(v))
    A=np.pad(a,(0,l-len(a)))
    V=np.pad(v,(0,l-len(v)))
    assert np.min(np.cumsum(V-A))>-1e-5
    assert abs(sum(V)-sum(A))<1e-5
    assert c>=q-D-1e-10
    if D<len(a):
        j=0
        while a[j]>sum(a[j:])/(D-j):j+=1
        h=sum(a[j:])/(D-j)
        y=np.r_[a[:j],np.full(D-j,h)]
        assert c>=q+np.expm1(-y).sum()-1e-9
    return c/(n*W)

def reference(W,n):
    # Product restricted to hidden inputs. Rows carry initial basis labels.
    f=eigh_tridiagonal(np.r_[np.full(W-1,.5),.25],np.full(W-1,.25))[1][:,-1]
    r=np.zeros(W)
    P=np.eye(2*W)
    g,h=P[:,:W],P[:,W:]
    for j in range(n):
        K=block(W,j%2)
        f,b=K(f,np.zeros(W))
        x,y=mix(b,r)
        r=np.hypot(b,r)
        # Apply the hidden block to every basis state.
        _,b=parallel(g,j)
        g,h=x*b-y*h,y*b+x*h
    return .5+.25/W-(2*W-np.sum(g*g+h*h))/(n*W)

def parallel(g,j):
    # Exact real hidden columns via the same transverse pairings, all inputs in parallel.
    W=g.shape[1]
    t=np.arange(1.,W+1)
    if j%2:g=g[:,::-1]
    a=np.sqrt((2*t+1)/(4*t))*g
    b=-np.sqrt((2*t-1)/(4*t))*g
    b[:,:-1]=np.sqrt((t[1:]-1)/(2*t[1:]-1))*a[:,1:]-np.sqrt(t[1:]/(2*t[1:]-1))*b[:,:-1]
    return None,b[:,::-1] if j%2 else b

if __name__=='__main__':
    rng=np.random.default_rng(250)
    count=0
    for W in range(1,5):
        for n in range(2,6):
            for D in range(W,W*n+2):
                for trial in range(5):
                    test(registers(rng,W,D,n),W)
                    count+=1
    print(count,'random complex networks. Monitored branches, product identity, log prefixes and return bounds agree.')
    # 2 stages with two equal losses on 3 hidden axes.
    s=np.exp(-.5);p=1-s*s
    mats=[]
    for axes in [(2,3),(3,4)]:
        U=np.eye(5)
        for j,k in enumerate(axes):
            U[j,j],U[j,k],U[k,j],U[k,k]=s,np.sqrt(p),np.sqrt(p),-s
        mats.append(U)
    r=test(mats,2)
    relaxed=p-3*(1-np.exp(-4/3))/4
    assert abs(r-p*p/4)<1e-12 and r>relaxed
    print(f'Two-step obstruction. Relaxation {relaxed:.8f}. Attained minimum {r:.8f}.')
    v=reference(269,256)
    assert v>=float(rate(538)[0])-1e-12
    print(f'Programmed compact device, monitored return {v:.9f}. Five independent trials, chance of silence {(1-v)**5:.9f}.')
