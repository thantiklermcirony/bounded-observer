"""All data here are synthetic. Run with Python 3 and NumPy, assertions enabled."""
from fractions import Fraction as Q
from math import comb, pi, sin, cos, sqrt, acos
import numpy as np

P=2**40
# Density G=(sqrt(u)+beta*f*k)^2. Bounds also cover the parallel model.
assert sum(Q(140*(-1)**j*comb(3,j),4+j) for j in range(4))==1
beta=Q(22,7)/(4*P)
band=Q(1,2**20)
for N in [1,64,1000,1000000]:
    x,y,z=beta*N*Q(140,64),beta*N*3*420,beta*N*9*2520
    a=5*x
    b=12*y
    c=12*z+20*y*y
    good=x<=Q(1,4) and max(a,b,c)<=Q(1,32)
    if N<=1000:assert good
    print("load radius %d   sufficient smoothness certificate %s"%(N,good))
assert 2-band>Q(25,16) and 2+band<4
assert 3*Q(31,32)>1+Q(2,32) and 4-Q(9,32)>0
assert 3*(4-Q(5,32))>4+Q(9,32)
print("Exact pulse area, positive density, pressure and slope envelope passed.")
assert beta*Q(140,64)*3<Q(1,10**11)
assert Q(22,28)*(band+Q(1,10**11))<Q(75,10**8)
nodes,weights=np.polynomial.legendre.leggauss(20)
profile=140*((1-nodes*nodes)/4)**3
lift=(pi/(4*P))*2*sqrt(2.)*profile
for u in np.linspace(2-float(band),2+float(band),65):
    # Difference of roots rationalized before floating-point evaluation.
    angle=P*np.sum(weights*lift/(np.sqrt(u+lift)+np.sqrt(u-lift)))
    assert abs(angle-pi/2)<7.5e-7
    assert cos(angle)**2<5.625e-13
print("65 unmatched linear-load rotations within the uniform angle bound.")

def thermal(n,r):
    return np.array([((1+r)/2)**(n-x.bit_count())*((1-r)/2)**x.bit_count()
                     for x in range(2**n)])
