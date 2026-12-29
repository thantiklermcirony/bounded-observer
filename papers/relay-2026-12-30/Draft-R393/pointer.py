"""Autonomous, energy-charged record. Synthetic and analytical checks."""
from math import log, exp, cos, sin, comb, sqrt, pi, cosh, tanh, log1p
import numpy as np
from scipy.linalg import expm
from scipy.special import xlogy, logsumexp, gammaln

def entropy(p):
    return -xlogy(p,p)-xlogy(1-p,1-p)

def binmass(n,p,k):
    return comb(n,k)*p**k*(1-p)**(n-k)

def finite():
    g=247/256
    lo=g*cos(.1)**2
    hi=(5+log(2)+.1)/(12-log(32))
    assert hi<.679<.955<lo
    fail=sum(binmass(256,.689,k) for k in range(210,257))
    miss=sum(binmass(256,.945,k) for k in range(210))
    print("8 clocks: min charged %.9f   low-price ceiling %.9f"%(lo,hi))
    print("count 210/256: false <= %.10g   miss <= %.10g"%(fail,miss))
    print("ready cost %.9f  detuned max %.10g"%(log1p(32*exp(-12)),.04/(128**2+.04)))
    for delta in [0,1.1,128]:
        h=np.array([[0,.1],[.1,delta]])
        for t in [1.,5*pi-1,5*pi,5*pi+1]:
            prob=abs(expm(-1j*t*h)[1,0])**2
            assert abs(prob-.04/(delta**2+.04)*sin(.5*t*sqrt(delta**2+.04))**2)<1e-10

def unknown():
    rng=np.random.default_rng(39334)
    for n in [2,3,7]:
        for D in [1,3,5]:
            def rnd(m):
                a=rng.normal(size=(m,m))+1j*rng.normal(size=(m,m))
                return a+a.conj().T
            A=rnd(n)
            K=rnd(n*(D+1))
            K[:n,:n]=0
            K*=.17/np.linalg.norm(K,2)
            Q=np.eye(n*(D+1))
            Q[:n,:n]=0
            G=np.kron(np.eye(D+1),A)+3*Q+K
            X=rnd(n)
            rho=X@X
            rho/=rho.trace()
            C=(rho@A).trace().real+sum(xlogy(y,y) for y in np.linalg.eigvalsh(rho))+logsumexp(-np.linalg.eigvalsh(A))
            assert abs(logsumexp(-np.linalg.eigvalsh(G))-logsumexp(-np.linalg.eigvalsh(A))-log1p(D*exp(-3)))<.17+1e-10
            for u in [0,.1,2.,5*pi,40.]:
                V=expm(-1j*u*G)[:,:n]
                p=(Q@V@rho@V.conj().T).trace().real
                assert C+1e-11>=p*(3-log(D))-entropy(p)-.17
    print("45 noncommuting unknown-source tests and nine joint partition bounds passed")

def path():
    print("path length  all-yes lower   sample history probability")
    for L in [2,8,32,64]:
        h=np.diag([sqrt((i+1)*(L-i))/L for i in range(L)],1)
        h=h+h.T
        assert abs(np.linalg.norm(h,2)-1)<1e-11
        times=np.linspace(pi*L/4,3*pi*L/4,51)
        psi=np.eye(L+1,dtype=complex)[0]
        prev=0.
        for t in times:
            f=expm(-1j*t*h)[:,0]
            assert abs(f[0]-cos(t/L)**L)<1e-10
            assert abs(abs(f[1])-sqrt(L)*abs(sin(t/L)*cos(t/L)**(L-1)))<1e-10
            psi=expm(-1j*(t-prev)*h)@psi
            psi[0]=0
            prev=t
        value=np.linalg.norm(psi)**2
        b=max(0.,sqrt(1-2**(-L))-pi*sqrt(L)/2*(2**(-L/2)+sqrt(L)*2**(-(L-1)/2)))**2
        assert value>=b-1e-10
        print(L,f"{b:.10f}",f"{value:.10f}" if value<1-1.e-10 else ">0.999999999")

def rate():
    # Thermal units with G=1. A finite version of the central-word shift.
    for b in [0.,.05,.15,.32]:
        for q in np.linspace(0,1,501):
            s=entropy((1+q)*.5)
            I=log(2)-s
            if I<=b:
                assert abs((q-I)-(q-max(0.,log(2)-s)))<1e-13
    print("tracial qubits  G=1  finite shift")
    print("n   log10 missed fraction    log multiplicity/n     net/n")
    for n in [1000,10000,100000,500000]:
        k=np.arange(n+1)
        counts=gammaln(n+1)-gammaln(k+1)-gammaln(n-k+1)
        l=int(n*tanh(1)/2)
        typical=k[abs(k-n/2)<=n**(2/3)]
        assert max(typical)+l<=n
        missed=np.setdiff1d(k,typical)
        logfail=(logsumexp(counts[missed])-n*log(2))/log(10)
        logratio=np.max(counts[typical]-counts[typical+l])
        lo=logratio
        hi=logratio+log1p(exp(-logratio))
        assert hi-lo<1e-9
        price=(2*l-hi)/n
        assert price<=log(cosh(1))+1e-10
        print(n,f"{logfail:.9f}",f"{hi/n:.9f}",f"{price:.9f}")
    print(f"limit {log(cosh(1)):.9f}")
    # An initial pure ground state has no positive drop without a bath.
    # Thermal helper entropy, energy and strictly positive unassisted price.
    s=0.
    v=1/(1+exp(1))
    z=1/(1+exp(2))
    C=log1p(exp(-2))
    delta=.01
    assert C>delta
    for l in [100,1000,10000]:
        vf=v+(s-entropy(z)+delta)/l
        gain=entropy(z)-s+l*(entropy(vf)-entropy(v))
        drop=-2*z+l*(v-vf)
        assert gain>0 and abs(C-delta-drop)<1e-10
    print(f"cold pure ground: C={C:.9f}, no bath 0, with 100 Gibbs auxiliaries per copy attainable {C-delta:.9f}")
if __name__=="__main__":
    finite()
    unknown()
    path()
    rate()
