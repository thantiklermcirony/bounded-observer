"""R277. Calibrated cancellation, anchors, trace web and delayed readout."""
import numpy as np
from itertools import product
dag=lambda x:x.conj().T
norm=np.linalg.norm
def unit(n,i=0):return np.eye(n,dtype=complex)[:,i]
def ket(n,i,j):return np.outer(unit(n,i),unit(n,j))
def psi(L,H):return sum(dag(k)@H@k for k in L)
def check(K):
    d=len(K[0][0])
    for L in K:assert norm(psi(L,np.eye(d))-np.eye(d))<1e-11
def step(K,u,x):
    for a,y in u:x=K[a][y]@x
    return x
def span(K,f,B):return np.column_stack([step(K,u,f) for u in B])

def herm(d):
    for j in range(1,d):
        yield ket(d,j,j)
        for i in range(j):
            for w in (1,1j):
                M=w*ket(d,i,j)
                yield (M+dag(M))/np.sqrt(2)
def ops(K,S):
    """Select a minimal subset of real Gram readings completing the rank."""
    d=len(S)
    if d==1:return [],0,np.inf
    basis=list(herm(d))
    def col(H):
        z=np.concatenate([(H-psi(L,H)).ravel() for L in K])
        return np.r_[z.real,z.imag]
    D=np.stack([col(H) for H in basis],1)
    rank=lambda M:np.linalg.matrix_rank(M,tol=1e-10)
    h=len(basis)-rank(D)
    anchors=[]
    for j in range(d):
        for i in range(j+1):
            for phi in ([1] if i==j else [1,-1j]):
                fn=lambda H,i=i,j=j,phi=phi: (phi*(dag(S)@H@S)[i,j]).real
                D2=np.vstack([D,[fn(H) for H in basis]])
                if rank(D2)>rank(D):
                    anchors.append(fn)
                    D=D2
    assert len(anchors)==h
    return anchors,h,np.linalg.svd(D,compute_uv=False)[-1]

def certificate(K,T,f,B):
    check(K);check(T)
    d=len(B)
    S=span(K,unit(d),B);W=span(T,f,B)
    inv=np.linalg.inv(S);F=W@inv;G=dag(F)@F
    num=Z=raw=obs=0.
    for a,L in enumerate(K):
        for y,k in enumerate(L):
            E=T[a][y]@F-F@k
            raw+=norm(E)**2
            for j in range(d):
                c=np.r_[1,-(inv@k@S[:,j])]
                l=np.sum(abs(c));Z+=l*l
                X=np.column_stack([T[a][y]@W[:,j],W])
                dvec=X@c
                num+=norm(dvec)**2
                b=np.sqrt(abs(c)/l);a0=b*np.exp(1j*np.angle(c))
                assert abs(norm(a0)-1)+abs(norm(b)-1)<1e-11
                arm=(X*a0)@b
                obs+=l*l*norm(arm)**2
                assert norm(dvec-E@S[:,j])+norm(dvec-l*arm)<1e-10
    assert abs(num-obs)<1e-10
    anchors,h,sigma=ops(K,S)
    err=np.sqrt(num)*norm(inv,2)
    beta=norm([fn(G-np.eye(d)) for fn in anchors])
    b=(2*err/sigma)**2
    delta=(b+np.sqrt(b*b+4*(b+(beta/sigma)**2)))/2
    assert raw<=err**2+1.e-12 and norm(G-np.eye(d))<=delta+1.e-11
    return num/Z,Z,err,h,sigma,beta,delta,F

def fork(q,t):
    p=(1+t)/2
    return [[np.sqrt(p)*ket(3,1,0),np.sqrt(1-p)*ket(3,2,0),
             np.sqrt(1-q)*ket(3,1,1),np.sqrt(1-q)*ket(3,2,2),
             np.sqrt(q)*ket(3,0,1),np.sqrt(q)*ket(3,0,2)]]
