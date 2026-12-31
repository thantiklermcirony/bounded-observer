"""Direct diagonal block discrimination, finite battery and lattice powers."""
import numpy as np
from math import pi,cos,sin,sqrt,comb,fsum

rng=np.random.default_rng(500490)

def score(E,u,v,G,b):
    a=(abs(u)**2+abs(v)**2)/2
    z=u.conj()*v
    m=np.zeros(max(E)+max(G)+1)
    c=np.zeros_like(m,dtype=complex)
    for i,e in enumerate(E):
        np.add.at(m,G+e,b*a[i])
        np.add.at(c,G+e,b*z[i])
    assert abs(sum(m)-1)<1e-12
    return np.sqrt(np.maximum(m*m-abs(c)**2,0)).sum()

def direct(E,u,v,G,b):
    x,y=np.kron(u,np.sqrt(b)),np.kron(v,np.sqrt(b))
    D=np.outer(x,x.conj())-np.outer(y,y.conj())
    t=np.add.outer(E,G).flatten()
    C=np.where(t[:,None]==t,D,0)
    r,U=np.linalg.eigh(C)
    F=U[:,r>1e-11]@U[:,r>1e-11].conj().T
    assert np.linalg.norm(F*(t[:,None]-t))<1e-9
    return np.trace(D@F).real

for n in range(2,10):
    for m in range(1,7):
        q=np.linalg.qr(rng.normal(size=(n,2))+1j*rng.normal(size=(n,2)))[0]
        u,v=q.T
        E=rng.integers(0,6,n)
        G=rng.integers(0,7,m)
        b=rng.dirichlet(np.ones(m))
        assert abs(direct(E,u,v,G,b)-score(E,u,v,G,b))<1e-10
print("Invariant discrimination matched 48 direct matrix optimizations including degeneracies.")

for m in range(1,81):
    E=np.array([0,1]);G=np.arange(m)
    u=np.ones(2)/sqrt(2);v=np.array([1,-1])/sqrt(2)
    b=2/(m+1)*np.sin(np.arange(1,m+1)*pi/(m+1))**2
    assert abs(score(E,u,v,G,b)-cos(pi/(m+1)))<1e-12
print("Two tags differing by a sign. All 80 optimal sine ladders matched the cosine law.")

# Integer energy spacings and binomial tags of order s.
# Integer arithmetic computes all cancellations before floating division.
def binomial(s,W):
    p=[comb(s,i) for i in range(s+1)]
    z=[(-1)**i*x for i,x in enumerate(p)]
    assert all(sum(i**k*a for i,a in enumerate(z))==0 for k in range(s))
    M=abs(sum(i**s*a for i,a in enumerate(z)))/2**s
    b=[(j*(W-j))**(2*s) for j in range(W+1)]
    den=2**s*sum(b)
    gap=[]
    for t in range(s+W+1):
        v=[p[i]*b[t-i] if 0<=t-i<=W else 0 for i in range(s+1)]
        m=sum(v)
        if not m:continue
        c=sum((-1)**i*r for i,r in enumerate(v))
        gap.append((c/m)**2*(m/den)/(1+sqrt(max(0,1-(c/m)**2))))
    loss=fsum(gap)
    lower=2**(2*s-1)*M/(W+s)**s
    assert loss>=lower**2/2
    return loss

print("Order   ratio 256 to 512    ratio 4096 to 8192    power-law benchmark")
for s in range(1,6):
    x,y=binomial(s,256),binomial(s,512)
    a,b=binomial(s,4096),binomial(s,8192)
    print("%d       %10.3f         %10.3f              %d"%(s,x/y,a/b,4**s))
    assert abs(a/b/(4**s)-1)<abs(x/y/(4**s)-1)
    assert a/b>1
print("An early proposed 15 percent tolerance at width 256 fails at order four.")
