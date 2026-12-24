"""Direct sector unitaries, both projected returns and decision costs."""
import numpy as np
from math import pi
from check import profile,series
rng=np.random.default_rng(33913)
def adj(a):return a.conj().T
def chk(x,y):assert np.max(np.abs(x-y))<3e-10
def unitary_action(IN,OUT):
    # Independent polar map extended by SVD to the remaining basis.
    u,s,v=np.linalg.svd(OUT@adj(IN))
    V=u@v
    chk(V@IN,OUT)
    chk(V@adj(V),np.eye(len(V)))
    return V@IN
def trial(p,omega,r,lam,t):
    N=len(p);M=len(r)
    a=np.array([1.,0.]);b=np.array([lam,np.sqrt(1-lam**2)])
    G=np.sqrt(p);H=G*omega.conj()
    ideal=np.stack([np.outer(H,a),np.outer(G,b)],axis=-1)
    initial=np.stack([np.outer(H,a),np.outer(G,a)],axis=-1)
    out=np.zeros((N,M,2,2),complex);joint=np.zeros(2)
    err=0
    for n in range(N+M-1):
        i=np.arange(max(0,n-M+1),min(n,N-1)+1);j=n-i
        R=np.sqrt(r[j,None,None])
        X=(initial[i]*R).reshape(-1,2);T=(ideal[i]*R).reshape(-1,2)
        w=np.linalg.norm(X[:,0])**2
        if w==0:continue
        z=np.vdot(X[:,0],X[:,1])/w
        x=min(1,abs(z))
        if x>1-1e-13:x=1.
        phase=z/abs(z) if abs(z)>0 else 1.
        delta=np.arcsin(x)-np.arcsin(lam*x)
        u=T[:,0]/np.sqrt(w)
        v=(T[:,1]*np.conj(phase)/np.sqrt(w)-lam*x*u)/np.sqrt(1-(lam*x)**2)
        angles=np.array([t*delta,np.arccos(lam*x)-(1-t)*delta])
        Y=(u[:,None]*np.cos(angles)+v[:,None]*np.sin(angles))*np.sqrt(w)
        Y[:,1]*=phase
        chk(adj(X)@X,adj(Y)@Y)
        out[i,j,:,:]=unitary_action(X,Y).reshape(len(i),2,2)
        joint+=w*np.cos(delta*np.array([t,1-t]))
        diff=np.outer(X[:,0],X[:,0].conj())-np.outer(X[:,1],X[:,1].conj())
        err+=w/2-np.abs(np.linalg.eigvalsh(diff)).sum()/4
    for j in (0,1):
        y=out[:,:,:,j]
        chk(np.linalg.norm(y),1)
        v=np.einsum('ik,iak->a',ideal[:,:,j].conj(),y)
        chk(np.vdot(np.sqrt(r),v),joint[j])
        assert np.linalg.norm(v)**2>=joint[j]**2-2e-10
        if lam==0 and t==.5:chk(np.linalg.norm(y[:,:,1-j])**2,err)
for k in range(200):
    n=rng.integers(2,9)
    p=rng.dirichlet(np.ones(n))
    omega=np.exp(2j*pi*rng.random(n))
    r=rng.dirichlet(np.ones(rng.integers(1,14)))
    trial(p,omega,r,*([(0.,.5),(.6,0.),(.75,1.),(.2,.35)][k%4]))
print('200 direct unitary tests passed, including 50 sector decision optima.')
C=11215.128923948322613
g=series(C,.70972152552104752711)[1]
print('Two signals. Error times W^4 at balanced cost split')
print(' W      decision    joint projection with original clock')
for W in [64,256,1024,4096,8192]:
    r=profile(np.arange(W+1)/W,g)
    r/=r.sum()
    w=np.convolve([.25,.5,.25],r)
    z=np.convolve([.25,-.5,.25],r)
    ok=w>0
    q=np.clip(abs(z[ok])/w[ok],0.,1.)
    ang=np.arcsin(q)/2
    err=w[ok]@np.sin(ang)**2
    lost=w[ok]@(2*np.sin(ang/2)**2)
    ret=lost*(2-lost)
    assert err<=ret+1e-16
    print('%5d    %10.6f    %10.6f'%(W,err*W**4,ret*W**4))
assert abs(err*W**4/(C/64)-1)<.002
assert abs(ret*W**4/(C/64)-1)<.002
print('Limiting coefficient %.6f'%(C/64))
