"""Controlled-unitary simulation of contact reuse. Supply the R22 directory."""
import sys,math
from pathlib import Path
sys.path.insert(0,str(Path(sys.argv[1]).resolve()))
from apparatus import np,adj,cell,site_words,check,operators,sp,it,pure
if not __debug__:raise RuntimeError('Enable assertions.')

def four(M):
    return np.exp(2j*np.pi*np.outer(np.arange(M),np.arange(M))/M)/math.sqrt(M)
H=np.array([[1.,1.],[1.,-1.]])/math.sqrt(2)
def branches(n):
    # Move the R22 cell to the flip eigenbasis and strip off its address preparation.
    M=n*(n-1)
    D=len(site_words(n,n))
    U=cell(n,n)
    flip=np.kron(np.eye(M//2),H)
    start=np.kron(four(M//2),np.eye(2))
    A=np.kron(flip,np.eye(D))@U@np.kron(adj(start)@flip,np.eye(D))
    V=np.array([A[i*D:(i+1)*D,i*D:(i+1)*D] for i in range(M)])
    check(A,sp.block_diag(V).toarray())
    check(adj(V)@V,np.broadcast_to(np.eye(D),V.shape))
    vx=V.reshape(M,-1)
    assert np.linalg.matrix_rank(vx)==M
    cold=operators(n,n)[1].reshape(M,-1)
    check(adj(cold)@cold,adj(vx)@vx/M)
    return V

def compare(V):
    M,d,_=V.shape
    # A maximally entangled observer reference retained at each use.
    # Each output x_i is the normalized vectorization of V_i.
    X=V.reshape(M,d*d).T/math.sqrt(d)
    P=X@adj(X)/M
    Y=np.kron(X,X)
    # Each initial and final control gives one Kraus trajectory.
    weights=abs(four(M)).reshape(-1)**2/M
    out=(Y*weights)@adj(Y)
    check(out,np.kron(P,P))
    assert np.linalg.matrix_rank(adj(Y)@Y)==M*M
    return np.linalg.norm(out-np.kron(P,P))
def steps(V,state,transition,T):
    # Carry a single environment through T contacts on T new inputs.
    # A[environment, incoming environment, outputs so far].
    m,d,_=V.shape
    A=(np.eye(m,dtype=complex)/math.sqrt(m))[:,:,None]
    for t in range(T):
        if t:A=np.einsum('ij,jab->iab',transition,A)
        A=np.einsum('iab,ic->iabc',A,V@state).reshape(m,m,-1)
    K=A.reshape(m*m,-1).T
    return K@adj(K)
def trial(V):
    words=site_words(2,2)
    e=np.eye(3)
    a=e[words.index((1,1))]
    b=(e[words.index((0,2))]+e[words.index((2,0))])/math.sqrt(2)
    c=(e[words.index((0,2))]-e[words.index((2,0))])/math.sqrt(2)
    Q=np.column_stack([-1j*a,c])
    check(V@b,Q.T)
    for T in (2,3):
        q=Q
        for _ in range(T-1):q=np.kron(q,Q)
        for fname,U in [('same',np.eye(2)),('turned',H)]:
            x=adj(q)@steps(V,b,U,T)@q
            check(x.trace(),1.)
            print(T,fname,'rank',np.linalg.matrix_rank(x),'diagonal',np.round(np.real(x.diagonal()),5).tolist())
            if T==2 and fname=='same':check(x,np.diag([.5,0.,0.,.5]))
            if T==2 and fname=='turned':check(x,np.eye(4)/4)
            if T==3 and fname=='turned':
                check(x.diagonal(),np.ones(8)/8)
                Z=np.diag([1.,-1.]);X=np.array([[0.,1.],[1.,0.]])
                test=np.kron(Z,np.kron(X,Z))
                check(x,(np.eye(8)+test)/8)
                good=(np.eye(8)+test)/2
                check(np.trace(good@x),1.)
                check(np.trace(good)/8,.5)
                print('Outer parity predicted by middle phase: reused 1, fresh 1/2')
for n in [2,3,4]:
    V=branches(n)
    if n<4: assert compare(V)<1.e-10
    print('n',n,'one-step rank',len(V),'two-step rank',len(V)**2)
    if n==2:trial(V)
M=61*60
print('61 sites, 249 contacts. Bits for cells plus sampler and bit: %.4f -> %.4f'%tuple(t*math.log2(M)+math.log2(122) for t in (249,125)))
