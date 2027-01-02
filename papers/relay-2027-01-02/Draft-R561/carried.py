"""A lossless reader. A call to step only sees the current q by q unitary."""
import os
for k in ('OPENBLAS_NUM_THREADS','OMP_NUM_THREADS','MKL_NUM_THREADS'):
    os.environ[k]='1'
import numpy as np
from itertools import product
from math import ceil,pi
if not __debug__:raise RuntimeError("Please enable assertions")

def wave(h,t):
    w,v=np.linalg.eigh(h)
    return (v*np.exp(1j*t*w))@v.conj().T

def td(a,b):
    return np.sum(abs(np.linalg.eigvalsh(a-b)))/2

def mat(x):
    v=x.reshape(len(x),-1)
    return v@v.conj().T

def probes(q):
    out=[np.eye(q,dtype=complex)]
    for i in range(1,q):
        v=np.eye(q,dtype=complex)
        v[:,[0,i]]=v[:,[i,0]]
        out.append(v)
    for i in range(q):
        for j in range(i+1,q):
            for z in (1,1j):
                v=np.eye(q,dtype=complex)
                v[:,[0,i]]=v[:,[i,0]]
                v[:,[0,j]]=v[:,[j,0]]@np.array([[z,-z],[1,1]])/np.sqrt(2)
                out.append(v)
    a=np.array(out)
    assert len(a)==q*q and np.allclose(a.conj().transpose(0,2,1)@a,np.eye(q))
    return a

class Reader:
    def __init__(self,controls,L):
        d,q,_=controls.shape
        self.W=controls
        self.state=np.zeros((d,L,q),complex)
        self.state[:,0,0]=d**(-.5)
    def step(self,U):
        # Every component passes the same channel exactly once.
        w,x=self.W,self.state
        x[:,0,:]=(w@x[:,0,:,None])[...,0]
        x=x@U.T
        x[:,0,:]=(w.conj().transpose(0,2,1)@x[:,0,:,None])[...,0]
        if x.shape[1]>1:
            x[:,:,1:]=np.roll(x[:,:,1:],1,axis=1)
            x[:,1:,0]=np.roll(x[:,1:,0],1,axis=1)
        self.state=x
    def out(self):
        return mat(self.state)

def five():
    a=np.zeros((5,3,3),complex)
    a[0]=np.diag([1.,-1.,0.])
    a[1,0,1]=a[1,1,0]=1.
    a[2,0,2]=1j
    a[2,2,0]=-1j
    a[3,1,2]=a[3,2,1]=1.
    return a

def targets(a,w):
    p=w[:,:,0]
    return np.einsum('di,kij,dj->dk',p.conj(),a,p).real

def bound(n,L,h):
    m=ceil(n/L)
    return min(1.,2*(n*h*h+L*h*h*m*(m-1)/2))

def reference(word,a,eps,L,w,phases=None):
    # Only the simulator knows the labels. The target is computed outside the reader.
    doors=[wave(h,eps) for h in a]
    angles=np.zeros(len(a))
    b=Reader(w,L)
    if phases is None:phases=np.zeros(len(word))
    for (i,j),phi in zip(word,phases):
        U=np.exp(1j*phi)*doors[i]@doors[j].conj().T
        b.step(U)
        angles[i]+=eps
        angles[j]-=eps
    assert abs(np.linalg.norm(b.state)-1)<1e-9
    ideal=np.exp(1j*targets(a,w)@angles)/np.sqrt(len(w))
    density=b.out()
    return density,td(density,mat(ideal)),1.-np.linalg.norm(b.state[:,0,0])**2

def main():
    a=five()
    w=probes(3)
    t=targets(a,w)
    assert np.linalg.matrix_rank((t-t[0])[:,:4])==4
    rng=np.random.default_rng(561)
    print('Nine-branch reader, one three-state probe per slot, epsilon R = 1.')
    print('Same four positive counts in opposing orders. Distances are trace distances.')
    print('R L total_dimension error reversed_error order_distance spill bound')
    for n in (16,64,256,1024,4096):
        base=[(i,4) for i in range(4) for _ in range(n//4)]
        for L in [1,int(np.sqrt(n))]:
            P,e,lost=reference(base,a,1/n,L,w)
            Q,e2,_=reference(base[::-1],a,1/n,L,w)
            b=bound(n,L,1/n)
            assert max(e,e2)<=b+1e-10
            print(n,L,27*L,*['%.7f'%v for v in (e,e2,td(P,Q),lost,b)])
        assert e<.05 and e2<.05
    assert td(P,Q)<.01
    print('Unlabelled one-pass discrimination, equal priors. Full reader includes all slots.')
    print('R L optimal binary success for uniform + versus - signal, worst idle cancellation error')
    for n in (16,64,256,1024):
        L=int(np.sqrt(n))
        # Discriminating forward Z vs backward Z needs only two meter branches.
        pp=reference([(0,4)]*n,a,pi/(4*n),L,w[:2])[0]
        pm=reference([(4,0)]*n,a,pi/(4*n),L,w[:2])[0]
        success=(1+td(pp,pm))/2
        assert abs(success-1)<1e-9
        echoes=[]
        for jump in [1,L,L+1]:
            word=[(1,4) if (k//jump)%2==0 else (4,1) for k in range(n//2)]
            word+= [(j,i) for i,j in word[::-1]]
            q0,err,_=reference(word,a,1/n,L,w)
            assert err<=bound(n,L,1/n)+1e-10
            echoes.append(err)
        print(n,L,'%.7f'%success,'%.7f'%max(echoes))

    print('Fixed two-outcome readout, half Z returns, quarter X and quarter inverse X.')
    print('R L worst success across 6 arrangements for each sign; no postselection')
    for n in (16,64,256,1024):
        L=int(np.sqrt(n))
        p=[]
        for sign in (1,-1):
            v=np.exp(1j*sign*np.array([1,-1])*pi/4)/np.sqrt(2)
            z=(0,4) if sign>0 else (4,0)
            data=[z]*(n//2)+[(1,4)]*(n//4)+[(4,1)]*(n//4)
            for word in [data,data[::-1],[(1,4),z,(4,1),z]*(n//4)]+[rng.permutation(data) for _ in range(3)]:
                P,e,_=reference(word,a,pi/(2*n),L,w[:2])
                p.append((v.conj()@P@v).real)
                assert 1-p[-1]<=e+1e-10
        print(n,L,'%.7f'%min(p))
    assert min(p)>.94
    maxratio=0
    for n,L in [(20,7),(32,7),(41,3),(59,11),(70,80)]:
        for _ in range(10):
            word=rng.integers(0,5,size=(n,2))
            P,e,_=reference(word,a,.4/n,L,w)
            P2=reference(word,a,.4/n,L,w,rng.uniform(0,2*pi,n))[0]
            assert td(P,P2)<1e-10
            maxratio=max(maxratio,e/bound(n,L,.8/n))
    assert maxratio<=1+1e-8
    print('50 tests with arbitrary phases and partial cycles, maximum error/bound %.6f'%maxratio)
if __name__=='__main__':main()
