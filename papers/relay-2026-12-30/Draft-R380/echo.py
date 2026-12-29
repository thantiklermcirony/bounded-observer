"""Single recycled port. Exact windows, baseline families and negative controls."""
import os

for key in ("OPENBLAS_NUM_THREADS","MKL_NUM_THREADS","OMP_NUM_THREADS"):
    os.environ[key]="1"

from fractions import Fraction as F
from math import sqrt
from itertools import product
import numpy as np

I = np.eye(2)
X = np.array([[0.,1.],[1.,0.]])
Y = np.array([[0.,-1.j],[1.j,0.]])
Z = np.diag([1.,-1.])
H = (X+Z)/sqrt(2)
rng = np.random.default_rng(380901)


def adj(a):
    return a.conj().swapaxes(-1,-2)


def check(a,b):
    assert np.max(np.abs(a-b))<1.e-9


def weights(K):
    return [F(2*(K-j),K*(K-1)) for j in range(1,K)]


def bound(d,K,L):
    return F(K*L-d*(K+L-1),d*(K-1)*(L-1))


def triangular(K):
    w=weights(K)
    assert sum(w)==1
    assert sum(j*p for j,p in enumerate(w,1))==F(K+1,3)
    return np.array([float(a) for a in w])


def check_port(U,K,L,full=False):
    # A single X readout. Compute all n and k directly with matrix powers.
    d=len(U)
    D=d//2
    A=np.kron(X,np.eye(D))
    check(adj(U)@U,np.eye(d))
    wk,wn=triangular(K),triangular(L)
    powers=[]
    p=np.eye(d)
    for k in range(1,K):
        p=U@p
        powers.append(p)
    powers=np.array(powers)
    V=A@powers
    stat=abs(np.trace(powers,axis1=1,axis2=2)/d)**2
    value=np.zeros(K-1)
    # Readout observable in the original frame for every spacing.
    J=np.broadcast_to(A,V.shape)
    gram=J.copy().astype(complex)
    for n,r in enumerate(wn,1):
        J=adj(V)@J@V
        C=np.trace(A@J,axis1=1,axis2=2)/d
        check(C.imag,0)
        value+=r*C.real
        gram+=J
        if full and n in (1,2,L-1):
            # Check physical +X probability after actual calls with the
            # trailing pulse omitted. Traces alone could hide an ordering bug.
            plus=(np.eye(d)+A)/2
            for k in (1,K//2,K-1):
                density=plus/D
                for j in range(n*k):
                    density=U@density@adj(U)
                    if (j+1)%k==0 and j+1<n*k:
                        density=A@density@A
                check(2*np.trace(plus@density)-1,C[k-1])
    check(np.sum(abs(gram)**2,axis=(1,2))/(d*L**2),(1+(L-1)*value)/L)
    check(np.trace(gram@V,axis1=1,axis2=2)/(d*L),np.trace(powers,axis1=1,axis2=2)/d)
    assert np.min(value-(L*stat-1)/(L-1))>=-1.e-9
    P=np.concatenate([np.eye(d)[None,:,:],powers]).reshape(K,-1)
    G=P@adj(P)/d
    check(np.sum(abs(G)**2)/K**2,(1+(K-1)*(wk@stat))/K)
    assert np.linalg.matrix_rank(G,tol=1.e-7)<=d
    assert wk@stat >= (K-d)/(d*(K-1))-1.e-9
    assert wk@value >= float(bound(d,K,L))-1.e-9
    return wk@value


def family(replace,angle):
    # R379 four-call exact families. Port first, then the hidden cells.
    if not replace:
        swap=np.eye(4).reshape(2,2,2,2).swapaxes(0,1).reshape(4,4)
        R=H@np.diag([1,np.exp(1j*angle)])
        return np.kron(np.diag([1.,0.]),swap@np.kron(R,I))+np.kron(
            np.diag([0.,1.]),swap@np.kron(R@Z,I))
    rot=np.cos(angle)*I+1j*np.sin(angle)*(X+Y+Z)/sqrt(3)
    queue=np.zeros((32,32))
    for i,j,z in product(range(2),range(2),range(8)):
        queue[16*j+2*z+i,16*i+8*j+z]=1
    return np.kron(np.eye(16),rot)@queue


def independent():
    for dephase in (True,False):
        rho=(I+X)/2
        for k in (1,2,7):
            for _ in range(k):
                rho=np.diag(np.diag(rho)) if dephase else I*np.trace(rho)/2
            rho=X@rho@X
            check(rho,I/2)
    print("Fresh Z dephasing and fresh replacement: zero X contrast.")


def examples():
    count=0
    for replace in (False,True):
        d=32 if replace else 8
        vals=[check_port(family(replace,j*np.pi/16),3*d,3*d,j in (0,5,16))
              for j in range(17)]
        print("D=%d R379 family 17 variants: mean signal range %.8f to %.8f"%
              (d//2,min(vals),max(vals)))
    for D in (1,2,3,4,5,8):
        d=2*D
        for j in range(12):
            q,_=np.linalg.qr(rng.normal(size=(d,d))+1j*rng.normal(size=(d,d)))
            U=q if j%3 else q@np.diag(np.arange(d)%2*2-1)@adj(q)
            check_port(U,2*d,2*d+3,j==1)
            check_port(U,3*d,3*d,j==0)
            count+=1
    print(count,"seeded generic or degenerate unitaries, two windows each.")
    for D in (1,2,4,16):
        d=2*D
        K=3*d
        assert bound(d,K,K)==F(3*d+1,(3*d-1)**2)
        assert bound(d,2*d-1,2*d-1)<=0
        assert bound(d,2*d,2*d)==F(1,(2*d-1)**2)
        print("D=%d guaranteed signal %s, calls max %d mean %s, X gates max %d"%
              (D,bound(d,K,K),(K-1)**2,F((K+1)**2,9),K-2))


def controls():
    # A Bell-basis diagonal unitary averaged over independent phase labels.
    # Distinct phases assigned to each Bell vector and random permutations
    # are not needed. Use all phase tuples to check off-diagonal cancellation.
    bell=np.array([[1,0,0,1],[1,0,0,-1],[0,1,1,0],[0,1,-1,0]])/sqrt(2)
    for v in bell:
        check(v.reshape(2,2)@adj(v.reshape(2,2)),I/2)
    for j in range(1,7):
        phases=np.exp(2j*np.pi*np.array(list(product(range(7),repeat=4)))*j/7)
        check(adj(phases)@phases/len(phases),np.eye(4))
    print("No-pulse Bell basis: all six averaged dephasing-in-Bell maps checked.")
    for k,n in ((1,1),(1,8),(7,5),(3,12)):
        if n%2:
            U=np.kron(np.diag([1,np.exp(1j*np.pi/(2*k))]),I)
        else:
            # C and C exp(i theta Z) are Hermitian involutions.
            theta=np.pi/(2*n)
            def root(M):
                return (I+M)/2+np.exp(1j*np.pi/k)*(I-M)/2
            U=np.kron(np.diag([1,0]),root(X))+np.kron(
                np.diag([0,1]),root(X@np.diag(np.exp(1j*theta*np.array([1,-1])))))
        A=np.kron(X,I)
        V=np.linalg.matrix_power(A@np.linalg.matrix_power(U,k),n)
        check(np.trace(A@V@A@adj(V))/4,0)
    print("Four fixed spacing/repetition circuits defeated by explicit unitaries.")


def nontracial():
    w=weights(12)
    ret=sum(a*b for k,a in enumerate(w,1) for n,b in enumerate(w,1) if (k*n)%3==0)
    assert ret==F(57,121)
    assert (2*ret-1)*F(121,128)+F(7,128)==0
    # Basis order (+,0),(+,1),(-,0),(-,1). Cycle 0->2->3->0.
    V=np.eye(4)[:,[2,1,3,0]]
    A=np.diag([1,1,-1,-1])
    u=0
    for k,a in enumerate(w,1):
        for n,b in enumerate(w,1):
            W=np.linalg.matrix_power(A@np.linalg.matrix_power(V,k),n)
            initial=np.diag([121,7,0,0])/128
            u+=float(a*b)*np.trace(A@W@initial@adj(W))
    check(u,0)
    print("D=2 nontracial counterexample: return",ret,"biased bath signal 0.")


def primes():
    for p in (2,3,5,7,11):
        K=L=6*p
        w=weights(K)
        mean=sum(a*b for k,a in enumerate(w,1) for n,b in enumerate(w,1)
                 if n%2==0 and (n//2*k*k)%p==0)
        assert bound(2*p,K,L)<=mean<=F(3,2*p)
        if p<=5:
            # Relative K-th roots of unity kill every odd n for 1 <= k < K.
            S=np.roll(np.eye(p),1,axis=0)
            avg=0.
            for h,j in product(range(p),range(K)):
                phase=np.exp(2j*np.pi*j/K)
                Zp=np.diag(np.exp(2j*np.pi*h*np.arange(p)/p))
                U=np.kron(np.diag([1,0]),S)+np.kron(np.diag([0,1]),phase*Zp)
                avg+=check_port(U,K,L)/(K*p)
            check(avg,float(mean))
        print("Prime D=%d, phase and shift ensemble average %s"%(p,mean))


def weighted():
    # Optional protocol with one intermediate record and Pauli randomization.
    # Sum the finite random preamble exactly as a superoperator geometric
    # series by doubling, even for lengths too large to run in a laboratory.
    for D in (2,3,4):
        d=2*D
        K=L=3*d
        penalty=F((4*L-2)*(K+1),9)
        M=1
        while M*bound(d,K,L)**2<4*d*penalty**2:
            M*=2
        A=np.kron(X,np.eye(D))
        ident=np.eye(d)
        for turn in range(4):
            z=rng.normal(size=(d,d))+1j*rng.normal(size=(d,d))
            q,_=np.linalg.qr(z)
            v=q[:,0]
            rho=np.outer(v,v.conj())
            U=q if turn<2 else q@np.diag(np.exp(1j*np.arange(d)/M))@adj(q)
            kicks=[np.kron(P,np.eye(D)) for P in (I,X,Y,Z)]
            start=sum(P@rho@adj(P) for P in kicks)/4
            check(start,np.kron(I/2,np.trace(rho.reshape(2,D,2,D),axis1=0,axis2=2)))
            # Power the bath channel with the input qubit averaged to I/2.
            pieces=U.reshape(2,D,2,D).transpose(0,2,1,3).reshape(4,D,D)
            power=sum(np.kron(a,a.conj()) for a in pieces)/2
            mean=np.eye(D*D)
            r=1
            while r<M:
                mean=(mean+power@mean)/2
                power=power@power
                r*=2
            bath=mean@(2*start[:D,:D]).reshape(-1)
            bath=bath.reshape(D,D)
            # Remove roundoff accumulated over the very large M.
            bath=(bath+adj(bath))/2
            bath=bath/np.trace(bath)
            state=np.kron(I/2,bath)
            delta=np.linalg.norm(U@state@adj(U)-state,ord="nuc")
            assert delta <= sqrt(d/M)+1.e-9
            past=sum(s*((ident+s*A)/2)@state@((ident+s*A)/2) for s in (-1,1))
            check(past,state@A)
            stat=signal=0.
            Uk=ident
            for k,a in enumerate(triangular(K),1):
                Uk=Uk@U
                stat+=a*abs(np.trace(state@Uk))**2
                V=A@Uk
                signed=past
                cond=0.
                for n,b in enumerate(triangular(L),1):
                    signed=V@signed@adj(V)
                    cond+=b*np.trace(A@signed).real
                err=k*delta*(4*L-2)/3
                assert cond>=(L*abs(np.trace(state@Uk))**2-1)/(L-1)-err-1.e-9
                signal+=a*cond
            assert stat>=(K-d)/(d*(K-1))-1.e-9
            assert signal>=float(bound(d,K,L))-float(penalty)*delta-1.e-9
        print("D=%d weighted echo, preamble window %d, four tests passed."%(D,M))


if __name__=="__main__":
    assert __debug__
    independent()
    examples()
    controls()
    nontracial()
    primes()
    weighted()
    print("All checks passed. Floating matrix tolerance 1e-9.")
