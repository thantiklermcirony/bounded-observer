"""Reconstruct a permanent threshold and a cycle from two-branch Gram data."""
from itertools import product
from fractions import Fraction as F
from math import pi,ceil,sqrt
import numpy as np
from scipy.linalg import schur

def adj(m):return m.conj().T
def gram(m):return adj(m)@m
def close(a,b,tol=2e-8):
    if not np.allclose(a,b,rtol=0,atol=tol):raise AssertionError(np.max(np.abs(a-b)))

def modes(K):
    w,v=np.linalg.eigh(K)
    if w.min() < -1e-9: raise ValueError('negative')
    use=w>1e-10
    y=np.sqrt(w[use,None])*adj(v[:,use])
    close(gram(y),K)
    return y

def polar(A):
    u,_,vh=np.linalg.svd(A,full_matrices=False)
    return u@vh

def stable(source,target):
    r=source.shape[0]
    R=target@np.linalg.pinv(source,rcond=1e-9)
    close(R@source,target)
    if r and np.max(np.abs(np.linalg.eigvals(R)))>1-1e-8:
        raise ValueError('persistent component')
    D=modes(np.eye(r)-gram(R)) if r else np.empty((0,0))
    return R,D

def reconstruct(G,K,steps=180):
    u,v=modes(K),modes(G-K)
    N=len(G)-1
    close(G[1:,1:],G[:-1,:-1])
    delta=K[1:,1:]-K[:-1,:-1]
    modes(delta)
    rp,dp=stable(u[:,1:],u[:,:N])
    rm,dm=stable(v[:,:N],v[:,1:])
    d=max(len(dp),len(dm))
    dp=np.pad(dp,((0,d-len(dp)),(0,0)))
    dm=np.pad(dm,((0,d-len(dm)),(0,0)))
    a=dp@u[:,1:];b=dm@v[:,:N]
    close(gram(a),delta);close(gram(b),delta)
    dm=polar(a@adj(b))@dm
    close(dp@u[:,1:],dm@v[:,:N])
    y=np.zeros((2*steps,d,N+1),complex)
    for j in range(steps):
        y[steps+j]=dp@u
        y[steps-1-j]=dm@v
        u,v=rp@u,rm@v
    close(y[1:,:,1:],y[:-1,:,:-1])
    plus=gram(y[steps:].reshape((-1,N+1)))
    minus=gram(y[:steps].reshape((-1,N+1)))
    close(plus+gram(u),K)
    close(minus+gram(v),G-K)
    return y,max(np.trace(gram(u)).real,np.trace(gram(v)).real)

def periodic(G,K):
    # Uniform grid plus rounded atoms of residual. Return the actual marked orbit.
    N=len(G)-1
    floor=np.linalg.eigvalsh(G)[0]*.98
    assert floor>1e-7
    L=max(2*N+1,ceil(pi*(1-floor)*N*(N+1)/floor)+1)
    X=modes(G-floor*np.eye(N+1))
    U=polar(X[:,1:]@adj(X[:,:-1]))
    close(U@X[:,:-1],X[:,1:])
    form,v=schur(U,output='complex')
    w=np.diag(form)
    close(adj(v)@U@v,np.diag(w))
    masses=np.full(L,floor/L)
    for phase,mass in zip(w,abs(adj(v)@X[:,0])**2):
        masses[round(np.angle(phase)*L/(2*pi))%L]+=mass
    z=np.exp(2j*pi*np.arange(L)/L)
    for j in range(1,N+1):
        error=G[0,j]-np.dot(masses,z**j)
        masses+=2*(error*z**(-j)).real/L
    assert min(masses)>0
    T=np.column_stack([np.sqrt(masses)*z**j for j in range(N+1)])
    close(gram(T),G)
    # Compare the two branch spans before extending the isometry on unused levels.
    Z=np.vstack((modes(K),modes(G-K)))
    W=Z@np.linalg.pinv(T)
    close(W@T,Z)
    close(W@(z[:,None]**L*T),Z,2e-7)
    close(gram((W@T)[:len(modes(K))]),K)
    return L,min(masses)

def finite_data():
    checked=0
    for N in range(1,5):
        for word in product(range(3),repeat=N+1):
            G=np.eye(N+1);K=np.diag(np.array(word)/2)
            try:
                y,left=reconstruct(G,K,steps=N+4)
                assert list(word)==sorted(word) and left<1e-9
            except ValueError as e:
                assert 'negative' in str(e) and list(word)!=sorted(word)
            checked+=1
    print("All",checked,"diagonal windows of 2 to 5 readings classified.")
    K=np.diag([.25,.5,.75])
    G=np.eye(3)
    reconstruct(G,K)
    K[0,1]=K[1,0]=-.2
    K[1,2]=K[2,1]=.2
    modes(K);modes(G-K)
    D=K[1:,1:]-K[:-1,:-1]
    x=np.array([1,-1])/sqrt(2)
    close(x@D@x,-.15)
    assert F(1,4)-F(2,5)==-F(3,20)
    print("Marginals 1/4, 1/2, 3/4. Coherent test 23/40 -> 17/40, difference -3/20.")
    K=np.ones((3,3))/4
    try:reconstruct(G,K)
    except ValueError as e:assert str(e)=='persistent component'
    else:raise AssertionError('missed invariant line')
    print("Flat positive branch (rank one), full rank total: invariant obstruction found.")
    for eps in [.1,.01,.001]:
        A=(1-eps)*K+eps*np.diag([.25,.5,.75])
        y,left=reconstruct(G,A,steps=90)
        print("Strict repair at",eps,"remaining tail trace",f"{left:.6f}")
    rng=np.random.default_rng(15361)
    total=0
    for N in range(1,8):
        for rep in range(8):
            a=rng.normal(size=(20,3))+1j*rng.normal(size=(20,3))
            a/=np.linalg.norm(a)
            b=np.stack([np.pad(a,((j,N-j),(0,0))) for j in range(N+1)],axis=-1)
            g=gram(b.reshape((-1,N+1)))
            k=gram(b[10:].reshape((-1,N+1)))
            y,left=reconstruct(g,k,steps=360)
            assert left<1e-7,left
            period,minimum=periodic(g,k)
            total+=1
    print(total,"complex examples. Both shift tails and periodic spectra reconstructed.")

if __name__=="__main__":finite_data()
