"""Check Layers.  No experimental observations.  Natural logarithms."""
from math import exp, log, tanh, cosh, pi, sqrt, comb, log1p
import itertools
import numpy as np
from scipy.special import gammaln, logsumexp
from scipy.linalg import expm
from scipy.integrate import quad

def rate(x):
    if abs(x)==1:
        return log(2)
    return .5*((1+x)*log1p(x)+(1-x)*log1p(-x))

def logp(n,j):
    return gammaln(n+1)-gammaln(j+1)-gammaln(n-j+1)-n*log(2)

def evidence(n,a,G):
    # T = pi/(2g), beta = 1.
    assert n%2==a%2
    k=np.arange(n+1)
    s=2*k-n
    h=-G*s + G*np.maximum(abs(s)-a,0)
    assert abs(np.ptp(h)-2*G*n)<1e-9
    l=logp(n,k)
    normalized=np.exp(l-logsumexp(l))
    cost=logsumexp(l-h)+normalized@h
    gap=h[:-1]-h[1:]
    lp=logp(n-1,k[:-1])
    assert abs(np.exp(lp)@gap-2*G)<1e-7
    bad=abs(s[:-1]+1)>a
    err=logsumexp(lp[bad])
    assert np.max(abs(gap[~bad]-2*G))<1e-9
    assert np.allclose(abs(gap[bad]-2*G),2*G)
    # Population finite lower bound (2) with m=n
    lo=int(.5*n-2*sqrt(n))
    end=n-lo
    T=pi/(2*G)
    lb=0.
    for j in range(end+1,(n+a)//2+1):
        excess=err-min(lp[lo],lp[j-1])
        if excess>0:
            continue
        rhs=1-normalized[lo:end+1].sum()+exp((-2*G*(j-end)-l[j])/n)
        rhs+=2*sqrt(2)*(j-lo)*sqrt(2*n*T/pi)*exp(excess/2)+4/(pi*n*T)
        lb=max(lb,-log(rhs)-2/n)
    assert lb<=cost/n+1e-8
    return -err/n,lb,cost/n

def kron(*ops):
    out=np.ones((1,1),complex)
    for op in ops: out=np.kron(out,op)
    return out
def tr(a):
    return np.trace(a)
def adj(x):
    return x.conjugate().T
def eye(n): return np.eye(n,dtype=complex)
def checkmatrix():
    # Three sites plus a correlated spectator. Complementarity is imperfect.
    rng=np.random.default_rng(393)
    raw=rng.normal(size=(16,16))+1j*rng.normal(size=(16,16))
    H=(raw+adj(raw))*.3
    rho=kron(eye(8)/8,np.diag([.12,.88]))
    assert np.linalg.norm(H@rho-rho@H)>.05
    X=np.array([[0.,1.],[1.,0.]])
    Z=np.diag([1.,-1.])
    pairs=[]
    for i,angle in enumerate([.31,1.22,np.pi/2]):
        def lift(A):
            return kron(eye(2**i),A,eye(2**(3-i)))
        P,Q=lift(X),lift(np.cos(angle)*X+np.sin(angle)*Z)
        pairs.append((P,Q,.5j*(P@Q-Q@P)))
    n=3
    G=.8
    Hval=np.linalg.eigvalsh(H)
    logZ=logsumexp(-Hval)
    for u in [0.,.03,.5,1.,5.,40.]:
        t=u/n
        D=np.diag(np.exp(-1j*t*(np.log(np.diag(rho))+logZ)))
        U=expm(-1j*t*H)
        z=np.exp(-2j*G*t)
        ph=[[] for k in range(n+1)]
        delta=0.
        for i,(P,Q,Y) in enumerate(pairs):
            K=lambda a,b: tr(rho@a@adj(U)@b@U).real
            F=.5*(np.cos(2*G*t)*(K(P,P)+K(Q,Q))+np.sin(2*G*t)*(K(P,Q)-K(Q,P)))
            delta+=(1-F)/n
            B=(P+1j*Q)/2
            e=U@B-z*B@U
            f=U@adj(B)-z.conjugate()*adj(B)@U
            assert abs(tr(rho@(adj(e)@e+adj(f)@f))-2*(1-F))<1e-11
            for bits in itertools.product([-1,1],repeat=n-1):
                rest=iter(bits)
                M=rho.copy()
                for j,(_,_,Yj) in enumerate(pairs):
                    if j!=i: M=M@(eye(16)+next(rest)*Yj)
                pminus=tr(M@(eye(16)-Y)@D@U)
                pplus=tr(M@(eye(16)+Y)@D@U)
                assert abs(pminus-z*pplus-2*tr(M@D@adj(B)@e))<1e-11
                if i==0:
                    ph[bits.count(1)].append(pminus)
                    ph[1+bits.count(1)].append(pplus)
        for j in range(n):
            b=comb(n-1,j)/2**(n-1)
            assert abs(np.mean(ph[j])-z*np.mean(ph[j+1]))**2<=8*max(delta,0)/b+1e-11
    print("nonstationary 16-dimensional example: 72 edge identities and 18 layer bounds passed")
    for x in [.1,.5,3.]:
        res,err=quad(lambda u:2/pi/(1+u*u),0,np.inf,weight='cos',wvar=x)
        assert abs(res-exp(-x))<1e-8
    print("three half-Cauchy transforms passed")
if __name__=="__main__":
    checkmatrix()
    G=1.
    for q in [.4,.8]:
        goal=min(q,tanh(G))
        print(f"threshold {q:.2f}  limit exponent {rate(q):.7f}  limit price {G*goal-rate(goal):.7f}")
        print("n   -log(error)/n  finite_lower/n   actual_cost/n")
        for n in [100,1000,10000,50000]:
            print(n,*(f"{num:.7f}" for num in evidence(n,round(n*q),G)))
    print(f"G=1  full price {log(cosh(G)):.7f} starts at {rate(tanh(G))/log(2):.7f} bits/site")
