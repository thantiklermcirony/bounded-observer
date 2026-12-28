"""Two-interval inversion from local probabilities. Synthetic controls."""
from itertools import product
from math import sqrt,pi
import numpy as np

rng=np.random.default_rng(362)
k=np.kron
I=np.eye(16)
h=np.array([[1.,1.],[1.,-1.]])/sqrt(2)


def unit(d):
    return np.linalg.qr(rng.normal(size=(d,d))+1j*rng.normal(size=(d,d)))[0]


def norm(x):
    return np.linalg.norm(x,2)


def check(x,y):
    assert np.max(abs(x-y))<1.e-9


def frame(vs):
    return np.array([np.outer(v.conj(),v).reshape(-1) for v in vs])


def menu():
    z,f=np.diag([1.,1.,0.,0.]),np.diag([0.,0.,1.,1.])
    sub=[k(x,y) for x,y in product([z,f],repeat=2)]
    ports=[I[:,np.diag(p)==1] for p in sub]
    q=ports[-1]
    local=k(h,np.eye(2))
    U=k(local,local)
    blocks=[unit(4),k(unit(2),np.eye(2)),k(np.eye(2),unit(2)),np.eye(4)]
    D=sum(o@b@o.T for o,b in zip(ports,blocks))
    V=D@U@D.conj().T
    pure=[*np.eye(2),np.array([1.,1.])/sqrt(2),np.array([1.,1j])/sqrt(2)]
    X=np.column_stack([k(x,y) for x,y in product(pure,repeat=2)])
    basis=frame(X.T)
    effects=[z]+[np.pad(np.outer(x,x.conj()),((2,0),(2,0))) for x in pure]
    masks=[k(a,b) for a,b in product([[1,0],[0,1],[1,1],[1,1j]],repeat=2)]
    mix=frame(masks)
    check(np.linalg.matrix_rank(mix),16)
    def transfer(W):
        return np.concatenate([p@W@q for p in sub],axis=1)
    T=transfer(U)
    check(T@T.conj().T,I/4)
    measured=[]
    for W in (U,V):
        S=W@q
        F=transfer(W)
        first=[]
        for e,g in product(effects,repeat=2):
            data=S.conj().T@k(e,g)@S
            prob=np.diag(X.conj().T@data@X).real
            first.append(prob)
            check(np.linalg.solve(basis,prob).reshape(4,4),data)
        second=[]
        for p in sub:
            out=[]
            for mask in masks:
                state=W@sum(z*a for z,a in zip(mask,sub))@S@X
                out.append(np.sum(abs(p@state)**2,axis=0))
            second.append(out)
            all_pairs=np.linalg.solve(mix,np.array(out))
            form=np.linalg.solve(basis,all_pairs.T).T.reshape(4,4,4,4).transpose(0,2,1,3).reshape(16,16)
            check(form,F.conj().T@W.conj().T@p@W@F)
        measured.append(np.r_[np.ravel(first),np.ravel(second)])
    check(*measured)
    print(len(measured[0]),"probabilities per apparatus, including 16 intermediate masks.")
    R=U@(I-2*sub[0])
    check(R@q,U@q)
    check(q.T@R@R@q,np.eye(4)/2)
    check(q.T@U@U@q,np.eye(4))
    print("One interval agrees. Two intervals give return 1 versus 1/4.")
    for j in range(40):
        eps=10.**(-3-j%7)
        A=unit(16)
        W=(A*np.exp(1j*eps*rng.uniform(-1,1,16)))@A.conj().T@V
        M=transfer(W)
        delta=max(2*norm(M-D@T),max(norm(M.conj().T@W.conj().T@p@W@M
                                       -T.conj().T@U.conj().T@p@U@T) for p in sub))
        e=4*delta
        assert e<1
        u=1-sqrt(1-e)
        a=e+(1+sqrt(1+e))*u
        b=2*(u+sqrt(delta))
        B=M@np.linalg.pinv(T)
        L,_,R=np.linalg.svd(B)
        F=L@R
        assert norm(B-F)<=u+1.e-10
        assert norm(W-F@U@F.conj().T)<=4*(2*a+b)+1.e-10
        assert norm(W-V)<=4*a+4*(2*a+b)+1.e-10
    print("40 perturbations, exact coverage s=1/2 and polar estimates checked.")


def mixed():
    t=pi/4
    def pair(s,alias=False):
        b=k(h,h)
        energies=np.array([2.,0.,0.,-2.])
        if alias:
            energies[0]+=2*pi/t
        return (b*np.exp(-1j*s*energies))@b.T
    check(pair(t),pair(t,True))
    first=pair(t)[:,3]
    x=abs(pair(t*sqrt(2))@first)**2
    y=abs(pair(t*sqrt(2),True)@first)**2
    assert max(abs(x-y))>.1
    print(f"Exact first wait alias, mixed wait maximum probability gap {max(abs(x-y)):.8f}.")


if __name__=="__main__":
    menu()
    mixed()
