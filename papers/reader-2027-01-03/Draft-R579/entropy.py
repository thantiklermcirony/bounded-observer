"""R579 information cost checks. Nats except where a count is explicitly in bits."""
import itertools
import math
from collections import Counter
from fractions import Fraction as F
import numpy as np
from numpy.linalg import eigvalsh,norm

rng = np.random.default_rng(57909)
def S(p):
    return -sum(x*math.log(x) for x in p if x>1e-14)

def ent(rho):
    w = eigvalsh(rho)
    assert min(w)>-1e-12 and abs(w.sum()-1)<1e-12
    return S(w)

def sharp():
    change = {(0,1):(1,0),(1,0):(0,1),(1,1):(2,0),(2,0):(1,1)}
    for j in range(601):
        a = F(j,1200)
        p = [a,1-2*a,a]
        q = [(1-a)/2,a,(1-a)/2]
        z = {(v,b):F(0) for v in range(3) for b in range(2)}
        for v,b in z:
            k = change.get((v,b),(v,b))
            assert sum(k)==v+b
            z[k] += p[v]/2
        assert [z[v,0]+z[v,1] for v in range(3)]==q
        assert sum(z[v,1] for v in range(3))==F(1,2)
        delta = sum(2*(v-1)*(b-F(1,2))*s for (v,b),s in z.items())
        assert delta==3*a-1
        w = (1+delta/(1-a))/2
        gap = S(q)-S(p)
        cost = float(1-a)*(math.log(2)-S([w,1-w]))
        assert abs(gap-cost)<1e-12
        assert abs(gap-(S(q)+math.log(2)-S(z.values())))<1e-12
        assert float(delta**2)<=2*float(1-a)*gap+1e-12
        if j==401:
            ratio = float(delta**2)/(2*float(1-a)*gap)
            assert .99999<ratio<=1+1e-10
    print("601 exact ternary marginals and covariance identities. Near-equality squared ratio %.8f"%ratio)
    for n in range(1,13):
        c = Counter()
        for bits in itertools.product([0,1],repeat=n+1):
            key = tuple(sum(bits[i:i+2]) for i in range(n))
            c[key] += 1
        assert c[(1,)*n]==2 and len(c)==2**(n+1)-1
        total = 2**(n+1)
        h = S([x/total for x in c.values()])/math.log(2)
        assert abs(h-(n+1-2**(-n)))<1e-9
    print("All coin histories for N=1,...,12. N=12 output total correlation %.9f bits"%(1.5*n-h))

def star(x):
    return x.conj().T

def state(n):
    a = rng.normal(size=(n,n))+1j*rng.normal(size=(n,n))
    b = a@star(a)
    return b/np.trace(b)

def distance(a,b):
    return np.abs(eigvalsh(a-b)).sum()/2

def g(e,n):
    x = min(e,1-1/n)
    return S([x,1-x])+x*math.log(n-1)

def word(h,times,states):
    w = np.eye(len(h))
    for t,state0 in zip(times,states):
        w = w@(np.exp(1j*t*h)[:,None]*state0)
    return np.trace(w)

def verify(count):
    h = np.array([-1.,0.,1.])
    k = np.array([-.5,.5])
    H = (h[:,None]+k[None,:]).ravel()
    mixed = int(count%2)
    pr = [.25,.75] if mixed else [1.]
    rho = [state(3) for _ in pr]
    sig = [state(3) for _ in pr]
    tau = state(2)
    start = tau.copy()
    D = sum(p*(ent(b)-ent(a)) for a,b,p in zip(rho,sig,pr))
    N = 10
    m = int(rng.integers(1,5))
    ts = rng.normal(size=m)
    ts *= .6*2**(1-m)/sum(abs(ts))
    letters = rng.integers(0,len(pr),size=m)
    bp = word(h,ts,[rho[a] for a in letters])
    bq = word(h,ts,[sig[a] for a in letters])
    err = info = sum_s = var_change = cov = 0.
    vm = lambda m0,h0: np.diag(m0).real@h0**2-(np.diag(m0).real@h0)**2
    for _ in range(N):
        U = np.zeros((6,6),dtype=complex)
        for x in np.unique(H):
            ix = np.flatnonzero(H==x)
            shp = (len(ix),len(ix))
            U[np.ix_(ix,ix)] = np.linalg.qr(rng.normal(size=shp)+1j*rng.normal(size=shp))[0]
        assert norm(U*H-H[:,None]*U)<1e-13
        joint = [U@np.kron(a,tau)@star(U) for a in rho]
        eta = [np.trace(a.reshape(3,2,3,2),axis1=1,axis2=3) for a in joint]
        mem = [np.trace(a.reshape(3,2,3,2),axis1=0,axis2=2) for a in joint]
        t = sum(p*y for p,y in zip(pr,mem))
        a = sum(p*(ent(y)-ent(x)) for p,y,x in zip(pr,eta,rho))
        ij = a+ent(t)-ent(tau)
        assert ij>=-1e-11
        info += ij
        sum_s += a
        err += sum(p*distance(x,y) for p,x,y in zip(pr,eta,sig))
        w1 = word(k,ts,[tau]*m)
        w2 = word(k,ts,[t]*m)
        w3 = word(H,ts,[joint[i] for i in letters])
        assert abs(w3-bp*w1)<1e-11
        assert abs(w3-bq*w2)<=sum(2*distance(joint[i],np.kron(sig[i],t)) for i in letters)+1e-11
        assert 2*sum(p*distance(y,np.kron(x,t))**2 for p,x,y in zip(pr,eta,joint))<=ij+1e-11
        if not mixed:
            C = np.diag(joint[0]).real@np.kron(h,k)-(np.diag(eta[0]).real@h)*(np.diag(t).real@k)
            assert 4*C**2<=2*vm(eta[0],h)*ij+1e-11
            var_change += vm(rho[0],h)-vm(eta[0],h)
            cov += C
        tau = t
    assert abs(info-(sum_s+ent(tau)-ent(start)))<1e-11
    e = err/N
    B = D+g(e,3)+math.log(2)/N
    assert info/N<=B+1e-11
    c = 2**(1-m)-sum(abs(ts))/2
    assert c>0
    assert abs(bp-bq)<= (2/N+sum(math.sqrt(2*B/pr[i])+2*e/pr[i] for i in letters))/c+1e-11
    if not mixed:
        vo = vm(sig[0],h)
        assert abs(var_change-vm(tau,k)+vm(start,k)-2*cov)<1e-11
        assert abs(vm(rho[0],h)-vo)<=4*e+1/(4*N)+math.sqrt(2*(vo+4*e)*B)+1e-11
        assert abs(np.diag(rho[0]-sig[0]).real@h)<=1/N+2*e+1e-11

if __name__=="__main__":
    sharp()
    for j in range(100):
        verify(j)
    print("1000 fresh quantum inputs in 100 streams. Entropy, variance and mixed-word estimates passed.")
