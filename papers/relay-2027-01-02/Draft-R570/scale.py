"""Exact collective counts for two-band product inputs and a Slater test."""
from itertools import product,combinations_with_replacement
from functools import lru_cache
from collections import Counter
from math import comb,prod
from fractions import Fraction as F
import numpy as np
if not __debug__: raise RuntimeError('Enable assertions')

def dim(l):
    return int(prod(F(l[i]-l[j]+j-i,j-i)
              for j in range(len(l)) for i in range(j)))
def multi(l,N):
    # Exterior duality. Transposed diagram with N parts.
    return dim([sum(u>=i for u in l) for i in range(1,N+1)])
@lru_cache(None)
def pol(l):
    if len(l)==2:return Counter({sum(l):dim(l)})
    ans=Counter()
    for mu in product(*(range(b,a+1) for a,b in zip(l,l[1:]))):
        ans.update(pol(mu))
    return ans
def test(N,t):
    D=tot=E=0
    dist=Counter()
    caps=[2**i for i in range(16)]
    success=[0]*len(caps)
    for rev in combinations_with_replacement(range(N+1),4):
        l=rev[::-1]
        u=dim(l);m=multi(l,N);D+=m*u
        a=pol(l)
        assert sum(a.values())==u
        z0=(l[0]-l[1]+1)*(l[2]-l[3]+1)
        assert a[l[0]+l[1]]==z0
        assert all(v<=z0*comb(l[0]+l[1]-j+3,3) for j,v in a.items())
        before=0
        for j in sorted(a,reverse=True):
            v=a[j]
            k=l[0]+l[1]-j
            # h=(t,t,1,1)*N/(1+t); weight in units of (1+t)^(-4N)
            w=m*t**(j+2*N-(sum(l)-j))
            tot+=v*w;dist[k]+=v*w
            p,q=F(t*N,t+1),F(N,t+1)
            a1=sum((x-y)**2 for x,y in zip(l,(p,p,q,q)))+2*(p-q)*k
            a1+=sum((3-2*i)*x for i,x in enumerate(l))
            E+=a1*w*v
            if t!=1:
                for i,c in enumerate(caps):
                    success[i]+=max(0,min(v,u//c-before))*w
            before+=v
    assert D==2**(4*N) and tot==(t+1)**(4*N)
    assert E==4*N*tot
    assert success[0]==tot
    safe=max(i for i,p in enumerate(success) if 10*p>=9*tot)
    print(f'N={N:2d} sector dim {D}  P(k=0) {dist[0]/tot:.6f}  largest bits at .90 success {safe}')
for n in (1,2,4,6,8,12):test(n,9)
# Local concentration bound in a nondiagonal state.
rng=np.random.default_rng(57031)
def unit(n):
    return np.linalg.qr(rng.normal(size=(n,n))+1j*rng.normal(size=(n,n)))[0]
for n in (2,3,5):
    d=4*n
    V=unit(d)
    C=(V*np.linspace(.2,.8,d))@V.conj().T
    for j in range(25):
        U=np.kron(unit(4),np.eye(n));Y=U-np.eye(d)
        loss=np.trace(C@Y.conj().T@(np.eye(d)-C)@Y).real
        amp=np.linalg.det(np.eye(d)+C@Y)
        assert abs(amp)**2<=np.exp(-loss)+1.e-12
        assert loss>=.04*np.linalg.norm(Y)**2-1.e-11
print('75 characteristic-function bounds. Synthetic input only.')
