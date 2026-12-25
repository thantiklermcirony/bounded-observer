"""Two independent arrivals. Build reachable configurations without path-history averaging."""
import os
for j in ('OMP_NUM_THREADS','OPENBLAS_NUM_THREADS','MKL_NUM_THREADS'):os.environ[j]='1'
from math import cos,sin,pi
import numpy as np
from itertools import product

X=np.array([[0.,1.],[1.,0.]])
def rotation(t):
    return np.array([[cos(t),-sin(t)],[sin(t),cos(t)]])

def machine(n,k,bits,U):
    # Fixed local source bits. Two carriers each have a zero scratch bit.
    # State: positions, scratch bits, central arrival flags, parity, marker.
    assert 1<=k<=n and (k>1 or n==1)
    initial=((0,0),(0,0),(0,0),0,0)
    def change(t,a,b):return t[:a]+(b,)+t[a+1:]
    basis=[initial]
    index={initial:0}
    terms=[]
    for idx,(pos,msg,flag,q,m) in enumerate(basis):
        assert tuple(int(p>=k) for p in pos)==flag
        assert msg==tuple(b*(p!=0) for b,p in zip(bits,pos))
        assert q==((flag[0]*bits[0])^(flag[1]*bits[1]))
        for a,step in product(range(2),[-1,1]):
            new=pos[a]+step
            if not 0<=new<=n:continue
            high=max(pos[a],new)
            newflag,newq,newmsg=flag,q,msg
            mat=np.eye(2)
            if high==1 and step==1:newmsg=change(msg,a,msg[a]^bits[a])
            if high==k:
                newflag=change(flag,a,flag[a]^1)
                newq=q^newmsg[a]
                if a==1 and flag[0]:
                    mat=U if step==1 else U.T.conj()
            if high==1 and step==-1:newmsg=change(msg,a,msg[a]^bits[a])
            for mark in range(2):
                if abs(mat[mark,m])<1.e-14:continue
                state=change(pos,a,new),newmsg,newflag,newq,mark
                if state not in index:index[state]=len(basis);basis.append(state)
                terms.append((index[state],idx,mat[mark,m]))
    H=np.zeros((len(basis),len(basis)),complex)
    for i,j,c in terms:H[i,j]+=c
    assert np.allclose(H,H.conj().T)
    return H,basis

def evolve(H,basis,times,n):
    v,W=np.linalg.eigh(H)
    psi=W@(W[0].conj()[:,None]*np.exp(-1j*v[:,None]*times))
    P=np.zeros((n+1,n+1,len(times)))
    for row,(pos,*_) in zip(psi,basis):
        P[pos]+=abs(row)**2
    assert np.allclose(P.sum((0,1)),1.)
    return P

def corner(t,theta):
    a=cos(2*t*cos(theta/4))
    b=cos(2*t*sin(theta/4))
    return np.array([((a+b)/2)**2,((a-b)/2)**2])

if __name__=='__main__':
    count=0
    times=np.array([0,.1,.37,.81,pi/2,2.4,pi,3*pi/2,10.,35.])
    for n,k in [(1,1),(3,2),(5,3),(7,5)]:
        for bits in product((0,1),repeat=2):
            H,basis=machine(n,k,bits,np.eye(2))
            P=evolve(H,basis,times,n)
            assert len(basis)==(n+1)**2
            T=np.diag(np.ones(n),1)+np.diag(np.ones(n),-1)
            v,W=np.linalg.eigh(T)
            free=abs(W@(W[0,:,None]*np.exp(-1j*v[:,None]*times)))**2
            assert np.max(abs(P-free[:,None,:]*free[None,:,:]))<1e-11
            for U,phases in [(X,[0,pi]),(1j*X,[pi/2,-pi/2])]+[(rotation(a),[a,-a]) for a in [0,.19,pi/3,pi/2,pi]]:
                H,states=machine(n,k,bits,U)
                T=evolve(H,states,times,n)
                count+=len(times)
                if n==1:
                    for j,t in enumerate(times):
                        target=sum(corner(t,u) for u in phases)/len(phases)
                        assert np.max(abs(target-T[[0,1],[0,1],j]))<1.e-11
                if not np.allclose(U,np.eye(2)):
                    assert np.max(abs(P[0,0]-T[0,0]))>1e-12
    print(count,'tagged settings checked across four source pairs and four geometries')
    print('unit square, t=pi/2. D = isolated-order distinguishability, C = early completion ratio')
    print('phase             D          C        root      ready     mean ready')
    for label,phases in [('I',[0]),('X',[0,pi]),('iX',[pi/2,-pi/2]),('-I',[pi])]:
        mu=np.mean(np.exp(1j*np.array(phases)))
        R,A=np.mean([corner(pi/2,u) for u in phases],axis=0)
        mean=np.mean([3/8 if u==0 else 0 if u==pi else 1/4 for u in phases])
        print('%4s       %.6f   %.6f   %.6f   %.6f   %.6f'%(label,
          np.sqrt(max(0,1-abs(mu)**2)),(1+mu.real)/2,R,A,mean))
