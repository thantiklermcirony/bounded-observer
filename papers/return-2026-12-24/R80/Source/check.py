"""R80 stationary source tests. NumPy operator checks and exact integer moment checks."""
from itertools import product
from math import comb, isqrt, sqrt, pi
from fractions import Fraction as F
import numpy as np

if not __debug__:
    raise RuntimeError('Enable assertions')
I=np.eye(2)
X=np.array([[0.,1.],[1.,0.]])
Y=np.array([[0.,-1j],[1j,0.]])
Z=np.diag([1.,-1.])
labels=list(product('XYZ',(1,-1)))
keys=list(product((1,-1),repeat=2))
q=sqrt(3/32)
c=sqrt(3)/2
bits=np.array(list(product((0,1),repeat=4)))
weights=bits.sum(axis=1)
ham=np.diag(weights)
P=np.eye(16).reshape((2,)*8).transpose(0,3,2,1,4,5,6,7).reshape(16,16)
zero=np.array([1.,0.])
plus=np.ones(2)/sqrt(2)

def close(a,b):
    np.testing.assert_allclose(a,b,atol=1e-12,rtol=1e-12)

def dag(a):
    return a.conj().T

def proj(x):
    return np.outer(x,x.conj())

def ket(tag):
    axis,s=tag
    return np.array([1.,s*(1j if axis=='Y' else 1.)])/sqrt(2) if axis!='Z' else np.array([(1+s)/2,(1-s)/2])

def unitary(n,a,b):
    # Output order (ladder, next probe). Sector rotations. Column zero emits a|0>+b|1>.
    U=np.eye(2*(n+1),dtype=complex)
    for k in range(1,n+1):
        ind=[2*k,2*(k-1)+1]
        U[np.ix_(ind,ind)]=[[a,-b.conjugate()],[b,a.conjugate()]]
    H=np.diag(np.repeat(np.arange(n+1),2)+np.tile([0,1],n+1))
    close(U@H,H@U)
    close(dag(U)@U,np.eye(U.shape[0]))
    return U

def source(t1,t2):
    # Four slots are S1,R,S2,F. F is a spare. Dephase it separately when needed.
    kets=[ket(t1),plus,ket(t2),plus]
    seq=np.zeros((5,1),complex)
    seq[4,0]=1
    for n,(a,b) in enumerate(kets):
        U=unitary(4,a,b).reshape(5,2,5,2)
        seq=np.einsum('ibj,jk->ikb',U[:,:,:,0],seq).reshape(5,-1)
    V=seq.T
    v=np.kron(np.kron(kets[0],plus),np.kron(kets[2],plus))
    close(ham@V+V@np.diag(np.arange(5)),4*V)
    rho=V@dag(V)
    close(rho,(weights[:,None]==weights[None,:])*proj(v))
    return rho,proj(v)

def shell(k):
    v=(weights==k).astype(float)
    return proj(v/np.linalg.norm(v))

def axial(rho,t1,t2):
    # Local conserving rotations, or swap in an independently prepared Z label.
    for j,(axis,s) in [(0,t1),(2,t2)]:
        if axis=='Z':
            K=[np.outer(ket((axis,s)),I[i]) for i in range(2)]
        else:
            K=[np.diag([1,s*(1j if axis=='Y' else 1)])]
        M=[np.kron(np.kron(np.eye(2**j),k),np.eye(2**(3-j))) for k in K]
        rho=sum(B@rho@dag(B) for B in M)
    return rho

def meter(angle):
    a,b=np.cos(angle),np.sin(angle)
    g=q/(a*a)
    A=np.array([[[1.,0],[a,b]],[[b,a],[0,1.]]])
    ops=[]
    for s,r in keys:
        L=np.zeros((4,4),complex)
        for i,j,k in product(range(2),repeat=3):
            n=i+j-k
            if n in range(2):
                L[2*k+n,2*i+j]=sqrt((1+s*(-1)**k*g)/4)*A[i,j,k]*(r*np.exp(-1j*s*pi/4))**i
        ops.append(L)
    close(sum(dag(B)@B for B in ops),np.eye(4))
    return ops

def rival(tau):
    # Central amplitudes accommodate the larger relational coherence of the two-excitation shell.
    kap=3*q/(2*c)
    E=[]
    for s,r in keys:
        M=np.diag([1+s*(q*(-1)**i+tau*(-1)**j) for i,j in product([0,1],repeat=2)]).astype(complex)
        M[1,2]=r*kap*(1-1j*s)
        M[2,1]=M[1,2].conjugate()
        assert np.linalg.eigvalsh(M)[0]>0
        E.append(M/4)
    close(sum(E),np.eye(4))
    return E

