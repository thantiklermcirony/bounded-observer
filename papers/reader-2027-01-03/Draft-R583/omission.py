"""Omitted-qubit algebras, a stationary ambiguity and the transverse timing experiment."""
import numpy as np
from itertools import product
from math import sin,sqrt
I,X,Y,Z=np.eye(2),np.array([[0,1],[1,0]]),np.array([[0,-1j],[1j,0]]),np.diag([1.,-1.])
P=(I,X,Y,Z)
def kron(*args):
    z=1.
    for a in args:z=np.kron(z,a)
    return z
def evolution(H,t):
    e,v=np.linalg.eigh(H)
    return (v*np.exp(-1j*e*t))@v.conj().T
def base(n,c=1/3,q=1/5):
    zz=sum(kron(*[Z if j in (i,i+1) else I for j in range(n)]) for i in range(n-1))
    H=-zz
    w=q**((np.diag(H)+n-1)/2)
    tau=np.diag(w/w.sum())
    rho=tau@(np.eye(2**n)+c*kron(*([X]*n)))
    assert np.linalg.norm(H@rho-rho@H)<1.e-12
    assert np.linalg.eigvalsh(rho).min()>0
    return H,rho,tau
def rank(vectors):
    return np.linalg.matrix_rank(np.array(vectors).reshape(len(vectors),-1),tol=1.e-9)
def block_rank(H):
    # First two derivatives of every accessible letter after omitting the first spin.
    d=len(H)//2
    terms=[I]
    for a in range(d):
        for b in range(d):
            x=kron(I,np.eye(d)[[a]].T@np.eye(d)[[b]])
            for _ in range(2):
                x=1j*(H@x-x@H)
                terms.extend(x.reshape(2,d,2,d).transpose(1,3,0,2).reshape(-1,2,2))
    piv=[]
    for t in terms:
        if rank(piv+[t])>len(piv):piv.append(t)
    return rank([a@b for a in piv for b in piv])
def algebra():
    cases=[kron(I,X)+kron(Z,I),kron(Z,Z)+kron(I,X),kron(Z,Z)+kron(Y,I),kron(Z,Z)+kron(Y,X)]
    assert [block_rank(H) for H in cases]==[1,2,4,4]
    print('Hidden algebra dimensions, isolated / axial / transverse / two axes: 1 2 4 4')
    for n in range(2,6):
        H,r,tau=base(n)
        size=2**n
        missing=0
        for a,b in product(range(size),repeat=2):
            if (a^b)==size-1:
                missing+=1
                assert r[a,b]!=0
            else:assert r[a,b]==tau[a,b]
        print('n=%d, invisible real dimension %d, one-flip parity %.8f'%(n,missing,np.trace((r-tau)@kron(*([X]*n))).real))
def history():
    rng=np.random.default_rng(583)
    def unit(d):
        m=rng.normal(size=(d,d))+1j*rng.normal(size=(d,d))
        return np.linalg.qr(m)[0]
    count=0
    for n in range(2,6):
        H,r,tau=base(n)
        for j in range(n):
            p=[j]+[i for i in range(n) if i!=j]
            def new(m):
                return m.reshape([2]*(2*n)).transpose(p+[x+n for x in p]).reshape(H.shape)
            model=new(H)
            D=new(r-tau)
            for _ in range(10):
                def protocol():
                    op=np.eye(len(H))
                    for _ in range(4):op=kron(I,unit(2**(n-1)))@evolution(model,rng.random())@op
                    return op
                a,b=protocol(),protocol()
                assert abs(np.trace(a@D@b.conj().T))<1e-11
                count+=1
    print(count,'coherent history pairs with every possible single site omitted passed')
def field():
    c=1/3
    checks=0
    for n in range(2,6):
        H,r,tau=base(n,c)
        O=kron(I,Y,*([X]*(n-2)))
        for e in [-.8,.02,.5,1.,2.]:
            A=H+e*kron(Y,np.eye(2**(n-1)))
            for t in [.03,.12,.45,.8,1.11]:
                U=evolution(A,t)
                seen=np.trace(O@U@(r-tau)@U.conj().T).real
                contrast=2*c*e*sin(t*sqrt(1+e*e))**2/(1+e*e)
                assert abs(seen-contrast)<1.e-11,(seen,contrast)
                assert abs(seen)<=2*c*abs(e)*t*t+1.e-13
                checks+=1
    print(checks,'transverse contrasts match')
    for t in [.5,.25,.125,.0625]:
        print('time %.4f, achieved fraction of quadratic ceiling %.9f'%(t,(sin(t*sqrt(2))/(t*sqrt(2)))**2))
    t=np.pi/(2*sqrt(2))
    print('Equal-strength pulse at %.9f gives contrast 1/3 for all n'%t)
if __name__=='__main__':
    algebra()
    history()
    field()
