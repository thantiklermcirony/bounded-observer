"""R101. Mathematical and synthetic examples only. Run python -B check.py."""
import numpy as np
from math import sqrt, pi, comb
from fractions import Fraction as F

u=np.array([2.,1.])/sqrt(5)
v=u[::-1]

def adj(a):
    return a.conj().T

def lift(n,c,s):
    U=np.eye(2*n)
    for j in range(1,n):
        U[np.ix_([j,n+j-1],[j,n+j-1])]=[[c,s],[-s,c]]
    return U.reshape(2,n,2,n)

def ks(U,w):
    return np.einsum('ijkl,k->ijl',U,w)
def tr(a):
    return a.trace().real
def act(k,rho):
    return k@rho@adj(k)
def norm(a):
    return np.linalg.norm(a,2)
def close(a,b):
    assert np.allclose(a,b,atol=4e-11,rtol=4e-11)
def td(a,b):
    return abs(np.linalg.eigvalsh(a-b)).sum()/2
def ket(r):
    return np.outer(r,r.conj())

def hybrid_bounds(n,k,p,q,r):
    # Rational certificate, common event. R=r^2.
    # sqrt(P(v^n)) <= sum_h c_h sqrt(max P(pattern h))
    cs=[comb(n,h)*comb(n-h-1,k-h)*r**(n-h) for h in range(k+1)]
    # Use rational upper square roots. True event return error is eps.
    # sqrt(X-n*eps) <= sum c_h sqrt(P_h+n*eps), X=q^n.
    def hi(x):
        from math import isqrt
        return F(1+isqrt((x.numerator*10**200)//x.denominator),10**100)
    Delta=q**n
    # Find a conservative e=10^-j excluded by the amplitude inequality.
    for j in range(0,101):
        e=F(1,10**j)
        if Delta <= n*e:
            continue
        rhs=sum(c*hi(p**(n-h)*q**h+n*e) for h,c in enumerate(cs))
        if Delta-n*e>rhs**2:
            return j
    return 101

def accepted(U,r,n,patt):
    z=r
    for j in range(n):
        z=act(ks(U,v if j in patt else u)[1],z)
    return tr(z)
def ladder():
    # U acts within adjacent charge sectors. Outcome 1 contradicts a plus clue.
    n=3
    U=lift(n,3/sqrt(10),1/sqrt(10))
    c=np.ones(n)/sqrt(n)
    r=ket(c)
    pq=[]
    eps=[]
    for w in [u,v]:
        K=ks(U,w)[1]
        s=act(K,r)
        p=tr(s)
        pq.append(p)
        eps.append(td(s,p*r))
    close(pq,[.08,.6])
    close(.68+.12*(pq[1]-4*pq[0]),.7136)
    assert abs(accepted(U,r,2,set())-pq[0]**2)<=eps[0]
    assert abs(accepted(U,r,2,{0,1})-pq[1]**2)<=eps[1]
    print('Uniform three-level reader. Contradiction probabilities',*[round(t,8) for t in pq])
    print('Event trace errors',*[round(t,9) for t in eps])
    print('All contradictions on same input, actual then reset approximation')
    from itertools import combinations
    for m in range(1,12):
        a,b=accepted(U,r,m,set()),accepted(U,r,m,set(range(m)))
        if m in (1,2,3,5,10):
            print('%2d: %.10f %.10f | %.10f %.10f'%(m,a,pq[0]**m,b,pq[1]**m))
        if m<=2:
            continue
        bound=0
        for h in range(3):
            c_h=comb(m,h)*comb(m-h-1,2-h)*2**(m-h)
            e=max(accepted(U,r,m,set(S)) for S in combinations(range(m),h))
            assert e<=pq[0]**(m-h)*pq[1]**h+m*max(eps)+1e-11
            bound+=c_h*sqrt(e)
        assert sqrt(b)<=bound+1e-12
    j,m=min((hybrid_bounds(m,2,F(2,25),F(3,5),2),m) for m in range(3,70))
    assert j<101
    print('Ladder interpolation certificate: max event error > 10^(-%d) at n=%d.'%(j,m))
    # Exact no-go when p=0. Three consecutive v's have zero probability
    # under exact return on both inputs and zero chance for u.
    j=hybrid_bounds(3,2,F(0),F(6,25),2)
    print('For p=0, q=6/25 and span two, max event error > 10^(-%d).'%j)

def exchange():
    # Qubit reference. Each round refresh or read with equal probabilities.
    # Fresh mode transfers half the input coherence, while erasing populations.
    # The other mode consumes the reference and outputs a fair, incoherent qubit.
    F0=np.eye(2)/sqrt(2)
    F1=np.array([[0.,1.],[0.,0.]])/sqrt(2)
    F2=F1.T
    Fs=[F0,F1,F2]
    close(sum(adj(k)@k for k in Fs),np.eye(2))
    J=np.eye(2)/2
    rho=J+.1*np.array([[0.,1.],[1.,0.]])
    U=lift(2,12/sqrt(145),1/sqrt(145))
    DT=[]
    ps=[]
    for t in [u,v]:
        out=sum(act(K,ket(t)) for K in Fs)
        close(out,2*rho-J)
        K=ks(U,t)
        A=act(K[1],rho)
        p=tr(A)/2
        ps.append(p)
        sigma=p*J
        tau=.5*out+(.5-p)*J
        close(sigma+tau,rho)
        close(td(sigma,p*rho),p/10)
        DT.append(td(sigma,p*rho)+td(tau,(1-p)*rho))
    p,q=ps
    g=q-4*p
    close(g,float(F(69,14500)))
    # For independent same-sign probes on each round the channel is stationary
    # after all labels are discarded, but contradiction resets rho to J.
    print('Exact average return, qubit, p=%.9f q=%.9f score=%.9f'%(p,q,.68+.12*g))
    print('Return errors with labels kept',*[round(d,9) for d in DT])
    assert g>0
    for t,p in zip([u,v],ps):
        fn=lambda a:tr(act(ks(U,t)[1],a))/2
        assert abs(p-fn(J))>.001
        print('Two contradictions: actual %.9f, independence %.9f'%(p*fn(J),p*p))
        # Sum all label paths. A fresh reference and a retained one give the same
        # one-trial rate at every position but differ in their pair frequencies.
        refresh=sum(act(K,ket(t)) for K in Fs)
        paths={():rho}
        for _ in range(6):
            nxt={}
            for seq,block in paths.items():
                nxt[seq+(1,)]=fn(block)*J
                nxt[seq+(0,)]=.5*refresh*tr(block)+(.5*tr(block)-fn(block))*J
            paths=nxt
            close(sum(paths.values()),rho)
            close(sum(tr(block) for seq,block in paths.items() if seq[-1]),p)
        close(sum(tr(block) for seq,block in paths.items() if seq[:2]==(1,1)),p*fn(J))
    print('Six-use marginal stationarity and pair dependence verified for each prepared input.')
    # Two flags, neutral readiness bit. Always refill on blank, always use on ready.
    U=lift(2,6/sqrt(37),1/sqrt(37))
    PR=[]
    for t in [u,v]:
        ready=sum(act(K,ket(t)) for K in Fs)
        PR.append(tr(act(ks(U,t)[1],ready))/2)
    p,q=PR
    close(q-4*p,float(F(69,3700)))
    print('Readiness flag: p=%.9f q=%.9f score=%.9f'%(p,q,.68+.12*(q-4*p)))
def repeat():
    # Dark event for u, including both end sectors. Select only the
    # interior charge-one sign-1 output, for total energies 1 or 2.
    U=lift(3,2/sqrt(5),1/sqrt(5))
    c=np.ones(3)/sqrt(3)
    r=ket(c)
    p,q=[tr(act(np.diag([1.,1.,0.])@ks(U,t)[1],r)) for t in [u,v]]
    close(p,0)
    close(q,6/25)
    bound=F(6,25)**3/(F(33,4)**2+F(31,25))
    assert F(9,8)**2 > 1+F(6,25)
    print('Dark port: p=0 q=0.24. Event error >= 0.00019947')
    assert bound>F(19947,100000000)
    assert bound>F(19,100000)
    # Exact rational bisection for the pure-standard test.
    for g in [F(4,15),F(7,25)]:
        lo=F(0)
        hi=F(1,1000)
        for _ in range(40):
            x=(lo+hi)/2
            m=5*g/12-5*x/2
            if 10*x*(1+m+m*m)**2<m**6:lo=x
            else:hi=x
        print('Pure three-charge standard. Gain %.9f needs failure probability above approximately %.10g'%(.12*g,lo))

rng=np.random.default_rng(917)
def normal(n,m):
    return rng.normal(size=(n,m))+1j*rng.normal(size=(n,m))
def rad(M):
    return max(abs(np.linalg.eigvals(M)))

def random_instrument(a):
    d=len(a)
    # Kraus columns for neutral labels after a block-conserving unitary.
    z=np.r_[a,a+1]
    U=np.zeros((2*d,2*d),complex)
    for charge in np.unique(z):
        idx=np.where(z==charge)[0]
        T,_=np.linalg.qr(normal(len(idx),len(idx)))
        U[np.ix_(idx,idx)]=T
    close(U@adj(U),np.eye(2*d))
    return U.reshape(2,d,2,d)
def stress():
    for h in range(120):
        charges=np.asarray([[0,1],[0,1,2],[0,1,1,2],[0,.5,1,1.5]][h%4])
        d=len(charges)
        U=random_instrument(charges)
        V=random_instrument(charges)
        # Two Kraus operators with shifts 0 or -1.
        pairs=np.stack([U[0],V[1]]).transpose(0,2,1,3)/sqrt(2)
        R=normal(d,1+h%d)
        R=R@adj(R)
        R/=tr(R)
        evals,B=np.linalg.eigh(R)
        for m in [d,1+h%d]:
            P=B[:,-m:]
            Q=np.eye(d)-P@adj(P)
            X=[[adj(P)@A@P for A in row] for row in pairs]
            leak=max(norm(Q@A@P) for row in pairs for A in row)
            z=np.exp(1j*rng.uniform(size=(2,2))*2*pi)
            G=np.zeros((m*m,m*m),complex)
            S=G.copy()
            for i,(A,C) in enumerate(X):
                Z=[a*u[0]*A+b*u[1]*C for a,b in z]
                K=u[0]*A+u[1]*C
                G+=z[0,i]*z[1,i]*np.kron(K.conj(),K)
                S+=np.kron(z[1,0]*u[0]*A.conj()+z[1,1]*u[1]*C.conj(),Z[0])
            for j in range(1,5):
                err=abs(np.trace(np.linalg.matrix_power(S,j))-np.trace(np.linalg.matrix_power(G,j)))
                if m==d:assert err<1e-11
                assert err<=2*m*m*4**j*(d*j*leak)**(1/d)+1e-10
            if m==d:
                Kp=[u[0]*a+u[1]*b for a,b in X]
                Kq=[v[0]*a+v[1]*b for a,b in X]
                S0=sum(np.kron(k.conj(),k) for k in Kp)
                S1=sum(np.kron(k.conj(),k) for k in Kq)
                assert rad(S)<=rad(S0)+1e-9
                assert rad(S1)<=4*rad(S0)+1e-9
                p,q=[tr(sum(act(k,adj(P)@R@P) for k in L)) for L in [Kp,Kq]]
                assert q-4*p<.5
        # Pure return bound. All Kraus operators, with orthogonal leftovers.
        r=normal(d,1).ravel()
        r=r/np.linalg.norm(r)
        ops=np.concatenate([U,V],axis=0).transpose(0,2,1,3)/sqrt(2)
        A=ops[:,0]@r
        C=ops[:,1]@r
        eA=A@r.conj()
        eC=C@r.conj()
        leak0=1-np.linalg.norm(eA)**2
        leak1=1-np.linalg.norm(eC)**2
        x=np.linalg.norm(eA[[1,3]])
        y=np.linalg.norm(eC[[0,2]])
        L=len(np.unique(charges))
        for s,f in [(x,leak0),(y,leak1)]:
            assert s**(2*L)<=f*sum(s**j for j in range(L))**2+1e-10
        p,q=[np.linalg.norm(t[0]*A[[0,3]]+t[1]*C[[0,3]])**2 for t in [u,v]]
        D=np.mean([1-np.linalg.norm(t[0]*eA+t[1]*eC)**2 for t in [u,v]])
        assert leak0+leak1<=10*D+1e-10
        assert 5*(q-4*p)/12<=max(x,y)+2.5*D+1e-10
    print('120 shifted instruments including degenerate and fractional spectra passed.')
    print('Full and compressed trace comparisons, radii and pure-return tests passed.')

if __name__=='__main__':
    if not __debug__: raise RuntimeError('Run with assertions enabled')
    ladder()
    repeat()
    exchange()
    stress()
