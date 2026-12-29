"""One-stream matrix estimates. Deterministic small-device tests, not path data."""
import numpy as np
from numpy.linalg import eigh, eigvalsh, norm, solve
rng = np.random.default_rng(37707)
tol = 3.e-8


def tr(x):
    return np.trace(x).real


def sym(x):
    return (x+x.conj().T)/2


def rand(d):
    return (rng.normal(size=(d,d))+1j*rng.normal(size=(d,d)))/np.sqrt(2*d)


def sup(d,fn):
    return np.column_stack([fn(e.reshape(d,d)).ravel() for e in np.eye(d*d)])


def block(a,b):
    z = np.zeros((len(a),len(b)),complex)
    return np.block([[a,z],[z.T,b]])


def basis(d):
    for i in range(d):
        e = np.zeros((d,d),complex)
        e[i,i]=1
        yield e
        for j in range(i):
            for v in (1,1j):
                e = np.zeros((d,d),complex)
                e[i,j]=v
                yield sym(e)*np.sqrt(2)


def model(kind,trial):
    # Return rho, no-event generator matrix R, list of J_i on observables.
    d = 2 + trial%2
    if kind == 'tracial':
        I = np.eye(d)
        h = sym(rand(d))
        U = np.linalg.qr(rand(d))[0]
        u = rng.uniform(.01,2.)
        H = sup(d,lambda x: x-1j*(h@x-x@h)-u*(U.conj().T@x@U-x))
        a = sym(rand(d))
        k = [.3*I+.22*a/norm(a)]
        a = sym(rand(d))
        k.append(.3*I+.22*a/norm(a))
        k.append(I-sum(k))
        J = []
        for z in k:
            w,v = eigh(z)
            assert min(w)>0
            M=(v*(np.sqrt(w)*np.exp(1j*rng.normal(size=d))))@v.conj().T
            J.append(sup(d,lambda x:M.conj().T@x@M))
        return I/d,H,J,None
    if kind == 'singular':
        d=3
    p=rng.uniform(.2,1,d)
    rho=np.diag(p/p.sum())
    h=np.diag(rng.normal(size=d))
    u=rng.uniform(.1,.8)
    Q=np.linalg.qr(rand(d))[0]
    sig=[]
    for j in range(2):
        m=rand(d)
        if kind=='singular':
            m=Q[:,:2]@m[:2]
        sig.append(m@m.conj().T)
    sig=[s/tr(sum(sig)) for s in sig]
    k=[2*s/np.add.outer(np.diag(rho),np.diag(rho)) for s in sig]
    K=sum(k)
    I=np.eye(d)
    H=sup(d,lambda x:(K@x+x@K)/2-1j*(h@x-x@h)-u*(np.trace(rho@x)*I-x))
    J=[sup(d,lambda x:ki*np.trace(si@x)/tr(si)) for ki,si in zip(k,sig)]
    assert norm(K@rho-rho@K)>1e-8
    return rho,H,J,(h,u,K)


def device(kind,trial):
    rho,H,J,aux=model(kind,trial)
    d=len(rho)
    if kind=='sectors':
        # Two invariant sectors and a different last-label distribution in each.
        r,H2,J2,aux2=model('full',trial)
        rho=block(.4*rho,.6*r)
        def pair(Op,Op2):
            def fn(x):
                return block((Op@x[:d,:d].ravel()).reshape(d,d),
                             (Op2@x[d:,d:].ravel()).reshape(d,d))
            return sup(2*d,fn)
        J=[pair(j,j2) for j,j2 in zip(J,J2)]
        h,u,K=aux
        h2,v,K2=aux2
        G=block(1j*h-(u*np.eye(d)+K)/2,1j*h2-(v*np.eye(d)+K2)/2)
        add=pair(sup(d,lambda x:u*np.trace(rho[:d,:d]@x)*np.eye(d)/.4),
                 sup(d,lambda x:v*np.trace(r@x)*np.eye(d)))
        H=sup(2*d,lambda x:-G@x-x@G.conj().T)-add
        d*=2
    raw=[(j.conj().T@rho.ravel()).reshape(d,d) for j in J]
    assert abs(tr(sum(raw))-1)<tol
    for w,j in zip(raw,J):
        k=(j@np.eye(d).ravel()).reshape(d,d)
        assert norm(w-sym(k@rho))<tol
    l,P=eigh(sum(raw))
    keep=l>1e-10
    assert sum(keep)==d-(kind=='singular')
    l,P=l[keep],P[:,keep]
    om=np.diag(l)
    def red(a):
        return P.conj().T@a@P
    def bkt(x):
        return 2*x/np.add.outer(l,l)
    s=[red(w) for w in raw]
    R=[solve(H,j) for j in J]
    E=[red((r@np.eye(d).ravel()).reshape(d,d)) for r in R]
    def step(i,x):
        return red((R[i].conj().T@(P@x@P.conj().T).ravel()).reshape(d,d))
    assert norm(sum(E)-np.eye(len(l)))<tol
    for i,w in enumerate(s):
        assert norm(step(i,om)-w)<tol
    return om,bkt,s,E,step,max(eigvalsh(rho))/min(eigvalsh(rho))


