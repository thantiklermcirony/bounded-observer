"""A boundary switch on a finite chain. Direct matrix and spin checks."""
from itertools import product
from math import pi
import numpy as np
from scipy.linalg import eigh, hessenberg
from scipy.sparse import eye, kron, csr_matrix
from scipy.sparse.linalg import expm_multiply

def chain(M,a):
    m=2*M-1
    freq=a+pi*np.arange(m)
    p=np.convolve(np.ones(M)/M,np.ones(M)/M)
    u=np.sqrt(p)
    v=u.copy()
    v[0]-=1
    R=np.eye(m)-2*np.outer(v,v)/(v@v)
    J=hessenberg((R*freq)@R.T)
    J=np.diag(np.diag(J))+np.diag(np.diag(J,1),1)+np.diag(np.diag(J,1),-1)
    w,b=eigh(J)
    np.testing.assert_allclose(w,freq,rtol=1e-11,atol=1e-10)
    np.testing.assert_allclose(b[0]**2,p,rtol=1e-8,atol=1e-11)
    assert abs(abs(J[0,1])-pi*np.sqrt((M**2-1)/6))<1e-9
    plus=J.copy()
    plus[0,:]=plus[:,0]=0.
    return plus,J

def spin_check(M,a):
    plus,J=chain(M,a)
    m=len(J)
    eyeport=np.eye(2)
    minus=np.diag([0.,1.])
    I=np.eye(2)
    lowering=np.array([[0.,1.],[0.,0.]])
    def place(op,i):
        factors=[I]*m
        factors[i]=op
        prod=np.array([[1.]])
        for block in factors:
            prod=np.kron(prod,block)
        return prod
    c=[place(lowering,i) for i in range(m)]
    spin=np.zeros((2<<m,2<<m))
    for i in range(m):
        ctrl=minus if i==0 else eyeport
        spin+=np.kron(ctrl,J[i,i]*(c[i].T@c[i]))
        if i+1<m:
            pair=c[i].T@c[i+1]
            spin+=np.kron(ctrl,J[i,i+1]*(pair+pair.T))
    cols=np.array([2**(m-i-1) for i in range(m)])
    E=np.kron(eyeport,np.eye(1<<m)[:,cols])
    reduced=np.kron(I-minus,plus)+np.kron(minus,J)
    np.testing.assert_allclose(spin@E,E@reduced,atol=1e-11)
    blank=np.kron(I,np.diag([1.]+[0.]*(m-1)))
    np.testing.assert_allclose(np.kron(I,c[0].T@c[0])@E,E@blank,atol=1e-11)
    flip=np.array([[0.,1.],[1.,0.]])
    np.testing.assert_allclose(np.kron(flip,np.eye(1<<m))@E,E@np.kron(flip,np.eye(m)),atol=1e-11)

def trajectory(M,flips,reads,T=.7):
    plus,J=chain(M,M)
    eig=[eigh(h) for h in (plus,J)]
    t=0.
    v=np.eye(len(J),dtype=complex)[:,0]
    port=0
    for t2,read in sorted([(x,False) for x in flips]+[(x,True) for x in reads]):
        w,B=eig[port]
        v=B@(np.exp(-1j*w*(t2-t))*(B.T@v))
        t=t2
        if read:
            v[0]=0
        else:
            port=1-port
    x=min(T,flips[1] if len(flips)>1 else T)-flips[0]
    miss=1-np.vdot(v,v).real
    assert -2e-10<=miss<=min(1.,((1+3*pi)/(M*x))**2)+2e-10
    return miss

def poisson(M,rate,T=.7,reads=9):
    plus,J=chain(M,M)
    m=len(J)
    im=eye(m,format='csr')
    def liou(h):
        return -1j*(kron(im,csr_matrix(h))-kron(csr_matrix(h.T),im))
    S=eye(m*m)
    from scipy.sparse import bmat
    G=bmat([[liou(plus)-rate*S, rate*S],[rate*S,liou(J)-rate*S]],format='csr')
    initial=np.zeros(2*m*m,dtype=complex)
    initial[0]=1.
    v=expm_multiply(G*T,initial)
    # The all-lit branch projects away the entire no-event component at T.
    for i in range(reads):
        if i:
            v=expm_multiply(G*((1-T)/(reads-1)),v)
        z=v.reshape(2,m,m)
        z[:,0,:]=0.
        z[:,:,0]=0.
        v=z.ravel()
    success=np.trace(z,axis1=1,axis2=2).sum().real
    miss=1-np.exp(-rate*T)-success
    assert -1e-10 < miss <= min(1-np.exp(-rate*T),2*rate*(1+3*pi)/M)+1e-10
    return miss

def false(M,reads):
    plus,J=chain(M,M)
    I=np.eye(len(J))
    w,B=eigh(np.block([[plus,I],[I,J]]))
    rows=[0,len(J)]
    def step(t):
        A=B[rows]
        return (A*np.exp(-1j*w*t))@A.T
    v=step(.7)[:,0]
    if reads>1:
        v=np.linalg.matrix_power(step(.3/(reads-1)),reads-1)@v
    p=1-np.vdot(v,v).real
    assert -2e-9<=p<=min(1.,2*(4+2*pi*pi)*2/M)+2e-9
    if reads==1:
        assert p <= 4/M**2+1e-10
    return p

if __name__=="__main__":
    np.random.seed(451)
    print("One excitation in a finite spin chain with a port at its end.")
    for M in (2,3,4):
        spin_check(M,M)
    print("Three full spin embeddings, nearest bonds, sign flip and site-zero readout agree.")
    n=0
    for M,flips,r in product((3,10,50,100),([.05],[.1,.58],[.12,.121,.19],[.1,.47,.59,.72,.87]),(1,10,100)):
        trajectory(M,flips,np.linspace(.7,1,r))
        n+=1
    print(n,"fixed histories and schedules passed.")
    print("Unit rate, T=0.7, gap M, closed coupling K=1. Joint miss or any false alarm.")
    print(" M    miss(1)    miss(9)  false(1)  false(65) false(4097)")
    for M in (3,6,12,24):
        y=[poisson(M,1.,reads=r) for r in (1,9)]
        z=[false(M,r) for r in (1,65,4097)]
        print(f"{M:2d} "+" ".join(f"{p:10.7f}" for p in y+z))
    print("Synthetic examples only. All tests passed.")