B=[(),((0,0),),((0,1),)]
def rotor(theta):
    c=np.cos(theta);s=np.sin(theta)
    return [[np.array([[c,-s],[s,c]]),np.zeros((2,2))],[ket(2,0,0),ket(2,0,1)]]
def quiet():return [[np.eye(1),np.zeros((1,1))] for _ in range(2)]

def fork_checks():
    print("Fork. Holding the first probability at 0.8")
    print("  reset       h     sigma        p(click)    true ||G-I||_F    beta")
    for q,t in product([0.,1.e-5,.01,.2,1.],[-1.,-.6,0.,.6,1.]):
        K=fork(q,0.);T=fork(q,t)
        p,Z,e,h,s,beta,D,F=certificate(K,T,unit(3),B)
        if t==.6:print(f'{q:8.5f}      {h}   {s:9.6f}    {p:11.5g}        {norm(dag(F)@F-np.eye(3)):.6f}     {beta:.4f}')
        assert h==(q==0)
        assert abs(norm(T[0][0]@unit(3))**2-(1+t)/2)<1.e-12
        assert abs(p*Z-q*((np.sqrt(1+t)-1)**2+(np.sqrt(1-t)-1)**2)/2)<1.e-12
        if not q:assert abs(beta-abs(t)/2)<1e-12
        if q and t:assert p>0
    print('25 fork checks including both singular endpoints passed.')

def hidden():
    K=quiet()
    for n in (1,2,16,256,8192):
        t=np.pi/(2*n)
        T=rotor(t)
        p,Z,e,h,s,beta,D,F=certificate(K,T,unit(2),[()])
        assert abs(Z-10)<1.e-13 and h==D==0
        assert abs(e-2*np.sin(t/2))<1.e-13 and abs(p-e**2/10)<1.e-13
        x=np.linalg.matrix_power(T[0][0],n)@unit(2)
        assert abs(norm(T[1][1]@x)-1)<1.e-10
        U=[()]+[((a,y),) for a,y in product(range(2),repeat=2)]
        X,Y=[span(rotor(u),unit(2),U) for u in (t,-t)]
        assert norm(dag(X)@X-dag(Y)@Y)<1.e-13
        print(f'{n:5d} turns     p(click)={p:11.5g}     final bit 1 certain')
    for t,k,r in product((1.e-7,.003,.1),range(1,60),[.0001,.01,.3,1.]):
        x=np.linalg.matrix_power(rotor(t)[0][0],k)@unit(2)
        z=np.diag([np.sqrt(r),1])@x
        a=abs(z[1])/norm(z)
        assert a<=k*2*np.sin(t/2)/np.sqrt(r)+1.e-10
        assert abs(a-abs(np.sin(k*t))/np.sqrt(r*np.cos(k*t)**2+np.sin(k*t)**2))<1.e-11
    print('708 rare record comparisons passed.')

def web():
    I=np.eye(3);X=np.diag([1,1,-1]);Y=np.diag([1,-1,-1])
    rng=np.random.default_rng(2770)
    U=[np.linalg.qr(rng.normal(size=(3,3))+1j*rng.normal(size=(3,3)))[0] for _ in range(2)]
    def A(x,y,j,M):return dag(U[y])@(M if j else I)@U[x]
    for M in (X,Y):
        for x,y,z,i,j in product(range(2),repeat=5):
            L=A(y,z,i,M)@A(x,y,j,M);R=A(x,z,i^j,M)
            D=L-R
            assert norm(D)<1.e-12
            assert abs(sum(a*b*np.trace(dag(u)@v) for a,u in [(1,L),(-1,R)]
                            for b,v in [(1,L),(-1,R)])-norm(D)**2)<1.e-12
    assert np.trace(X)==1 and np.trace(Y)==-1
    print('Two nodes, 64 composition tests passed. Loop traces +1 and -1.')

if __name__=='__main__':
    web();fork_checks();hidden()
