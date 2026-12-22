"""Finite laboratory diagnostic. All inputs are models or simulated counts."""
import itertools as it
from math import pi, exp, log, sqrt
import numpy as np
from functools import reduce
if not __debug__:raise RuntimeError("Run with assertions enabled.")
def check(x,y,tol=2e-10):
    np.testing.assert_allclose(x,y,rtol=tol,atol=tol)
I=np.eye(2)
X=np.array([[0.,1],[1,0]])
Y=np.array([[0.,-1j],[1j,0]])
Z=np.diag([1.,-1])
N=(I-Z)/2
pauli=dict(I=I,X=X,Y=Y,Z=Z)
def p(word):
    return reduce(np.kron,[pauli[c] for c in word]).astype(complex)
def adj(x):return np.conjugate(x).swapaxes(-1,-2)
def spectral(H):
    e,V=np.linalg.eigh(H)
    def kernel(A,rate=1.,sign=1):
        D=e[:,None]-e[None,:]
        return V@((adj(V)@A@V)*(rate/(rate-sign*1j*D)))@adj(V)
    return kernel
def strings(n):
    for w in it.product('IXYZ',repeat=n):
        yield ''.join(w)
def menus(seed='XII',limit=2):
    labels=[seed]+[w for w in strings(len(seed)) if
        sum(x!='I' for x in w)<=limit and
        sum(c!=d and c!='I' and d!='I' for c,d in zip(w,seed))%2]
    return labels
def response(H,seed='XII',rate=1.,limit=2):
    basis=np.array([p(w) for w in menus(seed,limit)])
    R=spectral(H)
    return np.einsum('aij,bji->ab',basis,R(basis,rate)).real/H.shape[0]
def matrix(C):
    U=C.copy()
    U[:,0]*=-1
    U[0,0]+=1
    return (U+U.T)/2
def direct():
    H=2*pi*np.eye(8)
    for k in ([0,1],[4,7]):H[np.ix_(k,k)]=pi/2*(I-X)
    return H
def models():
    return [direct(),pi/2*(p('III')-p('IIX')+np.kron(N,p('II')-p('XI'))),
        pi/2*(p('III')-p('IXX')+np.kron(I-N,p('II')-p('XI'))),
        pi/2*(p('ZZI')+p('IIZ'))*6/pi*np.arcsin((3/16)**.25),
        p('ZZZ')/2,p('ZZI')/2]
def small(M):return np.linalg.eigvalsh(M)[0]

def wide(k=2,n=3):
    return [w for w in strings(n) if 0<sum(t!='I' for t in w)<=k]
def signed(n=3):
    for i in range(n):
        for c in ['X','Y']:
            for sign in [-1,1]:yield 'I'*i+c+'I'*(n-i-1),sign
def pauli_coefs(H,words):
    return np.array([(p(w)@H).trace().real/len(H) for w in words])
def waits(H,t):
    # A callable means a specified distribution. A scalar is a fixed duration.
    if callable(t):return t(H)
    e,Q=np.linalg.eigh(H)
    U=(Q*np.exp(-1j*t*e))@adj(Q)
    return lambda A:adj(U)@A@U
def arrayC(P,U):
    return np.einsum('aij,bji->ab',P,U(P)).real/P.shape[1]
def blockC(C,f):
    # (J,a) -> J + a f
    B=np.column_stack((np.eye(len(f)),f))
    return B.T@(np.eye(len(f))-(C+C.T)/2)@B
def experiment(H,fields,times,k=2):
    words=wide(k)
    P=np.array([p(w) for w in words])
    acc=[]
    for f,t in zip(fields,times,strict=True):
        U=waits(H+f,t)
        coeff=pauli_coefs(f,words)
        check(np.einsum('i,ijk->jk',coeff,P),f)
        acc.append(blockC(arrayC(P,U),coeff))
    return np.mean(acc,axis=0)
def eigen(M):
    e,Q=np.linalg.eigh(M)
    if abs(Q[-1,0])<1e-12:return e,None
    return e,Q[:-1,0]/Q[-1,0]
def roll(H,t):
    plus=np.ones(8)/sqrt(8)
    minus=np.array([(-1.)**i.bit_count() for i in range(8)])/sqrt(8)
    e,V=np.linalg.eigh(H)
    return abs(minus@((V*np.exp(-1j*t*e))@adj(V))@plus)**2
def symmetry(H,names):
    P=np.array([p(w) for w in names])
    return np.einsum('aij,bji->ab',P,spectral(H)(P)).real/len(H)
def full_angle():
    return pi/(2*sqrt(2))
def anticommutes(a,b):
    return sum(i!=j and i!='I' and j!='I' for i,j in zip(a,b))%2
