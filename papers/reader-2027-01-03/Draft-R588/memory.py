"""R588. A local record, arbitrary qubit erasure and a future test.

The equations in Memory.md are written proofs. This script independently checks
the sequential instruments, channels and examples. Synthetic data only.
"""
from math import cos, sin, pi, log, sqrt, ceil
import numpy as np
from numpy.linalg import eigvalsh, eigh, norm, svd

rng=np.random.default_rng(588003)
I=np.eye(2,dtype=complex)
X=np.array([[0,1],[1,0]],complex)
Y=np.array([[0,-1j],[1j,0]])
Z=np.diag([1.,-1.])
S=np.array([X,Y,Z])
kron=np.kron
ez=np.array([0.,0.,1.])
ex=np.array([1.,0.,0.])
signs=[1,-1]

def close(x,y):
    assert np.allclose(x,y,rtol=1e-9,atol=2e-10),(x,y)

def tr(m):
    z=np.trace(m)
    assert abs(z.imag)<1e-9
    return z.real

def mixed(v):
    return (I+np.einsum('i,ijk->jk',v,S))/2

def gaussian(n,m):
    return rng.normal(size=(n,m))+1j*rng.normal(size=(n,m))

def state(d):
    a=gaussian(d,1+int(rng.integers(d)))
    b=a@a.conj().T
    return b/tr(b)

def randomunit(n):
    v=rng.normal(size=n)
    return v/norm(v)

def parts(r):
    d=len(r)//2
    a=r.reshape(2,d,2,d)
    return np.trace(a,axis1=1,axis2=3),np.trace(a,axis1=0,axis2=2)

def instrument(r,V):
    """Measure i, discard local state via unread Z and X, read j, test V."""
    d=len(r)//2
    eye=np.eye(d)
    ops=[kron(P,eye) for P in S]
    ident=np.eye(len(r))
    G=np.zeros((3,3));v=np.zeros(3);c=0.
    for i,P in enumerate(ops):
        for j,Q in enumerate(ops):
            norm0=0.
            for a in signs:
                Pa=(ident+a*P)/2
                post=Pa@r@Pa
                for U in [ops[2],ops[0]]:
                    post=(post+U@post@U)/2
                for b in signs:
                    Pb=(ident+b*Q)/2
                    result=Pb@post@Pb
                    mean=tr(result@V)
                    norm0+=tr(result)
                    G[j,i]+=a*b*mean
                    if i==0:
                        v[j]+=b*mean
                        if j==0:c+=mean
            close(norm0,1.)
    # Compute the same coefficients directly from the operator blocks.
    R=[parts(P@r)[1] for P in ops]
    C=[parts(P@V)[1]/2 for P in ops]
    m,beta=parts(r)
    close(G,[[tr(D@A) for A in R] for D in C])
    close(v,[tr(D@beta) for D in C])
    close(c,tr(parts(V)[1]@beta)/2)
    close(c+np.trace(G),tr(r@V))
    return c,v,G,np.array([tr(P@m) for P in S])

def score(r,V,t,T):
    """Mean after an affine qubit channel via its full matrix representation."""
    d=len(r)//2
    J=choi(t,T).reshape(2,2,2,2)
    out=np.einsum('iajb,ixjy->axby',J,r.reshape(2,d,2,d)).reshape(2*d,2*d)
    close(tr(out),1.)
    return tr(V@out)

def choi(t,T):
    return kron(I,mixed(t))+sum(kron(P.T,mixed(col)-I/2) for P,col in zip(S,T.T))

def value(v,G,n):
    """Closed optimum and a physical attaining t,T. The cue direction n is unit."""
    P=np.eye(3)-np.outer(n,n)
    w,U=eigh(G@P@G.T-np.outer(v,v))
    M=sqrt(max(0,v@v+w[-1]))
    e=U[:,-1]
    a=P@G.T@e
    if norm(a)<1e-10 or M<1e-10:
        close(M,norm(v))
        return M,v/M if M else np.zeros(3),np.zeros((3,3))
    t=(v-(v@e)*e)/M
    T=np.outer(e,a)/M
    return M,t,T

