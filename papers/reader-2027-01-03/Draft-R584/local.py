"""Finite controls for the bounded-order argument. Only deterministic local calculations."""
from itertools import product
from math import sqrt
import numpy as np

rng=np.random.default_rng(584805)
dag=lambda x:x.conj().T
op=lambda x:np.linalg.norm(x,ord=2)
R=np.array([[0.,0.],[1.,0.]])
N=R@dag(R)
I=np.eye(2)

def near(x,y=0,tol=2e-9):
    e=np.max(abs(np.asarray(x)-y))
    assert e<tol,e

def tensor(factors):
    u=np.array([1.])
    for f in factors:u=np.kron(u,f)
    return u

def slice_at(A,i,b,c):
    n=len(A).bit_length()-1
    u=A.reshape((2,)*(2*n))
    idx=[slice(None)]*(2*n)
    idx[i]=b
    idx[n+i]=c
    return u[tuple(idx)].reshape(len(A)//2,len(A)//2)

def tr(s,A):
    return s@np.diag(A)

def square(s,A):
    return s@np.sum(abs(A)**2,axis=0)

def weight1(s,A):
    return np.linalg.svd(A*s,compute_uv=False).sum()

def coeffs(A,n,q):
    basis=[I,(N-q*I)/sqrt(q*(1-q)),R/sqrt(1-q),dag(R)/sqrt(q)]
    # Tensor product expansion of a matrix into the four local basis elements.
    U=np.stack([x.ravel() for x in basis],axis=1)
    V=np.linalg.inv(U)
    z=A.reshape((2,)*(2*n)).transpose(sum(([j,n+j] for j in range(n)),[])).reshape((4,)*n)
    for _ in range(n):z=np.tensordot(z,V.T,axes=([0],[0]))
    return z

def makematrix(n,k,q):
    z=(N-q*I)/sqrt(q*(1-q))
    basis=(I,z,R,dag(R))
    H=np.zeros((2**n,)*2,complex)
    for x in product(range(4),repeat=n):
        if n-x.count(0)>k or x.count(2)!=x.count(3):continue
        H+=(rng.normal()+1j*rng.normal())*tensor([basis[j] for j in x])
    return (H+dag(H))/(1+op(H))

def check_active(n,k,q):
    H=makematrix(n,k,q)
    u=.24
    beta=.61
    total_drop=total_diff=0
    tests=0
    l=n-1
    s=tensor([[1-q,q]]*l)
    B=[slice_at(H,i,0,1)/beta for i in range(n)]
    d=[slice_at(H,i,1,1)-slice_at(H,i,0,0) for i in range(n)]
    for i in range(n):
        A=d[i]-u*np.eye(2**l)
        A2=A@A
        total_diff+=square(s,A)
        co=coeffs(A,l,q)
        near(square(s,A),np.sum(abs(co)**2))
        assert sqrt(tr(s,A2@A2).real)<=(15/q)**k*square(s,A)+1e-10
        assert sqrt(square(s,A))<=(15/q)**k*weight1(s,A)+1e-10
        h0=slice_at(H,i,0,0)
        h1=slice_at(H,i,1,1)
        W=B[i]
        near(s[:,None]*W,(q/(1-q))*W*s)
        P=np.zeros_like(W)
        J=np.zeros(l)
        infl=np.zeros(l)
        co=coeffs(W,l,q)
        terms=[]
        for v in product((0,2,3),repeat=l):
            if abs(co[v])<1e-13:continue
            assert v.count(2)==v.count(3)+1
            c=co[v]/sqrt((1-q)**v.count(2)*q**v.count(3))
            P+=c*tensor([{0:I,2:R,3:dag(R)}[b] for b in v])
            exponents=np.array([(b==3)-(b==2) for b in v])
            J+=(exponents==1)*abs(co[v])**2
            fc=c*sqrt(q*(1-q))**np.count_nonzero(exponents)
            infl+=abs(fc)**2*abs(exponents)
            terms.append((exponents,fc))
        total_drop+=square(s,W-P)
        Q=dag(P)@P+P@dag(P)
        for b in range(l):
            delta=tr(tensor([[1-q,q]]*(l-1)),slice_at(Q,b,1,1)-slice_at(Q,b,0,0))
            near(delta,(1-2*q)/(q*(1-q)**2)*J[b])
            assert infl[b]+1.e-12>=q**k*J[b]
            j=b+(b>=i)
            blocks=[I]*l
            blocks[b]=R
            E=tensor(blocks)
            C=slice_at(d[j],i-(i>j),0,0)
            K=slice_at(B[j],i-(i>j),0,0)*beta
            # Insert the compressed environment operators across the j split.
            p=2**b
            h=2**(l-b-1)
            def embed(M,local):
                return np.einsum('abcd,ij->aibcjd',M.reshape(p,h,p,h),local).reshape(2**l,2**l)
            det=h0@E-E@h1
            near(det,embed(C,R)-E@d[i]+embed(K,I-2*N))
            near(tr(s,dag(E)@embed(K,I-2*N)))
            near(tr(s,dag(W)@det),tr(s,dag(h0@W-W@h1)@E))
            tests+=1
        w=op(W)
        for _ in range(5):
            theta=rng.uniform(-np.pi,np.pi,l)
            psi=tensor([[sqrt(1-q),sqrt(q)*np.exp(1j*t)] for t in theta])
            a=[(v,c*np.exp(1j*v@theta)) for v,c in terms]
            near(np.vdot(psi,W@psi),sum(z for v,z in a))
            grad=sum([1j*z*v for v,z in a],np.zeros(l,complex))
            assert sum(abs(grad))<=2*k*(k+1)*w+1e-9
    assert total_drop<=k*(1-q)/beta**2*total_diff+1e-9
    return tests,total_drop

def full_pair():
    count=0
    for a,y,m,q in product((.37,.41,.48,.5),(.8,2.55,3.0),(2,4),(.25,.42)):
        p=np.sqrt([a,1-a])
        H=np.zeros((4,4))
        H[-1,-1]=(2*m-1)*y
        H[np.ix_([2,1],[2,1])]=y*((m-1)*I+np.outer(p,p))
        beta=y*sqrt(a*(1-a))
        omega=y*(1-2*a)
        D=[]
        for i in (0,1):
            b=slice_at(H,i,0,1)/beta
            near(b,R)
            h0=slice_at(H,i,0,0)
            h1=slice_at(H,i,1,1)
            near(h0@b-b@h1,omega*b*(1-2*i))
            near(b@b)
            near(dag(b)@b+b@dag(b),I)
            D.append(h1-h0)
        near(D[0],(m-1+a)*y*I)
        near(D[1]-D[0],omega*I)
        count+=1
    return count

if __name__=='__main__':
    jobs=[(n,k,q) for n in range(2,7) for k in range(2,n+1) for q in (.21,.34,.46)]
    results=[check_active(*x) for x in jobs]
    print('Charge-preserving matrix controls with moment and longitudinal checks',len(results))
    print('Conditional sign, Fourier influence and two-port detuning checks',sum(i for i,_ in results))
    print('Models with nonzero longitudinal exchange contributions',sum(x>1.e-10 for _,x in results))
    print('Two-qubit tilted and balanced pair controls',full_pair())