def clockfree():
    H=p('ZZZ')
    fields=[s*p(w) for w,s in signed()]
    times=[full_angle()]*12
    M=experiment(H,fields,times)
    weights=[anticommutes(w,'ZZZ')+sum(anticommutes(w,f) for f,_ in signed())/12
             for w in wide()]+[1.]
    check(M,np.diag(weights))
    check(small(M),1/3)
    print('All pair terms, 12 signed fields, 37-dimensional test')
    print('Three-body gap at best wait %.9f; exact diagonal classes'%small(M),
        [(f'{v:.6f}',weights.count(v)) for v in sorted(set(weights))])
    for theta in [0,.1,.5,1.,1.2,2.4,pi]:
        check(experiment(H,fields,[theta/sqrt(2)]*12),np.sin(theta)**2*M)
    # A large common error in the wait is harmless under the null.
    wc=wide()
    rng=np.random.default_rng(27329)
    for k in range(45):
        J=sum(c*p(w) for c,w in zip(rng.normal(size=len(wc)),wc))*10**rng.uniform(-3,4)
        m=experiment(J,fields,rng.uniform(.001,6,size=12))
        vec=np.r_[pauli_coefs(J,wc),1.]
        check(m@(vec/np.linalg.norm(vec)),0.,5e-9)
        check(small(m),0.,5e-9)
    print('45 pair models over seven orders of input scale, unrelated waits in all 12 fields, exact null to numerical precision')
    for name,H in zip(['R15 writer','Pair A','Pair B','Wider pair','ZZZ half','ZZI half'],models()):
        m=experiment(H,fields,times)
        print('%-11s  old one-third %.9f  field gap %.9f  timer gap %.9f'%(
            name,roll(H,1/3),abs(small(m)),abs(small(matrix(response(H,rate=pi))))))
    check(roll(models()[0],1/3),3/16)
    check(roll(models()[3],1/3),3/16)
    check(small(experiment(models()[3],fields,times)),0.)
    # Three controls resolving a heavily degenerate Hamiltonian.
    fields=[np.zeros((8,8)),p('ZII')+2*p('IZI')+4*p('IIZ'),p('XII')+p('IXI')+p('IIX')]
    for H in [p('ZZI')+p('IZZ'),p('ZZZ'),direct(),p('III')]:
        constant=pauli_coefs(H,wide(3))
        for k in (2,3):
            M=experiment(H,fields,[spectral]*3,k)
            e,fit=eigen(M)
            if k==3 or np.linalg.norm(constant[[sum(q!='I' for q in w)==3 for w in wide(3)]])<1e-12:
                assert abs(e[0])<1e-10 and e[1]>1e-6
                check(fit,pauli_coefs(H,wide(k)),tol=2e-8)
            else:assert e[0]>1e-6
    print('Three control configurations reconstruct all 63 traceless coefficients even in degenerate examples')
    # One-qubit drift plus a commuting field cannot select a splitting.
    M=experiment(p('ZII'),fields[:2],[spectral]*2,2)
    assert (np.linalg.eigvalsh(M)<1e-10).sum()>1
    print('Dropping the transverse setting leaves multiple laws')
    # An alias at a single common return.
    check(experiment(p('ZZZ'),[s*p(f) for f,s in signed()],[pi/sqrt(2)]*12),np.zeros((37,37)))
    print('Full-turn alias removes all information')


def rational_writer():
    # Independent exact rational construction from R15's two 2x2 blocks.
    # R applied to spectral block a,b multiplies it by (1+i*(a-b))/(1+(a-b)^2).
    import sympy as sp
    unit=sp.eye(8)
    project=[]
    for j in [1,-1]:
        U=sp.zeros(8)
        for i,k in [(0,1),(4,7)]:
            v=unit[:,i]+j*unit[:,k]
            U+=v*v.T/2
        project.append(U)
    project.append(unit-sum(project,sp.zeros(8)))
    check(np.array(project[1]+2*project[2],float)*pi,direct())
    spP=[sp.Matrix(p(w)).applyfunc(lambda x:sp.nsimplify(x)) for w in menus()]
    def average(A):
        return sum(((1+sp.I*(i-j))*a*A*b/(1+(i-j)**2) for i,a in enumerate(project)
                    for j,b in enumerate(project)),sp.zeros(8))
    turns=[average(P) for P in spP]
    C=sp.Matrix([[(P*T).trace().expand()/8 for T in turns] for P in spP])
    S=sp.diag(1,*([-1]*14))
    M=sp.diag(1,*([0]*14))-(C*S+S*C.T)/2
    assert all(x.is_Rational for x in M)
    check(np.array(M,float),matrix(response(direct(),rate=pi)))
    l=sp.Rational(23,100)
    pivots=[]
    A=M-l*sp.eye(15)
    for k in range(15):
        val=A[k,k]
        assert val>0
        pivots.append(val)
        A=A-A[:,k]*A[k,:]/val
    assert A==sp.zeros(15)
    assert (M-sp.Rational(232,1000)*sp.eye(15)).det()<0
    print('Exact R15 timer gap between 23/100 and 232/1000')
    print('Positive rational elimination pivots at 23/100:',','.join(map(str,pivots)))