def gap(r0,r1,V,p=.5):
    c0,v0,G0,m0=instrument(r0,V)
    c1,v1,G1,m1=instrument(r1,V)
    q=1-p
    c=p*c0+q*c1;v=p*v0+q*v1;G=p*G0+q*G1
    d=norm(m0-m1)/2;assert d>1e-10
    n=(m0-m1)/(2*d)
    M,t,T=value(v,G,n)
    live=(1+tr((p*r0+q*r1)@V))/2
    best=(1+c+M)/2
    blind=(1+c+norm(v))/2
    copy=(1+c+p*m0@v0+q*m1@v1)/2
    close(score(p*r0+q*r1,V,t,T),2*best-1)
    close(T@n,np.zeros(3));assert eigvalsh(choi(t,T))[0]>-1e-9
    close(copy,(1+p*tr(kron(*parts(r0))@V)+q*tr(kron(*parts(r1))@V))/2)
    assert best>=blind-1e-10 and best<1+1e-9
    return np.array([d,live,best,blind,copy]),(v,G,n,M)

def capacity(mu,nu,r,s,p):
    """Minimize ||p r - z average||_1 by 1D convex search."""
    d=abs(eigvalsh(mu-nu)).sum()/2
    average=p*r+(1-p)*s
    f=lambda z:abs(eigvalsh(p*r-z*average)).sum()
    lo,hi=0.,1.
    for _ in range(90):
        a=(2*lo+hi)/3;b=(lo+2*hi)/3
        if f(a)<f(b):hi=b
        else:lo=a
    return d*f((lo+hi)/2)

def dual(v,G,n,u,z,eps):
    W=kron(I,2*mixed(v)-I)
    for i in range(3):
        W+=kron(S[i].T,2*mixed(G[:,i])-I)
    W+=kron((2*mixed(u)-I).T,I)-kron((2*mixed(n)-I).T,2*mixed(z)-I)
    return eigvalsh(W)[-1]+eps*norm(z)

def curved():
    a,b=.6,.8
    r0=kron(mixed(ez),mixed(ez));r1=kron(mixed(-ez),mixed(-ez))
    V=a*kron(X,I)+b*kron(Z,Z)
    row,(v,G,n,M)=gap(r0,r1,V)
    close(row,[1,.9,.8,.8,.9])
    for eps in np.linspace(0,1,51):
        l=min(eps,b)
        t=sqrt(1-l*l)*ex;T=l*np.outer(ez,ez)
        z=(b-a*l/sqrt(1-l*l))*ez
        assert eigvalsh(choi(t,T))[0]>-1.e-10
        opt=score((r0+r1)/2,V,t,T)
        close(opt,dual(v,G,n,np.zeros(3),z,eps))
        close(opt,a*sqrt(1-l*l)+b*l)
    print('partial erasure | 51 matching channel and dual certificates')

def simulate():
    print('dM   intact   best erased   best fixed   product copy')
    r=.8;theta=pi/2
    u,v0=parts(kron(mixed(r*ez),mixed(ez)))
    z,v1=parts(kron(mixed(-r*ez),mixed(-ez)))
    r0=kron(u,v0);r1=kron(z,v1)
    V=kron(Z,Z)
    row,_=gap(r0,r1,V)
    close(row,[r,.9,.5,.5,.9]);print('clean',*('%.5f'%x for x in row))
    A=kron(X,I);B=kron(I,X);H=kron(Z,Y)/2
    for t in np.linspace(0,pi/2,9):
        U=cos(t/2)*np.eye(4)-2j*sin(t/2)*H
        Vt=U.conj().T@B@U
        close(Vt,cos(t)*B+sin(t)*V)
        row,_=gap(r0,r1,Vt)
        x=norm(Vt-A@Vt@A)/4
        autocorr=tr(A@U@A@U.conj().T)/4
        close(autocorr,cos(t));close(x*x+autocorr**2,1.)
        close(norm(H@A-A@H)/2,1.)
        close(x,sin(t))
        close(row[1]-row[2],r*x/2)
        for eta in [0,.1,.4,.8,.9]:
            T=np.diag([0.,0.,min(1,eta/r)])
            mean=score((r0+r1)/2,Vt,np.zeros(3),T)
            close(row[1]-(1+mean)/2,max(0,r-eta)*x/2)
    print('saturation of influence and partial-erasure bounds: 9 delays x 5 tolerances')

    # Auxiliary common source, independent of cue. The X relation survives erasing Z.
    def shared(a):
        return sum(kron(mixed(a*r*ez+b*.6*ex),mixed(b*ex)) for b in signs)/2
    row,_=gap(shared(1),shared(-1),kron(X,X))
    close(row,[.8,.8,.8,.5,.5]);print('common cause',*('%.5f'%x for x in row))

    # An almost irrelevant cue and a strong correlation on the same axis.
    def corr(a):
        return sum((1+a*b*.02)/2*kron(mixed(b*ez),mixed(b*ez)) for b in signs)
    row,_=gap(corr(1),corr(-1),V)
    close(row,[.02,1,.5,.5,.5002]);print('weak clue',*('%.5f'%x for x in row))

    # Same local states, intact score, restored score and every fixed replacement,
    # yet opposite necessity verdicts at 80 percent.
    Vswap=(np.eye(4)+kron(X,X)+kron(Y,Y)+kron(Z,Z))/2
    def pair(a,case):
        M=mixed(.5*a*ez)
        return kron(M,M)+case*(3/32)*(kron(X,X)-kron(Y,Y))
    for a in signs:
        A0,A1=pair(a,0),pair(a,1)
        assert eigvalsh(A1)[0]>-1e-10
        close(parts(A0),parts(A1))
        close(tr(Vswap@A0),tr(Vswap@A1))
        for R in [I/2,mixed(ex),mixed(ez),mixed(np.array([0,1.,0]))]:
            close(tr(Vswap@kron(R,parts(A0)[1])),tr(Vswap@kron(R,parts(A1)[1])))
    for case in (0,1):
        row,(_,G,_,_)=gap(pair(1,case),pair(-1,case),Vswap)
        close(row,[.5,13/16,27/32 if case else .75,.75,13/16])
        close(G,np.diag([case*3/16,-case*3/16,1/8]))
        print('swap',1+case,*('%.5f'%x for x in row))

    # Actual Bell pair and product of marginals give radically different tests.
    phi=np.array([1,0,0,1])/sqrt(2)
    bell=np.outer(phi,phi)
    rho0=.9*bell+.1*r0;rho1=.9*bell+.1*r1
    BellSign=2*bell-np.eye(4)
    row,_=gap(rho0,rho1,BellSign)
    close(row,[.08,.945,.475,.25,.252])
    print('entangled',*('%.5f'%x for x in row))

