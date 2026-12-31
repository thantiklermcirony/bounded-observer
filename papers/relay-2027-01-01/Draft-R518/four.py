"""Generated Jordan dimensions, sign tests and tolerances. No hardware data."""
import numpy as np
from fractions import Fraction as Q
from math import sqrt
if not __debug__:
    raise RuntimeError("Use normal Python with assertions enabled.")

def j(a,b):
    return (a@b+b@a)/2
def g(a,b):
    return np.trace(a@b).real
def projection(u):
    return np.outer(u,u.conj())
def closure(ps):
    basis=[]
    while True:
        before=len(basis)
        for a in ps if not before else [j(a,b) for a in basis for b in basis]:
            for _ in range(2):
                for b in basis:
                    a=a-b*g(b,a)
            n=np.linalg.norm(a)
            if n>1.e-8:
                basis.append(a/n)
        if before==len(basis):
            return basis

def rays(phase):
    m=np.eye(4,dtype=complex)
    for i,k in ((0,1),(0,2),(1,2),(2,3)):
        m[i,k]=(phase if (i,k)==(1,2) else 1)/sqrt(8)
        m[k,i]=m[i,k].conjugate()
    assert np.linalg.eigvalsh(m).min()>0
    v=np.linalg.cholesky(m).conj().T
    assert np.linalg.norm(v.conj().T@v-m)<1.e-12
    return [projection(u) for u in v.T]
for phase in (1j,1,-1,-1j):
    p=rays(phase)
    assert abs(g(sum(p),sum(p))-5)<1.e-12
    a,b,c,d=p
    pair=np.array([[g(i,k) for k in p] for i in p])
    assert np.allclose(pair,[[1,.125,.125,0],[.125,1,.125,0],[.125,.125,1,.125],[0,0,.125,1]])
    C=g(j(a,b),c)
    assert abs(C-complex(phase).real/(16*sqrt(2)))<1.e-12
    probs=[]
    for s in (1,-1):
        r=(a+b)/4+s*j(a,b)/2
        assert np.linalg.eigvalsh(r).min()>-1.e-12
        for t in (1,-1):
            probs.append((np.trace(r).real+t*g(r,c))/2)
    dim=len(closure(p))
    assert dim==(16 if abs(complex(phase).imag) else 10)
    assert abs(sum(probs)-1)<1.e-12 and abs(probs[0]-probs[1]-probs[2]+probs[3]-C)<1.e-12
    print("phase",phase,"Jordan dimension",dim,"sign law",*[f"{x:.8f}" for x in probs])

# Verify the pooled classical model exactly.
edges=[(0,1),(0,2),(1,2),(2,3)]
laws=[]
for i,k in edges+[(0,0)]*4:
    labels=list(range(4))
    labels[k]=labels[i]
    laws.append(labels)
for i in range(4):
    for k in range(i+1,4):
        mean=Q(sum(v[i]==v[k] for v in laws),8)
        assert mean==(Q(1,8) if (i,k) in edges else 0)
assert all(not (v[0]==v[1]==v[2]) for v in laws)
print("Repeated comparison agreement", (1+Q(1,8)**2)/2, (1+Q(1,8))/2)

# Conservative margins in primitive trace units.
t=Q(500,499)
assert t*(Q(135,1000)+Q(4,1000))<Q(14,100)
assert t*(Q(10,1000)+Q(4,1000))<Q(15,1000)
assert 3*(4+2*(4*Q(14,100)+2*Q(15,1000)))<16
assert (t*t*Q(32,1000))**2<Q(111,1000)**3
rng=np.random.default_rng(518)
for _ in range(250):
    p=rays(1j)
    tau=1+rng.uniform(0,.0006)
    def perturb(a):
        u=rng.normal(size=4)+1j*rng.normal(size=4)
        return ((1-.0006)*a+.0006*projection(u/np.linalg.norm(u)))/tau
    mixed=[perturb(a) for a in p]
    assert min(tau*g(a,a) for a in mixed)>.998
    for i in range(4):
        for k in range(i+1,4):
            obs=tau*g(mixed[i],mixed[k])
            assert .115<obs<.135 if (i,k) in edges else abs(obs)<.01
    assert abs(tau*g(j(*mixed[:2]),mixed[2]))<.02
print("Fraction bounds, pooled rival and 250 mixed scaled examples passed.")
