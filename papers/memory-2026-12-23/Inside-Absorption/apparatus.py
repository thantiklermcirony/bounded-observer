"""Tests for the finite group, one-contact memory and autonomous hand.
Every number is computed. No hardware observations enter this script.
"""
import itertools as it
import math
from fractions import Fraction as F
import numpy as np
from scipy.linalg import expm
from scipy import sparse as sp
from scipy.sparse.linalg import expm_multiply
if not __debug__:raise RuntimeError('Enable assertions.')

def adj(m):return m.conj().swapaxes(-1,-2)
def check(x,y,eps=3e-10):np.testing.assert_allclose(x,y,atol=eps,rtol=eps)
def pure(v):return np.outer(v,v.conj())
def site_words(n,k):return [x for x in it.product(range(3),repeat=n) if sum(x)==k]
def layers(n,k):return list(range(k%2,min(k,2*n-k)+1,2))

def kernel(n,k):
    js=layers(n,k)
    d=n-k
    P=np.zeros((len(js),len(js)))
    for i,j in enumerate(js):
        up=((n-j)**2-d*d)/(4*n*(n-1))
        down=j*(j-1)/(n*(n-1))
        if up:P[i,i+1]=up
        if down:P[i,i-1]=down
        P[i,i]=1-up-down
    check(P.sum(1),1)
    return P

