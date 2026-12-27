"""Build the converted arm as real, sector-preserving matrices.
Only small matrices are tested in full. The 608-release run is sampled.
"""
from math import sqrt
from itertools import product
import numpy as np
from counted import Kernel,inc
from schedule import cover

def close(a,b):
    assert np.max(np.abs(a-b))<2.e-9

def rotation(R,V,charges):
    # Flat index s*L+i. Sector admits either a full rotation or the identity.
    L=len(charges)
    z=np.array([s+b for s in range(len(R)) for b in charges])
    U=np.eye(len(z))
    x=np.sqrt(np.repeat(R,L))
    y=np.sqrt(V.T.ravel())
    for k in set(z):
        inds=np.where(z==k)[0]
        v=x[inds]+y[inds]
        if v@v>0:
            v=v/np.linalg.norm(v)
            U[np.ix_(inds,inds)]=2*np.outer(v,v)-np.eye(len(v))
    close(U.T@U,np.eye(len(z)))
    close((z[:,None]-z)*U,0.)
    close(U@x,y)
    return U

def reader(d,w,n,t,g,word):
    # Sequence of converted matrices for the prespecified *observed* word.
    # Recompute each outcome from only preceding public letters.
    S=cover(d,g)
    C=Kernel(d+g,w,n)
    R=np.zeros((len(S),w+1))
    R[:,0]=1/len(S)
    delta=z=0
    live=[True]*len(S)
    for j,b in enumerate(word):
        if j<n:
            out=np.zeros((4,len(S),w+1))
            for idx,a in enumerate(S):
                if live[idx]:
                    for s,v in enumerate(R[idx]):
                        if v:
                            for _,k,u,f in C.routing(n-j,a+delta,s):
                                out[k,idx,u]+=float(f)*v
                    if not 0<=a+delta+inc[b]<=d+g:live[idx]=False
                else:out[:,idx,:]=R[idx]
            delta+=inc[b]
            V=out.sum(axis=1)
            U=rotation(R.sum(axis=0),V,inc)
            R=out[b]
        else:
            a=R.sum(axis=0)
            f=np.array([s/(t+d-z+s) if s and z<=t+d else 0. for s in range(w+1)])
            V=np.array([a-a*f,a+np.r_[a[1:]*f[1:],0.]])
            U=rotation(a,V,(0,1))
            z+=int(b==0)
            R=V[b:b+1]
        yield U,V[b],b
    C.routing.cache_clear()

def entire():
    d=w=1
    n=t=2
    a=78.
    L=[4]*n+[2]*(2*t)
    K=np.prod(L)
    I=np.eye(K)
    F=I*0
    check=I*0
    for i,y in enumerate(product(*(range(l) for l in L))):
        r=np.array([[1.],[0.]])
        for l,(U,v,b) in zip(L,reader(d,w,n,t,0,y)):
            r=U[b::l]@np.kron(r,np.eye(l))
        check+=r.T@r
        f=sqrt(a/(1+a))*(sqrt(v[0])*I[i]-r[0])/sqrt(v[0]+a)
        F+=np.outer(f,f)
    close(check,I)
    words=np.array(list(product((0,1),repeat=2*(n+t))))
    N=words.sum(axis=1)
    for k in range(N.max()+1):close(F@(N==k),0.)
    for phase in (.3,1.5,2.3):close(F@np.exp(1j*phase*N),0.)
    p=words.reshape(len(words),-1,2).sum(axis=2).cumsum(axis=1)
    close(F[np.any(abs(p[:,None,:]-p)>w,axis=2)],0.)
    ev=np.linalg.eigvalsh(F)
    assert ev[0]>-1.e-10 and 0.01<ev[-1]<=1+1.e-10
    print("Full 256-column arm isometry, ideal nullspace and cut widths passed.")

def long_run():
    d,w,n,t,g=4,1,583,25,0
    rng=np.random.default_rng(285)
    worst=np.inf
    for i in range(9):
        x=i%5
        word=[]
        for j in range(n+t):
            b=(int(rng.choice([k for k,v in enumerate(inc) if 0<=x+v<=d]))
               if i<6 else (1 if i==6 else (0 if x>0 else 3)))
            x+=inc[b]
            word.extend([b] if j<n else [b//2,b%2])
        r=np.array([1.,0.],complex)
        phase=np.exp(.723j)
        for j,(U,v,b) in enumerate(reader(d,w,n,t,g,word)):
            m=(0,1,1,2) if j<n else (0,1)
            r=U[b::len(m)]@np.kron(r,phase**np.array(m))/phase**m[b]
            close(r,np.sqrt(v)*phase**np.arange(w+1))
        worst=min(worst,v[0])
        assert v[0]>6091
    print("Nine sampled 608-release records passed complex ideal propagation.")
    print("Minimum sampled final likelihood exceeds",int(worst)//100*100)

if __name__=='__main__':
    entire()
    long_run()
