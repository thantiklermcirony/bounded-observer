"""R273. Test the guard proof using ignored outcomes, common filters and shifts."""
import os
for name in ("OPENBLAS_NUM_THREADS","MKL_NUM_THREADS","OMP_NUM_THREADS"):os.environ[name]="1"
from math import sqrt
import numpy as np
from passive import adj,annihilator,check,launch,lift
from swap import swaps,moved
from tape import probe

def orbit(U,a,n):
    for i in range(n):
        yield a
        a=adj(U)@a@U

def taps(a,c):
    I=np.eye(len(a))
    z=2*adj(a)@a-I
    t=sqrt((1-c*c)/2)
    return ((1+c)/2*I,(1-c)/2*z,t*a,-t*adj(a))

def span(U,a,c):
    # Orthogonalize all chronological guard words, one layer at a time.
    d=len(U)
    rows=np.eye(d)[None]
    sizes=[1]
    for x in orbit(U,a,d*d//4+1):
        stack=np.concatenate([k@rows for k in taps(x,c)]).reshape(-1,d*d)
        _,s,v=np.linalg.svd(stack,full_matrices=False)
        r=sum(s>1.e-10)
        assert r%4==0 and r>=sizes[-1]
        rows=v[:r].reshape(r,d,d)
        if sizes[-1]==r:break
        sizes.append(int(r))
    else:raise AssertionError("no plateau")
    assert len(sizes)-1<=d*d//4
    def projection(X):
        b=rows.reshape(r,-1)
        return ((X.reshape(-1,d*d)@adj(b))@b).reshape(X.shape)
    check(projection(adj(U)@rows@U),adj(U)@rows@U)
    for w in rows:
        check(projection(w@rows),w@rows)
        check(projection(adj(w)),adj(w))
    return sizes

def update(rho,ops):
    return sum(k@rho@adj(k) for k in ops)

def weights(U,a,c,rho,G,T,h,w):
    # Prefix and suffix traced over without a measurement on any guard.
    ops=[U@k for k in taps(a,c)]
    r=rho.copy()
    for i in range(h):
        r=update(r,ops)
    f=G.copy()
    for i in range(T-h-w):
        f=update(f,[adj(k) for k in ops])
    v=np.linalg.matrix_power(U,w)
    f=adj(v)@f@v
    alpha=(1+c)/2
    return lambda X:alpha**(2*w)*np.trace(f@X@r@adj(X)).real

def readers(U,a,c,rho,G,T,starts,w):
    # Pool RAW weights, no per-window renormalization.
    tests=[weights(U,a,c,rho,G,T,h,w) for h in starts]
    def p(X):return np.mean([weight(X) for weight in tests])
    seq=list(orbit(U,a,w))
    eye=np.eye(len(U))
    eta=2*(1-c)/(1+c)
    def hole(b):
        return p(sqrt(eta)*sum(t*adj(x) for t,x in zip(b,seq)))
    def read(j,b,r,s):
        y=seq[j]
        L=sum(t*(-y@adj(x) if i<j else adj(x)@y-(i==j)*eye/2)
              for i,(t,x) in enumerate(zip(b,seq)))
        return p(r*eye+s*eta*L)
    return hole,read

def direct(U,c,T,h,rho,G):
    # Full Fock flight. Sum outside outcomes after interference inside the window.
    cols=launch(U,c,T)
    bins=1<<(2*T)
    D=sum(1<<(2*i) for i in range(3))
    k,sk=moved(D,0,1)
    l,sl=moved(D,2,1)
    def row(idx):
        m=(idx&((1<<(2*h))-1))+((idx>>(2*h))<<(2*h+6))
        X=cols[(m+(k<<(2*h)))::bins]
        Y=cols[(m+(l<<(2*h)))::bins]
        return (sl*Y-sk*X)/sqrt(2)
    return sum(np.trace(G@w@rho@adj(w)).real for w in map(row,range(1<<(2*T-6))))

def main():
    c=.25
    vac=np.diag([1.,0.,0.,0.])
    a=annihilator(2,0)
    hit=0
    for U in swaps():
        assert span(U,a,c)==[1,4,16]
        for h in (1,2):
            for r in [vac,np.eye(4)/4]:
                for G in [vac,np.eye(4)]:
                    b=np.array([-1.,0.,1.])/sqrt(2)
                    _,read=readers(U,a,c,r,G,6,[h],3)
                    check(read(1,b,0,1),direct(U,c,6,h,r,G))
                    hit+=1
    print(hit,'six-bin flights with prefix and suffix agreed with ignored-outcome recursion.')
    for U in swaps():
        result=probe(3,*readers(U,a,c,vac,vac,7,[2],3))
        m,eta,res,mom=result
        assert m==2
        check(eta,1.2)
        p=(1-c*c)/2  # occupation after a single ignored tap on vacuum
        predicted=2*eta**2*(p*(1-p))**2/(p*p+(1-p)**2)**2
        check(res[1],predicted if U[-1,-1]>0 else 0.)
        print('Vacuum at BOTH ends. Two guards each side. Residual %.6f.'%abs(res[1]))
    # Charge-zero labels exchange. Label 2 is never reached.
    a=np.kron(np.eye(3),annihilator(1,0))
    U=np.zeros((6,6),complex)
    for k,(dst,phase) in enumerate([(1,1),(0,-1),(2,1j)]):
        U[2*dst:2*dst+2,2*k:2*k+2]=np.diag([1,phase])
    sizes=span(U,a,c)
    assert sizes[-1]==12
    rho=np.diag([1.]+[0.]*5)
    G=rho.copy()
    T=24
    for starts in [[9],[10],[9,10],[9,10,11]]:
        hole,read=readers(U,a,c,rho,G,T,starts,3)
        m,eta,res,mom=probe(3,hole,read)
        assert m==min(2,len(starts))
        check(eta,1.2)
        if m==1:check(mom[1],(-1)**starts[0])
        else:
            check(res[1],.72 if len(starts)==2 else .64)
            assert mom is None
        print('Origins',starts,'rank',m,'last residual %.6f'%abs(res[-1]))
    print('Full algebra dimensions',sizes,'pooled tests see two of three blocks.')
    # Check strict growth in multiple unrelated homogeneous samples.
    rng=np.random.default_rng(561)
    for n in range(1,5):
        a=annihilator(n,0)
        for _ in range(3):
            W=np.linalg.qr(rng.normal(size=(n,n))+1j*rng.normal(size=(n,n)))[0]
            assert span(lift(W),a,.45)==[4**i for i in range(n+1)]
    print('12 cyclic free examples reach all matrices in n taps.')
if __name__=='__main__':main()