def test(kind,trial):
    om,bkt,s,E,step,kappa=device(kind,trial)
    d,n=len(om),len(E)
    labels=range(n)
    def dot(a,b):
        return tr(om@a.conj().T@b)
    def norm2(a):
        return dot(a,a)
    def transfer(a):
        x=(om@a+a@om)/2
        return bkt(sum(step(i,x) for i in labels))
    base=list(basis(d))
    base=[a/np.sqrt(norm2(a)) for a in base]
    T=np.array([[dot(a,b) for b in map(transfer,base)] for a in base])
    assert norm(T[:,0]-np.array([dot(a,transfer(base[0])) for a in base]))<tol
    eig,U=eigh(np.eye(d*d)-T.T@T)
    assert -tol<eig[0]<tol
    zero=eig<1.e-10
    assert sum(zero)==1+(kind=='sectors')
    gamma=1/np.sqrt(min(eig[~zero]))
    proj=U[:,zero]@U[:,zero].T
    a=10. if kind=='tracial' else 4+(6+kappa)*gamma
    C=29+2*a*a
    t=[.125,.02,.005,1/C][trial%4]
    # A fixed table with two-label memory and time-dependent online updates.
    history={(i,i):w for i,w in enumerate(s)}
    prev=old=0.
    for m in range(12):
        X=sum(history.values())
        A=bkt(X)
        x=np.sqrt(norm2(A))
        L=transfer(A)
        defect=x*x-norm2(L)
        assert defect>-tol
        u=np.sqrt(max(0.,defect))
        U=sum(w*b for w,b in zip(proj@[dot(b,A) for b in base],base))
        assert min(eigvalsh(U))>-tol
        assert np.sqrt(norm2(A-U))<=gamma*u+tol
        assert max(norm(U@e-e@U) for e in E)<tol
        V=0.
        B=[0. for j in labels]
        aft={}
        for (k,i),state in history.items():
            q=rng.dirichlet(np.ones(n))
            if m%3==0:
                q=np.array([tr(state@e)/tr(state) for e in E])
            for j in labels:
                score=2*q[j]-q@q-(i==j)
                updated=step(j,state)
                B[j]+=score*state
                V+=score*updated
                aft[i,j]=aft.get((i,j),0.)+np.exp(t*score)*updated
        v=tr(L@V)
        lead=sum(dot(bkt(b),e@A) for b,e in zip(B,E))
        assert abs(v-lead)<=4*x*u+tol
        assert v<=a*x*u+x*old+6*t*x*prev+tol
        nxt=sum(aft.values())
        z2=norm2(bkt(nxt))
        assert z2<=(1+15*t*t)*x*x-defect+2*t*v+tol
        assert z2+.5*u*u+6*t*t*x*x<=(1+C*t*t)*(x*x+.5*old*old+6*t*t*prev*prev)+tol
        assert np.log(tr(nxt))<=(m+1)*C*t*t/2+tol
        prev,old,history=x,u,aft
    return tr(nxt)


if __name__=='__main__':
    assert __debug__
    for kind in ('tracial','full','singular','sectors'):
        a=[test(kind,t) for t in range(40)]
        print('%s: 40 devices x 12 updates. Mean final exponential moment %.7f'
              %(kind,np.mean(a)))
    print('1920 weighted updates. All checks passed. Tolerance 3e-8.')