def time_order():
    # Check two measured correlations by independent integration of the
    # two possible time orderings. This identity uses a nonstationary state.
    rng=np.random.default_rng(32011)
    def rand(d):
        z=rng.normal(size=(d,d))+1j*rng.normal(size=(d,d))
        return (z+adj(z))/2
    for _ in range(24):
        A=rand(8)
        B=rand(4)
        J=np.kron(B,I)
        psi=rand(8)[:,0]
        rho=np.outer(psi,psi.conj())/np.vdot(psi,psi).real
        R=spectral(A)
        delayed=R(rho,sign=-1)
        assert np.linalg.norm(A@delayed-delayed@A)>1e-6
        def E(T):return np.trace(delayed@T).real
        probe=p('XII')
        Y0=probe-1j*(J@probe-probe@J)
        U=R(Y0)
        # First read with mean time 1/2, then the surviving exponential clock.
        both=E(R((Y0@U+U@Y0)/2,rate=2))
        cross=E((probe@U+U@probe)/2)
        score=both-2*cross+1
        check(both,E(U@U))
        check(score,E((U-probe)@(U-probe)))
        check(score,E(R(1j*((A-J)@probe-probe@(A-J)))@R(1j*((A-J)@probe-probe@(A-J)))))
        check(R(probe-1j*(A@probe-probe@A)),probe)
    print('24 nonstationary two-timer correlations give the same square as direct evolution')
def hidden():
    # No preparation randomization hides an active phase on |11>.
    A=np.diag([0.,0,0,1.])
    R=spectral(A)
    rho=np.diag([1.,0,0,0])
    def scores(D):
        return [np.trace(D@(R(p(w))-p(w))@(R(p(w))-p(w))).real for w in wide(1,2)]
    check(scores(rho),0.)
    assert sum(scores(np.eye(4)/4))>.9
    # Hidden subspace forever inaccessible at the interface.
    D=np.kron(I/2,np.diag([1.,0]))
    H=.76*np.kron(Z,I)
    for g in [0.,.28,2.,15.]:
        K=H+np.kron(X,N)+g*np.kron(I,X)
        R=spectral(K)
        state=R(D,sign=-1)
        v=0.
        for s in ['XI','YI','ZI']:
            Q=p(s)
            J=R(Q-1j*(H@Q-Q@H))-Q
            v+=np.trace(state@J@J).real
        if g==0:check(v,0.)
        else:assert v>1e-6
        print(f'Hidden coupling, exterior rotation {g:.2f}, residual {abs(v):.8f}')
    # Tiny average score with a large generator discrepancy on a rare sector.
    for eps in [.01,.0001]:
        state=np.kron(I/2,np.diag([1-eps,eps]))
        K=1e5*np.kron(Z,N)
        R=spectral(K)
        Q=p('XI')
        v=np.trace(state@(Q-R(Q))@(Q-R(Q))).real
        check(v,eps)
        print(f'Rare active exterior mass {eps:g}, maximum coupling 100000, residual {v:.8f}')
    # A correlated stationary source with identical bounded readings.
    H=sum(p(w) for w in ['ZIII','IZII','IIZI','IIIZ'])
    b=np.exp(-.38*H.diagonal().real)
    G=np.diag(b/b.sum())
    S=G+0.8*np.min(G.diagonal())*p('ZZZZ')
    assert np.min(np.linalg.eigvalsh(S))>0
    check(H@S,S@H)
    for w in wide(3,4):check(np.trace((S-G)@p(w)),0.)
    check(np.trace(S@H),np.trace(G@H))
    assert np.linalg.norm(S-G)>1e-4
    print('Four-spin stationary sources agree through three-site marginals, full parity difference %.9f'%np.trace((S-G)@p('ZZZZ')).real)
    # Worst-case timing controls. At large frequency every wait can be rounded
    # to either of two nearby phases, giving a false positive without a trusted clock.
    words=menus()
    P=np.array([p(w) for w in words])
    B=p('ZII')/2
    C=sum(arrayC(P,waits(B,r*pi/3)) for r in [-1,1])/2
    check(small(matrix(C)),.5)
    print('Untrusted two-phase wait gives false timer gap 0.5 for a one-site generator')


def shots():
    n=3800
    cut=.05
    shift=.23-cut
    alpha=exp(-n*cut**2/2)
    beta=15*exp(-n*shift**2/(16+4*shift/3))
    print('Timer plan',n*15**2,'shots, null tail <= %.8f, R15 miss <= %.8f'%(alpha,beta))
    assert max(alpha,beta)<.01
    rng=np.random.default_rng(5083)
    for name,H in [('R15',direct()),('wider',models()[3])]:
        C=response(H,rate=pi)
        counts=rng.binomial(n,np.clip((1+C)/2,0,1))
        gap=small(matrix(2*counts/n-1))
        assert (gap>cut)==(name=='R15')
        print('One simulated',name,'decision','reject' if gap>cut else 'retain', 'at 0.05')
    n=380*12
    shift=1/3-cut
    alpha=exp(-n*cut**2/(2*(1+1/6)))
    beta=37*exp(-n*shift**2/(39+8*shift/3))
    print('Field plan',n*36**2,'shots, null tail <= %.8f, ZZZ miss <= %.8f'%(alpha,beta))
    assert max(alpha,beta)<.01

if __name__=='__main__':
    clockfree()
    rational_writer()
    time_order()
    hidden()
    shots()