first=meter(pi/6)
last=[dag(L)@L for L in meter(pi/4)]
def records(E,reset,atten=1.,theta=0.,keep=1.):
    # Conditional controls occur after the first result. The spare is damped by c.
    a=atten*(c if reset else 1)
    phase=np.diag([1,np.exp(-1j*theta)])
    V=np.kron(I,phase)
    T=np.kron(I,Z)
    F=[dag(V)@((1+a)*M+(1-a)*T@M@T)@V/2 for M in E]
    G=[np.kron(np.eye(4),M) for M in F]
    if not reset:
        G=[P@M@P for M in G]
    A=[np.kron(L,np.eye(4)) for L in first]
    tab=np.array([[dag(L)@M@L for M in G] for L in A])
    if keep<1:
        tab=(1+keep)*tab/2+(1-keep)*tab[[1,0,3,2]]/2
    close(tab.sum(axis=(0,1)),np.eye(16))
    close(tab@ham,ham@tab)
    return tab

def law(T,R):
    z=np.einsum('abij,ji->ab',T,R)
    close(z.imag,0.)
    assert z.real.min()>-1e-12
    close(z.sum(),1.)
    return z.real

def marginals(M):
    return np.r_[M.sum(axis=1),M.sum(axis=0)]

def signs(M):
    s,r=np.array(keys).T
    return np.array([s@M@np.ones(4),np.ones(4)@M@s,r@M@r,s@M@s])

def allchecks():
    labels2=list(product(labels,repeat=2))
    honest={t:source(*t) for t in labels2}
    models={'triple':(shell(1)+shell(3))/2,'rival':shell(2)}
    impostors={n:{t:axial(R,*t) for t in labels2} for n,R in models.items()}
    # All proper marginals of the untagged four-equator source.
    for j in range(4):
        def drop(R):
            return np.trace(R.reshape((2,)*8),axis1=j,axis2=j+4)
        close(drop(models['triple']),drop(honest[(('X',1),('X',1))][0]))
    print('36 tag pairs. Sector-conserving sequential source matched the exact phase average.')
    x=(('X',1),('X',1))
    s,r=np.array(keys).T
    for rst in [False,True]:
        for theta in (0,pi/2,pi/3):
            for atten in [1.,.5,0.]:
                T=records(last,rst,atten,theta)
                A=records(rival(q),rst,atten,theta,.75)
                for t in labels2:
                    path=law(T,honest[t][0])
                    close(path,law(T,honest[t][1]))
                    J=law(T,impostors['triple'][t])
                    if not rst:
                        close(path,J)
                    close(marginals(path),marginals(J))
                    close(marginals(path),marginals(law(A,impostors['rival'][t])))
    print('648 transcript laws matched the product benchmark. Both countermodels passed the marginal tests.')
    for name,R,E,k in [('reference',None,last,1.),('odd shells',models['triple'],last,1.),
                       ('Dicke fitted',models['rival'],rival(q),.75),('Dicke independent sign',models['rival'],rival(0.),.75)]:
        T=records(E,False,keep=k)
        S=records(E,True,keep=k)
        def calc(t):
            return honest[t][0] if R is None else axial(R,*t)
        g=np.zeros((2,3))
        for i,axis in enumerate('ZYX'):
            score=[s,r*s,r][i]
            for (a,b) in product([1,-1],repeat=2):
                M=law(T,calc(((axis,a),(axis,b))))
                g[0,i]+=a*(score@M.sum(axis=1))/4
                g[1,i]+=b*(score@M.sum(axis=0))/4
        close(g,q)
        def echo(T0):
            return sum(a*(law(T0,calc((('Z',a),('Z',b)))).sum(axis=0)@s)/4 for a,b in product([1,-1],repeat=2))
        e=echo(T)
        close(e,0 if name=='Dicke independent sign' else q/4)
        close(echo(S),0.)
        _,_,rr,ss=signs(law(S,calc(x)))
        print('%-23s  six %.9f  H %.9f  reset rr %.9f  reset ss %.9f'%(name,g.min(),abs(e),abs(rr),ss if abs(ss)>1e-10 else 0.))
        if name=='reference':
            close(rr,q*q)
            close(ss,0.)
        if name=='odd shells':
            close(rr,0.)
        if name=='Dicke fitted':
            close(ss,-1/12)
    R=records(last,True)
    O=np.einsum('a,b,abij->ij',r,r,R)
    mask=np.diag((weights==2).astype(float))
    close(mask@O@mask,O)
    close(np.linalg.norm(O,2),3/8)
    close(np.trace(O@shell(2)),1/4)
    print('Product witness. Norm 3/8, two-excitation symmetric expectation 1/4.')

