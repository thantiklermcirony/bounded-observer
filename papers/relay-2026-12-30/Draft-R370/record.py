"""R370. Closed finite registers. Python + NumPy. No hardware, no input files."""
from math import log, log2, cos, sin, sqrt, pi, factorial
from itertools import product
import numpy as np

I=np.eye(2,dtype=complex)
X=np.array([[0,1],[1,0]],complex)
Y=np.array([[0,-1j],[1j,0]],complex)
Z=np.diag([1.,-1.]).astype(complex)
N=(I-Z)/2
P=(I,X,Y,Z)
tol=1e-10
rng=np.random.default_rng(370)

def tensor(*ops):
    out=np.eye(1)
    for op in ops:
        out=np.kron(out,op)
    return out

def unitary(H,t):
    v,W=np.linalg.eigh(H)
    return (W*np.exp(-1j*t*v))@W.conj().T

def dot(A,B):
    return np.vdot(A,B).real/len(A)

def twirl(A,sites):
    n=len(sites)
    ops=[tensor(*q) for q in product(*[P if s else (I,) for s in sites])]
    out=sum(G@A@G for G in ops)/len(ops)
    x=1-dot(out,out)
    test=sum(dot(G@A-A@G,G@A-A@G) for G in ops)/(2*len(ops))
    assert abs(x-test)<tol
    return out

def experiment(H,S,t,T):
    # Last qubit is L and the preceding factors are its complement.
    n=len(H).bit_length()-1
    U,V=unitary(H,t),unitary(H,T-t)
    A=U@S@U.conj().T
    B=V.conj().T@S@V
    mid=(1-dot(A,S))/2
    m=np.trace(S).real/len(S)
    part=twirl(A,[False]*(n-1)+[True])
    local=twirl(A,[True]*(n-1)+[False])
    assert np.linalg.norm(twirl(S,[True]*(n-1)+[False])-m*np.eye(len(S)))<tol
    x=1-dot(part,part)
    ell=dot(local,local)
    D=np.mean(abs(np.linalg.eigvalsh(local)))
    assert abs(D-max(abs(m),sqrt(max(ell-m*m,0))))<tol
    assert D<=abs(m)+min(x,2*min(mid,1-mid))+tol
    assert ell<=D+tol and D*D<=ell+tol
    c0,c,cl=dot(A,B),dot(part,B),dot(local,B)
    for q,z in ((c,x),(cl,1-ell)):
        delta=c0-q
        assert z*z-(1+delta**2-q*q)*z+delta**2<tol
        assert abs(1-z-q)<=sqrt(max(0,2*(1-c0)))+tol
    if abs(c0-1)<1e-12:
        assert abs(1-c-x)<tol and abs(cl-ell)<tol
    return np.array([mid,c0,c,cl,x,ell,D]),A,B

def shown(name,x):
    print('%-14s'%name,*['%.7f'%(0 if abs(v)<1e-12 else v) for v in x])

def finite(a,b):
    nr=50000
    eps=.01
    r=sqrt(2*log(6/eps)/nr)
    print('Simulated counts, separate 99%% sets, %d per menu, radius %.7f'%(nr,r))
    regions=[]
    for name,z in [('swap',a),('conditional',b)]:
        counts=rng.binomial(nr,np.clip((1+z[1:4])/2,0,1))
        base,c,cl=2*counts/nr-1
        slack=r+sqrt(max(0,2*(1-base+r)))
        lo,hi=sqrt(max(0,cl-slack)),sqrt(min(1,cl+slack))
        assert lo-tol<=z[-1]<=hi+tol
        regions.append((lo,hi))
        print(name,'agreements',*counts,'bias interval [%.6f, %.6f]'%(lo,hi))
    assert regions[0][0]>regions[1][1]

def copy():
    # Controlled X writes without changing the initial pointer sign.
    e,f=.10,.20
    rho=tensor(I/2,np.diag([1-e,e]),np.diag([1-f,f]))
    H=tensor(N,I-X,I)+tensor(N,I,I-X)
    U=unitary(H,pi/2)
    out=U@rho@U.conj().T
    S=tensor(Z,I,I)
    assert np.linalg.norm(U@S-S@U)<tol
    for Q,p in ((tensor(I,Z,I),e),(tensor(I,I,Z),f)):
        assert abs(np.trace(out@S@Q).real-(1-2*p))<tol
    deficit=3+sum(p*log2(p) for p in np.linalg.eigvalsh(rho))
    h=lambda p:-p*log2(p)-(1-p)*log2(1-p)
    assert abs(deficit-(2-h(e)-h(f)))<tol
    print('Two imperfect copies, no pointer flips, exact entropy deficit %.9f bits'%deficit)

if __name__=='__main__':
    swap=sum(tensor(M,M) for M in P)/2
    S=tensor(Z,I)
    print('                 midflip c_free c_twirl_L c_twirl_rest x ell D')
    a,A,B=experiment(swap,S,pi/2,pi)
    b,G,H=experiment(tensor(Y,N),S,pi/2,pi)
    shown('swap',a)
    shown('conditional',b)
    assert np.linalg.norm(A-tensor(I,Z))<tol
    assert np.linalg.norm(G-tensor(Z,Z))<tol
    # Linear map basis on L, including nonunital operations.
    for i,j in product(range(4),repeat=2):
        def apply(M):
            v=M.reshape(2,2,2,2)
            return tensor(np.einsum('ba,iajb->ij',P[j],v)/2,P[i])
        assert abs(dot(B,apply(A))-dot(H,apply(G)))<tol
    print('All 16 transfer basis tests on L agree')
    finite(a,b)
    s=.31
    z,_,_=experiment(tensor(X,Z),S,s,.82)
    shown('retention',z)
    assert abs(z[4]-4*z[0]*(1-z[0]))<tol
    z,_,_=experiment(swap,S,s,.82)
    shown('partial swap',z)
    assert abs(z[-1]-2*z[0])<tol
    # Conditional swap when a third bit in the complement is one.
    z,_,_=experiment(tensor(N,swap),tensor(I,Z,I),pi/2,pi)
    shown('flag swap',z)
    assert abs(z[4]-z[-1])<tol and abs(z[-1]-.5)<tol
    G=tensor(X,Z,I)+tensor(I,X,Z)
    S3=tensor(Z,I,I)
    t=.10
    z,_,_=experiment(G,S3,t,pi/sqrt(2))
    shown('two links',z)
    caps=[2*t*(2*sqrt(2)*t)**(r-1)/factorial(r) for r in (2,3)]
    assert caps[1]<sqrt(z[4])<caps[0]
    print('sqrt(x) %.8f, caps r=2 %.8f and r=3 %.8f'%(sqrt(z[4]),*caps))
    copy()
    for j in range(60):
        H=rng.normal(size=(8,8))+1j*rng.normal(size=(8,8))
        H=(H+H.conj().T)/5
        S=tensor(2*np.diag([int(k<=j%3) for k in range(4)])-np.eye(4),I)
        experiment(H,S,rng.random(),1+rng.random())
    print('60 random three-qubit checks including unequal pointer ranks passed.')
