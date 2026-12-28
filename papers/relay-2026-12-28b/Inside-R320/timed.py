"""R320 finite-duration static-response test in the actual free Maxwell array."""
import os
for key in ("OPENBLAS_NUM_THREADS","MKL_NUM_THREADS","OMP_NUM_THREADS"):
    os.environ[key]="1"
from math import comb, factorial, pi, sqrt
import numpy as np
from pattern import parity,paired
assert __debug__

def fields(d,seq,b):
    L=len(seq)
    r=1+b*seq
    W={}
    for odd in [False,True]:
        x,U=parity(d,odd)
        half=int(d%2!=odd)
        assert np.allclose(x+half/2,np.rint(x+half/2))
        shift=np.rint(x+half/2).astype(int)
        N=1/r[(np.arange(L)[:,None]+shift)%L]
        W[half]=U.T@(N[:,:,None]*U)
    return W


def oscillator(W,port):
    # x is layered, y alternating, z constant. Signs checked again below by raw curl.
    L,d=W[0].shape[:2]
    D=np.kron(np.roll(np.eye(L),-1,axis=1)-np.eye(L),np.eye(d)).T
    assert np.allclose(D@np.arange(d*L),np.roll(np.arange(d*L),-d)-np.arange(d*L))
    block=lambda v:np.einsum('ij,iab->iajb',np.eye(L),v).reshape(d*L,d*L)
    V,H=map(block,(W[0],W[1]))
    # E3 is coupled to B1 and B2. B3 couples to E1 and E2.
    return (V,4*V+D.T@H@D) if port==0 else (H,4*H+D@V@D.T)


def measured(W,port,n,tau):
    L,d=W[0].shape[:2]
    A,K=oscillator(W,port)
    J=np.tile(np.eye(d),(L,1))/sqrt(L)
    ga,V=np.linalg.eigh(A)
    S=(V*np.sqrt(ga))@V.T
    m,Q=np.linalg.eigh(S@K@S)
    w=np.sqrt(m)
    h=w*tau/2
    weight=(np.sinc(h/pi)**n)*np.cos(n*h)
    B=Q.T@np.linalg.solve(S,J)
    target=B.T@B
    timed=B.T@((1-weight[:,None])*B)
    assert np.linalg.norm(target-np.mean(np.linalg.inv(W[port]),axis=0))<1e-11
    return target,timed,w.min(),w.max()


def raw(W,port,n,tau):
    """Direct forward-curl generator. Average using n small box propagators.

    A unit increase in the force leaves error propagator exp(tF).
    Mean over one window is its integrated Taylor series. No eigenvectors.
    """
    L,d=W[0].shape[:2]
    V,H=W[0],W[1]
    def dx(v):return np.roll(v,-1,axis=0)-v
    def dt(v):return np.roll(v,1,axis=0)-v
    def F(z):
        a,b,c,r,s,t=z
        a,b,c,r,s,t=H@a,V@b,V@c,V@r,H@s,H@t
        return np.stack((-2*t,-dt(t),2*r+dt(s),-2*c,-dx(c),dx(b)+2*a))
    ans=np.zeros((6,L,d,d))
    sel=2+3*port
    ans[sel]=np.linalg.inv(W[port])/sqrt(L)
    state=ans.copy()
    # Subdivide the integral, avoiding cancellation at longer window lengths.
    sub=24
    for _ in range(n):
        cur=state.copy()
        mean=np.zeros_like(cur)
        for i in range(sub):
            term=cur.copy()
            integ=term.copy()
            for j in range(1,19):
                term=tau/(sub*j)*F(term)
                integ+=term/(j+1)
                cur+=term
            mean+=integ/sub
        state=mean
    return (ans-state)[sel].sum(axis=0)/sqrt(L)

if __name__=='__main__':
    b=.5
    m=1/(1+b)
    tau=2/m
    n=12
    print('Ramp width %.1f. Last read at %.1f. Total bias bound %.10f.'%(tau,n*tau,2/m/2**n))
    print('d   L   order          static (port sum)     timed (port sum)     weakest timed')
    checks=0
    for d in (1,2,3,4,6):
        f=paired(2**(d-1).bit_length())
        j=min(1,d-1)
        for label,arr in [('alternating',(-1.)**np.arange(len(f))),('paired',f)]:
            W=fields(d,arr,b)
            M=2*np.eye(d)
            T=M.copy()
            for port in (0,1):
                a,y,lo,hi=measured(W,port,n,tau)
                assert lo>=2*m-1.e-10 and hi<=sqrt(8)/(1-b)+1.e-10
                assert np.linalg.norm(a-y,2)<=(1/m)/2**n
                if d in (2,4):
                    direct=raw(W,port,n,tau)
                    assert np.linalg.norm(direct-y,2)<3.e-11
                    checks+=1
                M-=a
                T-=y
            if label=='paired':
                assert np.linalg.eigvalsh(M)[0]>=1/(pi*d)**2-1.e-11
                assert np.linalg.eigvalsh(T)[0]>=1/(pi*d)**2-2/m/2**n
            print('%d %3d   %-12s   % .10f          % .10f       % .10f'%(
                d,len(f),label,M[j,j] if abs(M[j,j])>1.e-12 else 0,T[j,j],np.linalg.eigvalsh(T)[0]))
    print(checks,'full six-component box-average comparisons passed.')