def middle(n,r):
    return 0 if n%2 else comb(n,n//2)*((1-r*r)/4)**(n//2)
def outer(a):
    return np.outer(a,a.conj())
def dag(a):
    return a.conj().T
I=np.eye(2)
X=np.array([[0,1],[1,0]])
Y=np.array([[0,-1j],[1j,0]])
rng=np.random.default_rng(17521)
def haar(d):
    W=rng.normal(size=(d,d))+1j*rng.normal(size=(d,d))
    return np.linalg.qr(W)[0]
def blocks(n):
    d=2**n
    m=np.diag([float(2*i.bit_count()!=n) for i in range(d)])
    a=np.kron(X,m)
    b=np.kron(Y,m[::-1])
    assert np.max(abs(a@b+b@a))<1e-13
    return a,b,np.kron(I,m)
def project(K,M):
    return [np.eye(len(K))-M,(M+K)/2,(M-K)/2]
def obs(s):
    return np.real(np.diag(s)).reshape(2,-1).sum(axis=0)

# Check all-time product states, central sector and root-dependent statistics.
count=0
for n in range(1,6):
    a,b,M=blocks(n)
    d=len(M)
    Id=np.eye(d)
    for r in [.0125,.2,.71,1.]:
        p=thermal(n,r)
        w=1-middle(n,r)
        rho=np.kron(I/2,np.diag(p))
        for phase in [0.,.23,.79,1.26,pi/2]:
            K=cos(phase)*a+sin(phase)*b
            assert np.max(abs(K@K-M))<1e-13
            modes=project(K,M)
            assert np.max(abs(np.array([np.trace(E@rho) for E in modes])-[1-w,w/2,w/2]))<1e-13
            for g in [0.,.22,.58,pi/2,pi,2*pi]:
                U=Id+(cos(g)-1)*M-1j*sin(g)*K
                assert np.max(abs(U@dag(U)-Id))<1e-13
                out=U@rho@dag(U)
                prob=sin(g)**2*sin(phase)**2
                mean=(1-prob)*p+prob*p[::-1]
                assert np.max(abs(obs(out)-mean))<1e-13
                loc=out[:d//2,:d//2]+out[d//2:,d//2:]
                assert np.max(abs(loc-np.diag(mean)))<1e-13
                if g==pi/2 and phase in [0.,pi/2]:
                    assert np.max(abs(out-np.kron(I/2,np.diag(mean))))<1e-13
                # Stress moments in dimensionless test units. Test both
                # a fixed baseline and a compensated mean density.
                z=.0067
                for lam in [0.,1.]:
                    u=2.0-lam*w*z*z
                    R=sqrt(u)*Id+z*K
                    G=R@R
                    mu=np.trace(G@out)
                    var=np.trace(G@G@out)-mu**2
                    assert abs(mu-2-(1-lam)*w*z*z)<1e-13
                    assert abs(var-(4*u*w*z*z+w*(1-w)*z**4))<1e-13
                count+=1
print(count,"unitary histories, all spectral probabilities, records and both baseline variances passed.")

# A bounded-order realization using independent helpers.
def tens(ls):
    ans=np.eye(1)
    for el in ls: ans=np.kron(ans,el)
    return ans
n=3
Id=np.eye(4)
for mask in range(2**n):
    Ks=[np.kron(Y,X) if (mask>>i)&1 else np.kron(X,I) for i in range(n)]
    K=sum(tens([Id]*i+[Ks[i]]+[Id]*(n-i-1)) for i in range(n))
    E,V=np.linalg.eigh(K)
    inp=tens([np.kron(I/2,np.diag([.6,.4]))]*n)
    prob=np.diag(dag(V)@inp@V).real
    for i in range(n+1):
        assert abs(prob[np.isclose(E,2*i-n)].sum()-comb(n,i)/2**n)<1e-12
    W=(V*np.exp(-1j*pi*E/2))@dag(V)
    out=tens([np.kron(I/2,np.diag([.4,.6] if (mask>>i)&1 else [.6,.4])) for i in range(n)])
    assert np.max(abs(W@inp@dag(W)-out))<1e-12
print("All eight subsets of three parallel comparisons have the same binomial load spectrum.")

# A coherent external apparatus with three kinetic lines and a two-state
# meter. Vary noncommuting probes on the external space between contacts.
# The common model predicts the entire external density matrix, not just rates.
count=0
for n in range(1,4):
    a,b,M=blocks(n)
    d=len(M)
    for r in [.2,.81]:
        p=thermal(n,r)
        w=1-middle(n,r)
        # Include logical coherences. The pointer and extra degenerate bit
        # are prepared independently of the external system and logical pair.
        E=haar(12)[:,0].reshape(2,6)
        target=sum(outer(v) for v in E)
        ext=[haar(6) for _ in range(4)]
        allJ=[]
        for k in [0,1,-1]:
            J=np.eye(6,dtype=complex)
            for j,A in enumerate(ext):
                # Scalar kinetic action and a k-sensitive stress probe.
                H=np.kron(np.diag([-.23,0.,.23]),I)+np.kron(np.eye(3),k*X+.1*k*k*Y)
                vals,vec=np.linalg.eigh(H)
                J=A@(vec*np.exp(-1j*(j+1)*vals))@dag(vec)@J
            allJ.append(J)
        ideal=sum(t*J@target@dag(J) for J,t in zip(allJ,[1-w,w/2,w/2]))
        for phase in [0.,pi/5,pi/2]:
            K=np.kron(np.diag([1.,0.]),a)+np.kron(np.diag([0.,1.]),cos(phase)*a+sin(phase)*b)
            modes=project(K,np.kron(I,M))
            U=sum(np.kron(Q,J) for Q,J in zip(modes,allJ))
            inner=np.kron(I/2,np.diag(p))
            rho=sum(np.kron(np.kron(np.outer(I[i],I[j]),inner),np.outer(E[i],E[j].conj()))
                    for i in range(2) for j in range(2))
            out=U@rho@dag(U)
            observed=np.trace(out.reshape(2*d,6,2*d,6),axis1=0,axis2=2)
            assert np.max(abs(observed-ideal))<2e-12
            count+=1
print(count,"joint external states agreed after four coherent interventions.")

count=0
for n in range(1,5):
    a,b,M=blocks(n)
    d=len(a)
    for r in [.125,.6,1.]:
        w=1-middle(n,r)
        p=thermal(n,r)
        rho=np.kron(I/2,np.diag(p))
        for z in [0.,.3,.8,1.,-.75,.25+.64j]:
            meters=[np.array([1.,0.]),np.array([1.,0.]),np.array([z,sqrt(1-abs(z)**2)])]
            success=0.
            D=.5*np.sum(abs(np.linalg.eigvalsh(outer(meters[1])-outer(meters[2]))))
            assert abs(D**2+abs(z)**2-1)<1e-12
            for sign,K in [(1,a),(-1,b)]:
                U=sum(np.kron(phase*E,v[:,None]) for E,phase,v in
                      zip(project(K,M),[1.,-1j,1j],meters))
                out=U@rho@dag(U)
                signal=np.trace(out.reshape(d,2,d,2),axis1=1,axis2=3)
                meter=np.trace(out.reshape(d,2,d,2),axis1=0,axis2=2)
                expected=(1-w)*outer(meters[0])+w*(outer(meters[1])+outer(meters[2]))/2
                assert np.max(abs(meter-expected))<1e-12
                prob=obs(signal)
                success+=.5*prob[(sign<0)::2].sum()
            assert abs(success-(.5+r*(1+np.real(z))/4))<1e-12
            assert success<=.5+r*(1+sqrt(max(0.,1-D**2)))/4+1e-12
            count+=1
print(count,"partial-monitor tests, including a complex overlap, passed.")

# A bistochastic transition table from arbitrary pointer and ancilla unitaries.
count=0
for n in range(1,6):
    d=2**n
    weights=np.tile([i.bit_count() for i in range(d)],2)
    step=weights[None,:]-weights[:,None]
    for r in [.01,.2,.81,1.]:
        p=np.tile(thermal(n,r)/2,2)
        g=-(1-r*r)*p/(2*r)
        arr=p[:,None]*step-(g[None,:]-g[:,None])
        assert np.min(arr-r*p[:,None]*abs(step))>-1e-12
        for run in range(8):
            U=haar(2*d)
            # rows are incoming. Columns are labeled by complemented output.
            T=abs(U.T.reshape(2*d,2,d)[:,:,::-1].reshape(2*d,2*d))**2
            excess=p@T@weights-n*(1-r)/2
            assert excess+1e-12>=r*np.sum(p[:,None]*T*abs(step))
            moved=2*weights!=n
            prob=abs(np.diag(U))**2
            assert r*(p[moved]@prob[moved])<=excess+1e-12
            w=p[moved].sum()
            angles=np.arccos(np.sqrt(prob[moved]))**2
            lower=acos(sqrt(max(0.,min(1.,excess/(r*w)))))
            assert p[moved]@angles+1e-12>=w*lower**2
            count+=1
print(count,"transport and return-amplitude inequalities passed.")

# Classification of the closest-to-optimal single bit rotations.
for r in [.01,.21,.89,1.]:
    for t in np.linspace(0,pi/2,257):
        excess=r*cos(t)**2
        assert abs(acos(sqrt(excess/r))-t)<1e-10
print("1028 one-bit rotations saturated the finite-error bound.")
for n,r in [(1,.2),(2,.2),(3,.2),(64,.2),(64,.8),(1000,.1)]:
    w=1-middle(n,r)
    # A fair coin breaks a majority tie.
    p=(1-r)/2
    hit=sum(comb(n,k)*(1-p)**(n-k)*p**k for k in range((n+1)//2))
    if n%2==0:hit+=middle(n,r)/2
    print("N=%4d r=%.2f active %.9f action %.9f majority %.9f"%(n,r,w,pi*sqrt(w)/2,hit))
