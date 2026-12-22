"""Direct spins, alternating real propagator and spectral checks for the neutral end bit.
k=0 is the tag. N source dimers give m=N+1 cells. Time in model units.
"""
import numpy as np
from scipy.linalg import expm,eigh_tridiagonal
from math import sqrt,pi
from itertools import product
if not __debug__:raise RuntimeError('Keep assertions enabled.')
def check(a,b=0,tol=3e-10):np.testing.assert_allclose(a,b,rtol=tol,atol=tol)
X=np.array([[0.,1.],[1.,0.]])
Z=np.diag([1.,-1.])
I=np.eye(2)
n=(I-Z)/2
sp=np.array([[0.,1.],[0.,0.]])
def tensor(*ops):
    w=np.ones((1,1))
    for op in ops:w=np.kron(w,op)
    return w

def spins(N,g,v,delta):
    # Work on the entire physical tensor product, including the unused charge sectors.
    size=2*N+1
    def at(k,op):
        return tensor(np.eye(2**k),op,np.eye(2**(size-1-k)))
    tag=at(0,Z)
    Q=tag*0.
    H=g/2*tag
    prev=at(0,X)
    for j in range(1,size,2):
        F=at(j,sp)@at(j+1,sp.T)+at(j,sp.T)@at(j+1,sp)
        H+=delta*g/2*F
        H+=v/2*prev@at(j,Z)
        prev=at(j+1,-Z)
        Q+=at(j,n)+at(j+1,n)
    check(H,H.T)
    check(H@Q,Q@H)
    D,V=np.linalg.eigh(H)
    return D,V,tag,Q

def state(N,c,s):
    v=np.zeros((4,4))
    v[1:3,1:3]=(I+s*c*X)/2
    return tensor(I/2,*([v]*N))

def direct(N,g,v,t):
    J=np.diag(np.ones(1+2*N),1)
    J[1::2]=0
    J-=J.T.copy()
    D=np.diag(np.ones(1+2*N),1)
    D[::2]=0
    D-=D.T.copy()
    A=g*J+v*D
    R=expm(-t*A)
    C=J.copy();C[:2,:2]=0.
    exact=(R@C@R.T)[0,1]
    B=R[:2,:2]
    loss=(v/g)**2/2*(1-R[0,0]**2-R[0,-1]**2)
    check(exact,1-loss-np.linalg.det(B))
    check(np.linalg.norm((R@J@R.T-J)[0])**2/2,loss)
    return exact

def modes(N,g=1.,v=.1):
    m=N+1
    L=np.full(m,g*g+v*v);L[0]=g*g
    freq,B=eigh_tridiagonal(L,np.full(m-1,g*v))
    w=B[0]**2
    assert np.min(freq)>0,'Ground eigenvalue unresolved. Use a smaller array.'
    check(np.sum(w),1)
    check(np.dot(freq,w),g*g)
    if v<=g:assert np.max(w)<=2/m+1e-12
    return np.sqrt(freq),w

def trace(N,g,v,t):
    E,w=modes(N,g,v)
    a=E/g
    t=np.atleast_1d(t)
    result=[]
    parity=(-1.)**np.arange(N,-1,-1)
    for j in range(0,len(t),240):
        z=t[j:j+240,None]*E
        cs=np.cos(z);sn=np.sin(z)
        u=cs@w
        p=sn@(a*w)
        q=cs@(a*a*w)
        end=sn@(parity*w)
        det=u*q+p*p
        result.extend(1-.5*(v/g)**2*(1-u*u-end*end)-det)
    return np.array(result)

def mean(N,g,v):
    E,w=modes(N,g,v)
    r=v/g
    d=w@((E/g)**2*w)
    return 1-r*r/2*(1-w@w)-d

def physical():
    counter=0
    for N in [1,2,3]:
        for g,v in [(sqrt(3),2.),(1.,1.),(1.,.28)]:
            ts=[0,.125,.58,pi/2,2.43,9.,17.1]
            P=trace(N,g,v,ts)
            check(P,[direct(N,g,v,t) for t in ts])
            if N==1 and v==2.:check(P,np.sin(ts)**4)
            for delta in (1,-1):
                D,V,T,Q=spins(N,g,v,delta)
                for s,c in product((-1,1),(0.,.45,1.)):
                    rho=state(N,c,s)
                    check(rho@Q,N*rho)
                    check(rho.diagonal(),state(N,0.,1).diagonal())
                    R=V.T@rho@V
                    tag=V.T@T@V
                    for t,p in zip(ts,P):
                        phases=np.exp(-1j*t*D)
                        b=(R*tag.T)*np.outer(phases,phases.conj())
                        check(b.sum(),c*s*delta*p)
                        counter+=1
    print('Physical checks across both signs, both settings and three input strengths:',counter)
    print('Tag tracial, every pair has charge one. Timed two-cell law recovered.')
    for N in [1,2,7,16]:
        for g,v in [(1.,.3),(1.,1.),(1.,1.1)]:
            E,w=modes(N,g,v)
            # Orthogonal eigenmodes give an independent time-average formula.
            i=2*N+2
            H=np.diag(np.array([g,v]*N+[g]),1); H+=H.T.copy()
            val,V=np.linalg.eigh(H)
            U=(1j**np.arange(i))[:,None]*V
            C=np.diag(np.array([0.,0.]+[1.,0.]*(N-1)+[1.]),1)
            C-=C.T.copy()
            avg=(U@np.diag(np.diag(U.conj().T@C@U))@U.conj().T)[0,1]
            check(avg,mean(N,g,v))
    print('12 independent long-time means agree.')
if __name__=='__main__':physical()