def testIntegers():
    rows=0
    span=0.
    for n in range(2,81):
        m=n*(n-1)
        for k in range(2*n+1):
            js=layers(n,k)
            w=[math.comb(n,j)*math.comb(n-j,(k-j)//2) for j in js]
            a=[((n-j)**2-(n-k)**2)//4 for j in js]
            b=[j*(j-1) for j in js]
            assert a[-1]==b[0]==0 and max(x+y for x,y in zip(a,b))<=m
            for i in range(len(js)-1):
                assert a[i]*w[i]==b[i+1]*w[i+1]
                cost=b[i]+abs(m-a[i]-b[i+1])+a[i+1]
                assert cost<=m-n+1
                rows+=1
            if n>=8:
                var=F(sum(j*z for j,z in zip(js,w)),n*sum(w))
                y=(math.sqrt(4-3*((n-k)/n)**2)-1)/3
                assert abs(float(var)-y)<=2/n+1e-14
                span=max(span,n*abs(float(var)-y))
    print('Exact adjacent count checks',rows,'through n=80, largest n times stationary error %.8f'%span)
    for n in (8,61,122):
        k=n if n==8 else 52*n//61
        j=np.array(layers(n,k))
        P=kernel(n,k)
        d=1-k/n
        y=(math.sqrt(4-3*d*d)-1)/3
        goal=math.ceil(math.log(1/n)/math.log(1-1/n))
        values=np.linalg.matrix_power(P,goal)@(j/n)
        assert max(abs(values-y))<=2/n+(1-1/n)**goal+1e-12
        print('n=%d T=%d, all starts [%.9f, %.9f], target %.9f, bound %.9f'%(n,goal,min(values),max(values),y,2/n+(1-1/n)**goal))

def operators(n,k,gamma=0.):
    # Apply the original exchange exp(-i pi V/2) after marking 20.
    # Outputs are the branch operators for (unordered pair, flag).
    words=site_words(n,k)
    num={q:i for i,q in enumerate(words)}
    d=len(words)
    b=np.zeros(9)
    b[[2,6]]=1/math.sqrt(2)
    a=np.eye(9)[4]
    U=expm(-.5j*math.pi*(np.outer(a,b)+np.outer(b,a)))
    U[abs(U)<1.e-14]=0
    blocks=[]
    for i,j in it.combinations(range(n),2):
        V=np.zeros((d,d),complex)
        tag=np.zeros(d,dtype=bool)
        for col,v in enumerate(words):
            x=3*v[i]+v[j]
            tag[col]=(x==6)
            for y in np.flatnonzero(U[:,x]):
                w=list(v)
                w[i],w[j]=divmod(y,3)
                V[num[tuple(w)],col]=U[y,x]
        check(adj(V)@V,np.eye(d))
        blocks.append(V*np.where(tag,gamma,1.))
        blocks.append(V*np.where(tag,math.sqrt(1-gamma**2),0.))
    blocks=np.array(blocks)/math.sqrt(math.comb(n,2))
    check(np.sum(adj(blocks)@blocks,axis=0),np.eye(d))
    return words,blocks

def effect(K,mask):
    return sum(adj(x[mask])@x[mask] for x in K)
def audit():
    totals=0
    for n in range(2,6):
        for k in range(2*n+1):
            words,K=operators(n,k)
            hist=np.array([w.count(1) for w in words])
            P=kernel(n,k)
            js=layers(n,k)
            for i,j in enumerate(js):
                actual=effect(K,hist==j)
                want=np.diag([P[js.index(c),i] for c in hist])
                check(actual,want)
                totals+=1
    print('Full count-effect matrices on every total for n=2..5:',totals,'including off-diagonal tests')
    for n in [2,3,4,5,6]:
        for gamma in [0.,.35,1.]:
            words,K=operators(n,n,gamma)
            hist=np.array([w.count(1) for w in words])
            T=K[:,hist==n,:][:,0,hist==n-2]
            m=n*(n-1)
            check(T.shape,(m,m))
            gram=m*adj(T)@T
            check(gram.diagonal(),1.)
            vals=np.linalg.eigvalsh(gram)
            check(vals,[1-gamma]*(m//2)+[1+gamma]*(m//2))
            if n==6:print('n=6 flag overlap %.2f, normalized hit range [%.2f, %.2f]'%(gamma,abs(min(vals)),max(vals)))
    print('All-middle route rank and visibility for n=2..6 matched')

def mixed():
    # k=3 n=3. All seven words are used. Index 6 denotes 111.
    d=3
    X=np.roll(np.eye(d),1,axis=0)
    Z=np.diag(np.exp(2j*math.pi*np.arange(d)/d))
    F0=np.hstack([np.linalg.matrix_power(X,a)@np.linalg.matrix_power(Z,b)
                  for a in range(2) for b in range(3)])/math.sqrt(6)
    check(F0@adj(F0),np.eye(d))
    U=np.block([[np.eye(6*d)-adj(F0)@F0,adj(F0)],[F0,np.zeros((d,d))]])
    check(U@U,np.eye(7*d))
    gram=(adj(U[-d:])@U[-d:]).reshape(7,d,7,d)
    check(np.einsum('iaja->ij',gram)/d,np.diag([1/6]*6+[0]))
    init=np.kron(np.diag([1]+[0]*6),np.eye(d)/d)
    for i in range(6):
        rho=U@np.kron(np.diag(np.eye(7)[i]),np.eye(d)/d)@adj(U)
        check(6*rho[-d:,-d:],np.eye(d)/d)
    actual=((U@U)@init@adj(U@U))[-d:,-d:].trace().real
    assert abs(actual)<1e-12
    check((kernel(3,3)@kernel(3,3))[0,1],5/36)
    print('Mixed three-state memory: first exact, six identical pointer outputs on hit. Reuse 0 vs fresh 5/36.')

def cell(n,k):
    # Unitary on one pair address, one two-valued tag and the group.
    words=site_words(n,k)
    d=len(words)
    A=math.comb(n,2)
    gates=[]
    for no,(i,j) in enumerate(it.combinations(range(n),2)):
        cases=np.array([int((w[i],w[j])==(2,0)) for w in words])
        flip=np.diag(cases)
        mask=np.eye(d)-flip
        C=np.block([[mask,flip],[flip,mask]])
        # Build the exchange directly from its two conversion entries.
        h=np.zeros((d,d))
        for col,w in enumerate(words):
            if (w[i],w[j]) in [(2,0),(0,2)]:
                new=list(w)
                new[i]=new[j]=1
                row=words.index(tuple(new))
                h[row,col]=h[col,row]=1/math.sqrt(2)
        U=expm(-.5j*math.pi*h)
        U[abs(U)<1.e-14]=0
        gates.append(np.kron(np.eye(2),U)@C)
    addr=np.exp(2j*math.pi*np.outer(np.arange(A),np.arange(A))/A)/math.sqrt(A)
    G=sp.block_diag(gates).toarray()@np.kron(addr,np.eye(2*d))
    check(adj(G)@G,np.eye(len(G)))
    check(G[:,:d],np.vstack(operators(n,k)[1]))
    return G

def snapshot(words):
    n=len(words[0]);d=len(words)
    F=np.exp(2j*math.pi*np.outer(np.arange(n),np.arange(n))/n)/math.sqrt(n)
    c=[]
    for i in range(n):
        t=np.diag([float(q[i]==1) for q in words])
        c.append(np.block([[np.eye(d)-t,t],[t,np.eye(d)-t]]))
    return sp.block_diag(c).toarray()@np.kron(F,np.eye(2*d))
def embed(G,place,sites,radix,d):
    # Cells in big-endian order, followed by the d-state group.
    base=radix**(sites-place-1)
    g=sp.coo_matrix(G)
    a=np.arange(base)
    def loc(v):
        return ((v[:,None]//d*base+a[None,:])*d+v[:,None]%d).ravel()
    core=sp.coo_matrix((np.repeat(g.data,base),(loc(g.row),loc(g.col))),
        shape=(len(G)*base,)*2)
    return sp.kron(sp.eye(radix**place),core,format='csr')

def closed():
    # Three contacts and an intervening snapshot. Each of the four cells
    # happens to have dimension six when n=3.
    n=k=3
    words=site_words(n,k)
    j=np.array([w.count(1) for w in words])
    d=len(j)
    U=cell(n,k)
    raw=[U,U,snapshot(words),U]
    L=len(raw)
    R=6**L*d
    gates=[embed(v,i,L,6,d) for i,v in enumerate(raw)]
    H=sp.csr_matrix(((L+1)*R,)*2,dtype=complex)
    for i,G in enumerate(gates):
        E=sp.coo_matrix(([math.sqrt((i+1)*(L-i))/L],([i+1],[i])),shape=(L+1,L+1))
        H=H+sp.kron(E,G,format='csr')
    H=H+H.conj().T
    assert H.shape==(45360,45360)
    print('Full fixed-total Hamiltonian',H.shape[0],'states,',H.nnz,'stored nonzero entries')
    # A coherent state with no pre-existing middles beyond the mandatory one.
    phi=np.zeros((L+1,R),complex)
    phi[0,:d]=(j==1)*np.exp(1j*np.arange(d))/math.sqrt(6)
    psi=phi.ravel()
    hist=np.zeros_like(phi)
    hist[0]=phi[0]
    for i,g in enumerate(gates):hist[i+1]=g@hist[i]
    weights=np.array([math.sqrt(math.comb(L,r)) for r in range(L+1)])
    ground=((-1.)**np.arange(L+1)*weights/2**(L/2))[:,None]*hist
    check(np.linalg.norm(ground),1.)
    check(H@ground.ravel(),-ground.ravel())
    pointer=((np.arange(R)//d//6)%2).astype(float)
    middle=np.tile(j/n,6**L)
    pred=[(np.linalg.matrix_power(kernel(3,3),r)@(np.array([1.,3])/3))[0] for r in [0,1,2,2,3]]
    check(abs(hist)**2@middle,pred)
    check(abs(hist)**2@pointer,[0,0,0,pred[3],pred[3]])
    print('Snapshot probability %.9f, group at the next contact %.9f'%(pred[3],pred[4]))
    print('stationary history: probability of written sector %.6f, bit given written %.9f'%(
        np.linalg.norm(ground[3:])**2,(abs(ground[3:])**2@pointer).sum()/np.linalg.norm(ground[3:])**2))
    for x in [0.31,math.pi/4,math.pi/2,math.pi*.77,math.pi]:
        evolved=expm_multiply(-1j*L*x*H,psi,traceA=0.).reshape(L+1,R)
        a=weights*np.cos(x)**(L-np.arange(L+1))*(-1j*np.sin(x))**np.arange(L+1)
        check(evolved,a[:,None]*hist)
        written=np.linalg.norm(evolved[3:])**2
        observed=(abs(evolved[3:])**2@pointer).sum()
        check(observed,written*pred[3])
        print('time/L %.6f, written %.8f, written and bit 1 %.8f'%(x,written,observed))
    check(evolved,phi)
    print('Restored full input, including empty hand, cells and pointer.')

def thermal():
    # All charges, n=2, one contact cell and one sampling cell.
    n=2
    d=9
    C=np.zeros((18,18),complex)
    words=list(it.product(range(3),repeat=n))
    for k in range(5):
        idx=[i+9*j for j in range(2) for i,w in enumerate(words) if sum(w)==k]
        C[np.ix_(idx,idx)]=cell(n,k)
    S=snapshot(words)
    # Full cell order: sampling cell, contact cell, group.
    A=np.kron(np.eye(4),C)
    B=np.zeros_like(A)
    for c in range(2):
        inds=[a*18+c*9+i for a in range(4) for i in range(9)]
        B[np.ix_(inds,inds)]=S
    R=72
    D=sp.block_diag([np.eye(R),A,B@A]).toarray()
    check(adj(D)@D,np.eye(3*R))
    N=np.diag([sum(w) for w in words])
    K=np.kron(np.eye(8),N)
    g=np.diag([1.,1.],1)/math.sqrt(2)
    G=g+g.T
    H0=np.kron(G,np.eye(R))+np.kron(np.eye(3),K)
    H=D@H0@adj(D)
    # Verify the physical matrix has only the intended clock neighbours.
    check(H[:R,R:2*R],adj(A)/math.sqrt(2))
    check(H[R:2*R,2*R:],adj(B)/math.sqrt(2))
    check(H[:R,2*R:],0.)
    beta=math.log(5/4)
    lab=expm(-beta*N)
    tau=lab/lab.trace()
    check(np.diag(tau).reshape(3,3).sum(0),np.array([25,20,16])/61)
    hand=expm(-beta*G)
    Z=hand.trace()*lab.trace()*8
    Gibbs=expm(-beta*H)/Z
    check(Gibbs.trace(),1.)
    for r in range(3):
        joint=Gibbs[r*R:(r+1)*R,r*R:(r+1)*R]
        check(joint/joint.trace(),np.kron(np.eye(8)/8,tau))
    assert np.linalg.norm(Gibbs-expm(-beta*H0)/Z)>.0001
    ready=np.kron(pure(np.eye(8)[0]),tau)
    state=D@np.kron(hand/hand.trace(),ready)@adj(D)
    check(H@state,state@H)
    def entropy(T):
        eig=np.linalg.eigvalsh(T)
        eig=eig[eig>1.e-12]
        return -eig@np.log(eig)
    def cost(T):return -entropy(T)+beta*np.trace(T@H).real+math.log(Z)
    check(cost(state),math.log(8))
    cold=np.kron(pure(np.eye(3)[0]),ready)
    check(cost(cold),math.log(8*hand.trace()))
    def bit(T,r):
        P=np.real(np.diag(T)[r*R:(r+1)*R])
        return P.reshape(2,2,2,9)[:,1,:,:].sum()/P.sum()
    check(bit(state,0),0.)
    check(bit(state,2),20/61)
    check(bit(Gibbs,2),.5)
    print('216-state thermal check: conditional reference (25,20,16)/61 at each position.')
    print('Reference-relative cost in nats: stationary ready %.9f, start at zero %.9f'%(cost(state),cost(cold)))
    print('Stationary ready bit: %.9f -> %.9f, Gibbs bit %.9f'%(bit(state,0),bit(state,2),bit(Gibbs,2)))

def witnesses():
    rng=np.random.default_rng(28193)
    for length in range(2,13):
        for sym in [False,True]:
            for _ in range(12):
                e=rng.uniform(.75,1.25,size=length)
                b=rng.uniform(-.25,.25,size=length+1)
                if sym:e=.5*(e+e[::-1]); b=.5*(b+b[::-1])
                G=np.diag(b)+np.diag(e,1)+np.diag(e,-1)
                values,Q=np.linalg.eigh(G)
                v=np.eye(length+1)
                C=np.zeros_like(G)
                B=np.eye(length+1)
                for j in range(length):
                    C,B=B,((G-b[j]*v)@B-(e[j-1] if j else 0)*C)/e[j]
                check(B@v[0],v[-1])
                a=Q[0,:]**2
                r=Q[-1,:]**2/a
                chi=np.sum(a*(r-1)**2)
                check((B@v[-1])@(B@v[-1])-1,chi,1e-8)
                ratio=(math.sqrt(max(r))-math.sqrt(min(r)))/(math.sqrt(max(r))+math.sqrt(min(r)))
                # Mix only the two extreme clock modes with a perfectly correlated bit.
                lo,hi=int(np.argmin(r)),int(np.argmax(r))
                p=math.sqrt(min(r))/(math.sqrt(min(r))+math.sqrt(max(r)))
                y=p*r[hi]/(p*r[hi]+(1-p)*r[lo])
                check(y-p,ratio)
                if sym:check(chi,0.)
                else:assert chi>1e-10
    print('264 path clocks: moment test, endpoint bias and saturating mixture checked.')
    e=np.array([1.,1/3])
    _,Q=np.linalg.eigh(np.diag(e,1)+np.diag(e,-1))
    check(Q[0,1]**2,.1)
    check(Q[-1,1]**2,.9)
    print('Asymmetric hand, equally populated modes, unchanged spectator bit: 0.1 -> 0.9')
    n=61;T=249
    print('n=61 T=249 record capacity in bits %.4f'%(T*math.log2(n*(n-1))+math.log2(2*n)))

    # Worst-case posterior on a blank entrance can conceal unusable cells.
    L=32
    edge=2.**(-L)
    bulk=math.comb(L,L//2)*edge
    print('32-link hand half unready, conditional entrance error %.10g'%(edge/(edge+bulk)))
    tail=lambda n,p,h: sum(math.comb(n,i)*p**i*(1-p)**(n-i) for i in range(h,n+1))
    res=[tail(40,F(1,2),29),1-tail(40,F(9,10),29),1-tail(100,F(2,3),40)]
    assert max(res)<F(1,100)
    print('40 endpoint outcomes, cutoff 29: null tail %.10f, alternative miss %.10f, too few in 100 (specified alternative) %.10f'%tuple(res))

if __name__=='__main__':
    testIntegers()
    audit()
    mixed()
    closed()
    thermal()
    witnesses()
