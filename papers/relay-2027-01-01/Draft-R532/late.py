"""Finite controls for Late.md and Trial.md. Synthetic data only."""
import itertools as it
import numpy as np
rng=np.random.default_rng(532)
tol=1e-8

def rand(k,l):
    return rng.normal(size=(k,l))+1j*rng.normal(size=(k,l))

def fn(M,f):
    t,U=np.linalg.eigh((M+M.conj().T)/2)
    return (U*f(t))@U.conj().T

def inv(t):
    x=t.copy()
    live=x>1e-11
    x[live]=1/np.sqrt(x[live])
    x[~live]=0
    return x

def tr(M):
    return np.trace(M).real

def psd(M):
    assert np.linalg.eigvalsh(M)[0]>-tol

def chi(n):
    return np.array([[1-2*((j&k).bit_count()%2) for j in range(n)] for k in range(n)])

def pgm(states):
    root=fn(sum(states),inv)
    M=[root@y@root for y in states]
    M[0]+=np.eye(len(root))-sum(M)
    for m in M:
        psd(m)
    return M

def check(n,d,amp):
    # Here n counts words, not bits.
    X=chi(n)
    P=rng.uniform(.65,1.2,n) if amp is None else np.ones(n)
    P=P/P.sum()
    delta=(1-max(abs(X[1:]@P)))/2
    I=np.eye(d)
    if amp is None:
        W=rand(d**4,3)
        rho=W@W.conj().T
        rho/=tr(rho)
        def obs(j):
            return fn(rand(d,d),np.sign)
    else:
        assert n==d
        psi=np.zeros(d**4,complex)
        psi[::(d**4-1)//(d-1)]=1/np.sqrt(d)
        rho=np.outer(psi,psi.conj())
        def obs(j):
            V=np.linalg.qr(I+amp*rand(d,d))[0]
            return V@np.diag(X[j])@V.conj().T
    A,B,C,Z=[np.array([obs(i) for i in range(n)]) for _ in range(4)]
    a,b,c=[np.einsum('xs,sij->xij',X,M)/n for M in (A,B,C)]
    for m in (a,b,c):
        assert np.allclose(sum(m@m),I)
    def tensor(A,B,C):
        return np.kron(np.kron(A,B),C)
    def reduceV(M):
        return np.einsum('ij,jkil->kl',M,rho.reshape(d**3,d,d**3,d))
    K=np.array([tensor(*u) for u in zip(a,b,c)])
    D=np.array([fn(k,np.abs) for k in K])
    psd(np.eye(d**3)-sum(D))
    psd(sum(D@D)-4*sum(D)+3*np.eye(d**3))
    def pair(R,V):
        return tr(reduceV(R)@V)
    Q=(X*P)@Z.reshape(n,d*d)
    h=np.array([pair(k,q.reshape(d,d)) for k,q in zip(K,Q)])
    F=X@h
    direct=np.zeros(n)
    for s,t,u in it.product(range(n),repeat=3):
        y=reduceV(tensor(A[s],B[t],C[u]))
        for j in range(n):
            direct[s^t^u^j]+=P[j]*tr(y@Z[j])/n**2
    assert np.allclose(F,direct,atol=tol,rtol=0)
    r=sum(pair(x,I) for x in D)
    T=sum(pair(x@x,I) for x in D)
    w=F[0]
    assert r>1e-10 and w<=r+tol and T>=4*r-3-tol
    states=[reduceV((D[x]+s*K[x])/2) for x in range(n) for s in (1,-1)]
    for y in states:
        psd(y)
    M=pgm(states)
    J=np.array([[tr(y@m) for m in M] for y in states])
    f=r-J.trace()
    codes=np.array([s*row for row in X for s in (1,-1)])
    for j in range(n):
        bias=sum(codes[x,j]*tr(y@Z[j]) for x,y in enumerate(states))/r
        assert codes[:,j]@J@codes[:,j]/r >= bias*bias-tol
    assert delta*f <= (r*r-w*w)/(2*r)+tol
    g=np.array([pair(D[x]@D[x],M[2*x]+M[2*x+1]) for x in range(n)])
    G=g.sum()
    assert G>=T-f-tol and G>=1-max(4,1/delta)*(1-w)-tol
    assert d*np.mean(F*F)>=max(G+w-1,0)**3-tol
    if amp==0:
        assert np.allclose(g,1/n) and abs(G-1)<tol
    # Test the fresh-input bound on entangled conditional states.
    sub,all3=[],[]
    miss,reader,extra=0,0,0
    for u in range(n):
        if amp is None:
            W=rand(d**4,2)
            rho=W@W.conj().T
            rho/=tr(rho)
        else:
            rho=np.zeros_like(rho)
            i=u*((d**4-1)//(d-1))
            rho[i,i]=1
        L=(D[u]+K[u])/2
        psd(L-L@L)
        psd(D[u]@D[u]-L@L)
        sub.append(reduceV(L@L)/n)
        all3.append(reduceV(D[u]@D[u])/n)
        for j in range(n):
            R=(np.eye(d**3)+X[u,j]*sum(X[x,j]*K[x] for x in range(n)))/2
            psd(R-L)
            bad=(I-X[u,j]*Z[j])/2
            reader+=P[j]*(1-pair(R,I))/n
            extra+=P[j]*pair(L@L,bad)/n
            miss+=P[j]*(1-pair(R,I-bad))/n
    mode=pgm(sub)
    success=sum(tr(m@y) for m,y in zip(mode,all3))
    assert reader+extra <= miss+tol
    assert delta*(1-success) <= 2*(reader+extra)+tol
    return w,G,miss,success

def failures():
    for n in (2,4,8):
        X=chi(n)
        for j,s,t,d in it.product(range(n), repeat=4):
            rows=[]
            for x,b in it.product(range(n),[1,-1]):
                stored=b*X[x,j]
                honest=(b*X[x,s],X[x,t],X[x,s^t^j^d],b*X[x,j])
                fake=(b*X[x,s],X[x,t],X[x,s^t^j^d],stored)
                assert fake==honest
                rows.append((x,stored))
            assert len(set(rows))==2*n
        for m in (n//2,n):
            losses=sum(int(X[x,j]!=X[x%(n//2),j]) for x in range(n) for j in range(m))
            assert losses==(0 if m<n else n*m//4)
    print('preselected label and missing-direction controls passed')

if __name__=='__main__':
    for n,d,k in [(2,2,24),(4,2,24),(4,3,6),(8,2,4)]:
        for _ in range(k):
            check(n,d,None)
        print(f'{k} dense cases passed with {n} masks and local dimension {d}')
    for n in (2,4):
        for amp in [0,.001,.01,.04,.15]:
            w,g,p,f=check(n,n,amp)
            print(f'words={n} scale={amp:.3f} bias={w:.6f} common={g:.6f} joint loss={p:.6f} recover={f:.6f}')
    failures()
