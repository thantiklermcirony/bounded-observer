"""Continuous waits and sign controls on scalar waves. Python 3.11 + NumPy."""
import os
for k in ('OPENBLAS_NUM_THREADS','OMP_NUM_THREADS','MKL_NUM_THREADS'):
    os.environ[k]='1'
from itertools import combinations
from math import acos,ceil,cos,pi,sin,sqrt
import numpy as np
if not __debug__:raise RuntimeError('Enable assertions.')


def norm(x):
    return np.linalg.norm(x,2)


def check(x,y,tol=4e-12):
    err=np.max(np.abs(np.asarray(x)-y))
    assert err<tol,err


def graph(n,edges,rates=None):
    # The vertex factors multiply amplitudes. Actual site rates are their squares.
    B=np.array([np.eye(n)[i]-np.eye(n)[j] for i,j in edges])
    if rates is not None:B=B*np.array(rates)
    return np.block([[np.zeros((n,n)),B.T],[B,np.zeros((len(B),len(B)))]])


def flow(H):
    a,Q=np.linalg.eigh(H)
    return lambda t: (Q*np.exp(-1j*t*a))@Q.T


def mask(H,*indices):
    r=np.ones(len(H))
    r[list(indices)]=-1
    return np.diag(r)


def target(H,e,h):
    V=np.eye(len(H),dtype=complex)
    V[e,e]=1/sqrt(2)
    V[h,h]=-1/sqrt(2)
    V[e,h]=1j*np.sign(H[e,h])/sqrt(2)
    V[h,e]=V[e,h].conjugate()
    return V


def angles():
    a=1-cos(pi/8)
    lo,hi=0.,acos(a)
    for _ in range(64):
        x=(lo+hi)/2
        y=pi+acos(min(1,a/cos(x)))
        b=sin(x)*cos(y)/2-(1+cos(x))*sin(y)/4
        if b>sin(pi/8)/2:lo=x
        else:hi=x
    check((1+cos(x)*cos(y))/2,cos(pi/8)/2)
    check(b,sin(pi/8)/2)
    return x/2,y/2


def exact(H,e,h,drift=0.):
    U=flow(H)
    x,y=angles()
    R=mask(H,e)
    F=mask(H,h)
    D=R@F
    V=lambda t:U((1+drift)*t)
    W=V(x)@F@V(y)
    back=V(pi-y)@F@V(pi-x)
    return np.linalg.matrix_power(D@W@R@back,3)


def comm(A,B):
    return A@B-B@A


def toggles(H,n,e,h,bridge=False):
    E,F=mask(H,e),mask(H,h)
    I=np.eye(len(H))
    if bridge:
        # Start the two-colouring with equal signs across the target.
        colour={e:1,h:1}
        for p in range(len(H)):
            for i,j in zip(*np.nonzero(H)):
                if {i,j}=={e,h}:continue
                if i in colour:colour[j]=-colour[i]
        assert len(colour)==len(H)
        out=[I,np.diag([colour[i] for i in range(len(H))])]
    else:
        S=mask(H,*range(n))
        out=[I,E@F,S@E,S@F]
    average=sum(f@H@f for f in out)/len(out)
    J=np.zeros_like(H)
    J[e,h]=J[h,e]=H[e,h]
    check(average,J)
    return out


def coefficient(H,frames):
    D=[f@H@f/len(frames) for f in frames]
    C=0.
    for i,A in enumerate(D[:-1]):
        B=sum(D[i+1:])
        L=comm(A,B)
        C+=(norm(comm(A,L))+2*norm(comm(B,L)))/24
    return C


def staggered(H,frames,h,N,tau=pi/4,jitter=0.):
    # Build the merged positive-time schedule. No negative propagation.
    U=flow(H)
    short=tau/(2*N*len(frames))
    S=frames[1:]+frames[-2:0:-1]
    tour=[(f,(2 if i==len(frames)-2 else 1)) for i,f in enumerate(S)]
    A=mask(H,h)
    steps=0
    for i in range(N):
        for D,k in [(frames[0],1 if i==0 else 2)]+tour:
            A=D@U(short*k+(-1)**steps*jitter)@D@A
            steps+=1
    A=U(short+jitter)@A
    assert steps+1==2*(len(frames)-1)*N+1
    return A

def audit(label,H,n,bridge=False):
    e,h=n,0
    f=toggles(H,n,e,h,bridge)
    C=coefficient(H,f)
    tau=pi/(4*abs(H[e,h]))
    K=tau**3*C
    N=max(1,ceil(sqrt(K/.001)))
    M=target(H,e,h)
    for k in (1,2,4,8,16,N):
        err=norm(staggered(H,f,h,k,tau)-M)
        assert err<=K/k**2+2.e-11
    print('%-12s %d %8.5f %6.3f %3d %4d %.3e'%(label,len(f),C,norm(H),N,
            2*(len(f)-1)*N+1,err))
    return C


if __name__=='__main__':
    E=list(combinations(range(4),2))
    H=graph(4,E)
    print('K4 sign-only construction. x/2, y/2 = %.10f %.10f'%angles())
    for j,edge in enumerate(E):
        for h in edge:
            check(exact(H,4+j,h),target(H,4+j,h))
    print('12 oriented contacts. Full ideal mixers checked at absolute tolerance 4e-12.')
    print('graph        m        C  ||H||   N waits error')
    audit('K4',H,4)
    audit('K4 edited',graph(4,E,[1,1.17,.83,1.03]),4)
    audit('P4',graph(4,[(0,1),(1,2),(2,3)]),4,True)
    audit('C8',graph(8,[(i,(i+1)%8) for i in range(8)]),8)
    audit('K8',graph(8,list(combinations(range(8),2))),8)
    path=[(i,i+1) for i in range(4)]
    c1=audit('short stem',graph(5,path),5)
    c2=audit('large hub',graph(26,path+[(4,i) for i in range(5,26)]),26)
    check(c1,c2)
    print('Rate perturbation at all vertices except h. Fixed contact magnitude 1.')
    print('lambda    12 waits   N=8 symmetric   guaranteed N=8 upper')
    for lam in (1.,1.001,1.01,1.1,2.):
        A=graph(4,E,[1,lam,lam,lam])
        f=toggles(A,4,4,0)
        M=target(H,4,0)
        err=norm(staggered(A,f,0,8)-M)
        b=coefficient(A,f)*(pi/4)**3/64
        assert err<b+1.e-11
        ref=norm(exact(A,4,0)-M)
        print('%5.3f    %9s  %.3e       %.3e'%(lam,'<4e-12' if ref<4e-12 else '%.3e'%ref,err,b))
    M=target(H,4,0)
    jitter=1.e-5
    f=toggles(H,4,4,0)
    print('Absolute alternating wait error 1e-5. Repeated cycles, operator error, upper bound.')
    for k in (4,8,16,32,64):
        err=norm(staggered(H,f,0,k,jitter=jitter)-M)
        b=coefficient(H,f)*(pi/4)**3/k**2+norm(H)*(6*k+1)*jitter
        assert err<b+1.e-11
        print('%2d %.3e %.3e'%(k,err,b))
    print('Fractional drift 0.001 on the 12 exact waits. Mixer error %.3e.'%
          norm(exact(H,4,0,.001)-M))
    # A perturbation sequence beyond the design range for the constant 12-wait circuit.
    for lam in (1.e2,1.e3,1.e4):
        A=graph(4,E,[1,lam,lam,lam])
        amp=abs(exact(A,4,0)[0,4])
        assert amp<=24*sqrt(3)/sqrt(lam**2+3)
    print('Dark-mode bound checked at lambda = 100, 1000, 10000.')