def random_checks():
    # Compare projective support against direct angular maximization, three-outcome
    # POVMs, and channels with nonzero residual distinguishability.
    K=2048
    ang=np.arange(K)*2*pi/K
    for k in range(48):
        dim=2*(2+k%3)
        rho0=state(dim);rho1=state(dim)
        U=np.linalg.qr(gaussian(dim,dim))[0]
        V=U@np.diag([1,-1]*(dim//2))@U.conj().T
        p=.1+.8*rng.random();q=1-p
        row,(v,G,n,M)=gap(rho0,rho1,V,p)
        mu,r=parts(rho0);nu,s=parts(rho1)
        cap=capacity(mu,nu,r,s,p)
        assert row[4]-row[3]<=cap+1e-9 and cap<=min(p,q)*row[0]+1e-9

        # Independent angular grid bound using the Lipschitz modulus ||G||.
        basis=svd(n[None,:],full_matrices=True)[2][1:]
        vectors=np.column_stack((np.cos(ang),np.sin(ang)))@basis
        lag=vectors@G.T
        f=(norm(v+lag,axis=1)+norm(v-lag,axis=1))/2
        assert max(f)<=M+1e-10 and M-max(f)<=pi/K*norm(G)+1e-9
        # Genuine nonprojective 3-outcome test and affine majorant.
        arc=np.arange(3)*2*pi/3+rng.random()
        tri=np.column_stack((np.cos(arc),np.sin(arc)))@basis
        assert norm(v+tri@G.T,axis=1).mean()<=M+1e-9
        assert np.all(norm(v+lag,axis=1)<=M+lag@v/M+1e-9)
        # General channel made by tracing a four-dimensional ancilla.
        W=np.linalg.qr(gaussian(8,2))[0].reshape(4,2,2)
        def act(P):return sum(Q@P@Q.conj().T for Q in W)
        t=np.array([tr(D@act(I))/2 for D in S])
        T=np.array([[tr(D@act(P))/2 for P in S] for D in S])
        eps=norm(T@n)
        close(score(p*rho0+q*rho1,V,t,T),tr((p*rho0+q*rho1)@V)-np.trace(G)+t@v+(G*T).sum())
        assert t@v+(G*T).sum()<=(1+eps)*M+eps*norm(G@n)+1e-10
        T0=T@ (np.eye(3)-np.outer(n,n))
        assert eigvalsh(choi(t/(1+eps),T0/(1+eps)))[0]>=-1e-10
        # Every perpendicular dephasing gives an eraser.
        R=p*rho0+q*rho1
        for a in tri:
            P=kron(np.einsum('i,ijk->jk',a,S),np.eye(dim//2))
            x=norm(V-P@V@P)/(2*sqrt(dim))
            xi=norm(R-P@R@P)*sqrt(dim)/2
            assert row[1]-row[2]<=xi*x/2+1e-10
        # Orthogonal residual tags make the blind intercept min(p,q).
        close(capacity(mu,nu,mixed(ez),mixed(-ez),p),min(p,q)*row[0])
    print('48 random histories | each 9 cuts per cue | 2048 directions per plane')
    print('48 three-outcome POVMs, 48 four-Kraus channels, 144 influence inequalities')

def relay():
    # One state vector per input through the full circuit. No postselection,
    # resets or intermediate traces. Separate ancillas retain all random choices.
    H0=kron(Z,Y)/2
    cx=np.eye(4,dtype=complex)[[0,1,3,2]]
    F=kron((I-X)/2,np.eye(4))+kron((I+X)/2,cx)
    close(F.conj().T@F,np.eye(8))
    def rotate(r):
        a,b=sqrt((1+r)/2),sqrt((1-r)/2)
        return np.array([[a,-b],[b,a]],complex)
    def wire(inp,eta,t):
        n=len(eta)
        size=6*n+1
        state=np.zeros([2]*size,complex)
        state[(inp,)+(0,)*(size-1)]=1
        def gate(U,*targets):
            nonlocal state
            order=list(targets)+[i for i in range(size) if i not in targets]
            amp=state.transpose(order).reshape(len(U),-1)
            state=(U@amp).reshape(state.shape).transpose(np.argsort(order))
        for j,(d,s) in enumerate(zip(eta,t)):
            M,R,C,H,K=range(n+1+5*j,n+6+5*j)
            gate(rotate(0),C)
            gate(rotate(.8),H)
            gate(cx,H,M)
            gate(cx,C,M);gate(cx,C,R)
            gate(rotate(d/.8),K);gate(cx,K,M)
            gate(cos(s/2)*np.eye(4)-2j*sin(s/2)*H0,M,R)
            gate(F,R,j,j+1)
        close(norm(state.ravel()),1.)
        return norm(np.take(state,1,axis=n).ravel())**2
    for eta,t in [([.8,.8,.8],[pi/2]*3),([.8,0],[pi/2]*2),([.3,.7,.4],[.2,1,.6])]:
        close(wire(0,eta,t),0.)
        close(wire(1,eta,t),np.prod([(1+d*sin(s))/2 for d,s in zip(eta,t)]))
    print('unitary relay with retained ancillas | 3 schedules x 2 inputs | largest 19 qubits')
    tau=.55;n=5;r=.8
    each=2*tau/.9**(n-1)-1
    mean=2*tau**(1/n)-1
    wait=n*np.arcsin(mean/r)
    close(.9**(n-1)*(1+each)/2,tau)
    close(((1+mean)/2)**n,tau)
    close(((1+r*sin(wait/n))/2)**n,tau)
    print('five stages | full %.6f | one erased %.6f | next full %.6f'%(.9**n,.5*.9**(n-1),.9**(n+1)))
    print('target %.2f | each %.7f | mean %.7f | total wait %.7f'%(tau,each,mean,wait))

def finite():
    # Hypothetical balanced frequencies for the clean case. Each independent
    # group has N specimens. A j=Z read sets the V outcome to b times cue.
    N=7200;delta=.01;eps=.05;eta=.02
    r=.8
    assert N>=ceil(2*log(2*34/delta)/eps**2)
    for s in signs:
        for i in range(3):
            for j in range(3):
                counts=[]
                for a in signs:
                    for b in signs:
                        for w in signs:
                            f=(1+a*s*r*(i==2))*(1+w*b*s*(j==2))/8
                            close(N*f,round(N*f));counts.append(round(N*f))
                assert sum(counts)==N
    err=(eta+sqrt(3)*eps)/r
    mhi=(sqrt(3)+3)*eps
    hi=(1+eps+(1+err)*mhi+err*(r+3*eps))/2
    lo=.9-eps/2
    copylo=.9-(1+2*sqrt(3))*eps/2
    assert min(lo,copylo)>.75>hi
    print('hypothetical 99 percent simultaneous test | 20 settings x',N)
    print('tolerance %.3f | lower intact %.6f | lower copy %.6f | upper erased %.6f'%(eta,lo,copylo,hi))

if __name__=='__main__':
    curved()
    simulate()
    random_checks()
    relay()
    finite()
