"""Reconstruct a contact and check fresh-copy dynamics for two three-level systems."""
from delay import np, adj, check, arrayC, spectral, blockC, eigen, sqrt, pi
eye=np.eye(3)
N=np.diag([0.,1.,2.])
def lift(A):return np.kron(A,eye)+np.kron(eye,A)
basis=np.eye(9)
a=basis[4]
b=(basis[2]+basis[6])/sqrt(2)
V=np.outer(a,b)+np.outer(b,a)
def parts(Y):
    r=Y.reshape(3,3,3,3)
    return np.einsum('ijkj->ik',r),np.einsum('ijil->jl',r)
def site():
    yield eye
    yield np.diag([1.,-1,0])*sqrt(3/2)
    yield np.diag([1.,1,-2])/sqrt(2)
    for m,n in [(0,1),(1,2),(0,2)]:
        v=np.outer(eye[m],eye[n])*sqrt(3/2)
        yield v+v.T
        yield 1j*(v-v.T)
def target(d):
    x=(np.sqrt(4-3*d*d)-1)/3
    return np.diag([(1-x+d)/2,x,(1-x-d)/2])
def recover():
    P=np.array([np.kron(q,r) for q in site() for r in site()][1:])
    check(arrayC(P,lambda A:A),np.eye(80))
    fields=[np.zeros((9,9)),np.diag(np.arange(9.)-4),
            lift(np.diag([1.,1.],1)+np.diag([1.,1.],-1))]
    def coeff(T):return np.einsum('ijk,kj->i',P,T).real/9
    K=.7*lift(N-eye)+V
    # Simulate recorded correlations. The fitting inputs are C and F only.
    readings=[arrayC(P,spectral(K+F)) for F in fields]
    M=np.mean([blockC(C,coeff(F)) for C,F in zip(readings,fields)],axis=0)
    e,fit=eigen(M)
    assert abs(e[0])<1e-10 and e[1]>.0001
    H=np.einsum('i,ijk->jk',fit,P)
    check(H,K)
    print('Reconstruction from three settings, 80 coefficients, second eigenvalue %.8f'%e[1])
    L,R=[q/3 for q in parts(H)]
    check(L,R)
    W=H-lift(L)
    check(W,V)
    # Find all additive Hermitian conserved operators, omitting the identity.
    B=np.array(list(site())[1:])
    A=np.array([lift(q) for q in B])
    T=(A@W-W@A).reshape(8,-1)
    g,Q=np.linalg.eigh((T@adj(T)).real)
    assert abs(g[0])<1e-10 and g[1]>1e-5
    R0=np.einsum('i,ijk->jk',Q[:,0],B)
    R0=R0/np.sign(R0[2,2].real)
    levels,U=np.linalg.eigh(R0)
    levels=(levels-levels[0])/(levels[1]-levels[0])
    check(levels,[0,1,2])
    check(L,.7*R0/R0[2,2])
    print('One conserved direction besides identity, normalized levels 0,1,2. Free term aligned.')
    # Match the initial mean with geometric weights using the inferred levels.
    initial=np.diag([33.,4,24])/61
    weights=(adj(U)@initial@U).diagonal().real
    low,high=-20.,20.
    for _ in range(70):
        beta=(low+high)/2
        probs=np.exp(-beta*levels)
        probs/=probs.sum()
        if (probs-weights)@levels>0:low=beta
        else:high=beta
    finish=U@np.diag(probs)@adj(U)
    check(finish,np.diag([25.,20,16])/61)
    print('Recovered reference for the specified input: (25,20,16)/61, beta per gap %.9f'%beta)
    pair=np.kron(finish,finish)
    check(H@pair,pair@H)
    val,U=np.linalg.eigh(H)
    w=np.exp(-(beta/.7)*val)
    thermal=(U*w)@adj(U)/w.sum()
    dist=np.abs(np.linalg.eigvalsh(thermal-pair)).sum()/2
    assert dist>.01
    print('Trace distance from actual joint thermal state at matching free temperature %.9f'%dist)
    return W
def turn(theta,W=V):
    return np.eye(9)-1j*np.sin(theta)*W+(np.cos(theta)-1)*W@W
def step(r,U):
    P=U@np.kron(r,r)@adj(U)
    L,R=parts(P)
    check(L,R)
    check(L.trace(),1.)
    return L/L.trace(),P
def S(r):
    v=np.linalg.eigvalsh(r)
    assert v.min()>-1e-10
    v=v[v>1e-14]
    return -v@np.log(v)
def d(r):return (r[0,0]-r[2,2]).real
def dist(r,t):return np.abs(np.linalg.eigvalsh(r-t)).sum()/2

def trials():
    W=recover()
    init=np.diag([33.,4,24])/61
    goal=target(d(init))
    U=turn(pi/2,W)
    check(adj(U)@U,np.eye(9))
    q=init
    for k in range(21):
        if k in (0,1,2,3,4,8,12,20):
            print('Pass %2d, middle %.10f, distance %.10f, copies %d'%(k,q[1,1].real,dist(q,goal),2**k))
        x=q[1,1].real
        t=q.diagonal().real
        q,_=step(q,U)
        check(q[1,1],x-(x*x-t[0]*t[2]))
        assert dist(q,goal)<=(.5**(k+1))*dist(init,goal)+1e-12
    rng=np.random.default_rng(530211)
    records=[]
    for k in range(90):
        rank=k%3+1
        z=rng.normal(size=(3,rank))+1j*rng.normal(size=(3,rank))
        q=z@adj(z)
        q/=q.trace()
        start=d(q)
        goal=target(start)
        U=turn([.75,pi/2,2.3][(k//3)%3])
        for j in range(50):
            v,t=step(q,U)
            check(d(v),start)
            check(2*S(q),S(t))
            assert 2*S(v)-S(t)>-1e-10
            assert S(v)-S(q)>-1e-10
            q=v
        records.append(dist(q,goal))
    print('90 pure and mixed coherent runs, 50 passes, maximum distance %.8f'%max(records))
    # The same prepared marginal may come from very different pair sources.
    init=np.diag([35.,0.,26])/61
    joint=(35*np.outer(basis[0],basis[0])+26*np.outer(basis[8],basis[8]))/61
    U=turn(pi/2)
    check(parts(joint)[0],init)
    check(U@joint@adj(U),joint)
    out,_=step(init,U)
    check(out[1,1],910/3721)
    check(step(init,turn(pi))[0],init)
    print('Same local input: fresh middle %.9f, shared draw 0, no exchange 0'%out[1,1].real)
    repeated=np.kron(init,init)
    for n in range(1,5):
        repeated=U@repeated@adj(U)
        check(parts(repeated)[0][1,1],(n%2)*910/3721)
    print('Reusing one pair alternates between 910/3721 and 0')
    # No uniform rapid convergence for coherent inputs near an endpoint.
    v=np.sqrt([1-1e-5,1e-5,0.])
    q=np.outer(v,v)
    t=target(d(q))
    err=dist(q,t)
    for _ in range(50):q,_=step(q,U)
    ratio=dist(q,t)/err
    print('Near an endpoint, coherent distance fraction left at pass 50: %.8f'%ratio)
    assert .99<ratio<1

if __name__=='__main__':trials()