def pair_width(n):
    d=1+isqrt(n-1)
    a=(n-d)//2
    b=a+d
    mu=F(n,2)
    V0=(mu-n//2)*((n+1)//2-mu)
    V1=(mu-a)*(b-mu)
    assert V0<F(n,4)<=V1
    assert (d-1)**2<n<=d*d
    mix=(F(n,4)-V0)/(V1-V0)
    p={}
    for k,z in [(a,mix*(b-mu)/d),(b,mix*(mu-a)/d),
                (n//2,(1-mix)/2),((n+1)//2,(1-mix)/2)]:
        p[k]=p.get(k,0)+z
    assert sum(p.values())==1 and min(p.values())>=0
    assert sum(w*j for j,w in p.items())==mu
    assert sum(w*(j-mu)**2 for j,w in p.items())==F(n,4)
    # Hypergeometric probabilities of 00,11 and the middle matrix elements.
    def avg(f):
        return sum(w*f(j) for j,w in p.items())/(n*(n-1))
    assert avg(lambda j:j*(j-1))==avg(lambda j:(n-j)*(n-j-1))==avg(lambda j:(n-j)*j)==F(1,4)
    return d+1

def costs():
    widths=[pair_width(n) for n in range(2,1001)]
    for n in (2,3,4,8,16,32,64,128,256,512,1000):
        coef=[comb(n,k) for k in range(n+1)]
        cumulative=[0]
        for w in coef:
            cumulative.append(cumulative[-1]+w)
        for D in range(1,n+2):
            a=(n+1-D)//2
            mass=cumulative[a+D]-cumulative[a]
            if n<=64:
                assert mass==max(cumulative[b+D]-cumulative[b] for b in range(n+2-D))
            if mass*100>=99*(2**n):
                break
        print('Slots %4d   all pairs %3d   full TV .01 %3d   full exact %4d'%(n,widths[n-2],D,n+1))
    print('Pair-width construction checked using rational moments at all sizes 2 through 1000.')

def certification():
    # The all-pairs singlet operator has a gap of two.
    gap=np.zeros((16,16))
    for i in range(4):
        for j in range(i):
            axes=list(range(8))
            axes[i],axes[j]=axes[j],axes[i]
            swap=np.eye(16).reshape((2,)*8).transpose(axes).reshape(16,16)
            gap+=(np.eye(16)-swap)/2
    sym=sum(shell(k) for k in range(5))
    close(gap@sym,0)
    assert np.linalg.eigvalsh(gap-2*(np.eye(16)-sym))[0]>-1e-12
    rng=np.random.default_rng(8041)
    s,r=np.array(keys).T
    O=np.einsum('a,b,abij->ij',r,r,records(last,True))
    ideal=sum(comb(4,k)*shell(k)/16 for k in range(5))
    def trace_dist(A,B):
        return np.sum(np.abs(np.linalg.eigvalsh(A-B)))/2
    for _ in range(300):
        L=rng.normal(size=(16,3))+1j*rng.normal(size=(16,3))
        u=rng.random()**3
        L=(sym+u*(np.eye(16)-sym))@L
        Q=L@dag(L)
        Q=(Q/np.trace(Q))*(weights[:,None]==weights[None,:])
        p=np.array([np.diag(Q).real[weights==k].sum() for k in range(5)])
        T=np.array([(4-k)*p[k]/4+(k+1)*p[k+1]/4 for k in range(4)])
        B=sum(p[k]*shell(k) for k in range(5))
        S=np.trace(gap@Q).real
        err=sqrt(max(S/2,0))
        C=np.trace(Q@O).real
        assert trace_dist(Q,B)<=err+1e-11
        assert abs(C)<=3*p[2]/8+1e-11
        assert 4*abs(C)/9+T[0]-T[1]/3<=p[0]+1e-11
        assert 4*abs(C)/9+T[3]-T[2]/3<=p[4]+1e-11
        tmax=max(abs(T-np.array([1.,3.,3.,1.])/8))
        cut=5*err+8*tmax/3+16*abs(C-3/32)/3
        assert trace_dist(Q,ideal)<=cut+1e-11
    print('Symmetric-subspace gap and 300 stationary-source perturbations checked.')

if __name__=='__main__':
    allchecks()
    costs()
    certification()
