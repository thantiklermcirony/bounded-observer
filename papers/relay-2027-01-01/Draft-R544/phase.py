"""Order comparisons with unknown inputs. Python 3.11 and NumPy."""
import math
import os
from itertools import combinations, product
for key in ("OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS", "OMP_NUM_THREADS"):
    os.environ[key] = "1"
import numpy as np

N=729
omega=np.exp(2j*np.pi/3)
rng=np.random.default_rng(544)
labels=np.array(list(product((0,1,-1),repeat=6)),dtype=int)
a,b=labels[:,::2],labels[:,1::2]
local=a[:,None,:]*b[None,:,:]-b[:,None,:]*a[None,:,:]
k=local.sum(axis=2)%3
chi=omega**k
assert tuple(np.bincount(k.ravel()))==(N*(N+2)//3,N*(N-1)//3,N*(N-1)//3)
assert np.max(np.abs(chi@chi.conj().T-N*np.eye(N)))<1e-9

def probes(d):
    z=np.diag(omega**np.arange(d))
    x=np.roll(np.eye(d,dtype=complex),1,axis=0)
    return [np.kron(np.kron(np.eye(d**j),op),np.eye(d**(2-j)))
            for j in range(3) for op in (z,x)]

def words(g):
    w=np.eye(len(g[0]),dtype=complex)[None,:,:]
    for op in g:
        w=np.stack([w,w@op,w@op.conj().T],axis=1).reshape(-1,*op.shape)
    return w

def pure_overlaps(w,psi):
    # All ordered pairs, with no symbolic phase simplifications.
    phi=w@psi
    s=phi.T@phi.conj()/N
    z=np.empty((N,N),complex)
    for i in range(0,N,27):
        u=slice(i,i+27)
        y=(w[u]@phi.T).transpose(0,2,1)
        x=(w@phi[u].T).transpose(2,0,1)
        z[u]=np.sum(x.conj()*y,axis=2)
    assert np.max(abs(z-z.conj().T))<1e-10
    return z,s

def analyzer_tests(t,x,y,n=20):
    f=(abs((1+2/N)*t-(1-1/N)*x)+math.sqrt(3)*(1-1/N)*abs(y))/3
    vals=np.array([[t,0],[x,y],[x,-y]])
    def sign_bound(m):
        da=m[0,0]-.5*sum(m[0,1:])
        db=.5*(m[1,1]-m[1,2])
        return (1+2/N)*(abs(da)+math.sqrt(3)*abs(db))/3-2/N
    val=sign_bound(vals.T)
    assert val<=f+1e-10
    for _ in range(n):
        h=rng.uniform(0,2*np.pi,2)
        bias=rng.uniform(-1,1,2)
        gain=rng.random(2)*(1-abs(bias))
        slopes=gain[:,None]*np.stack((np.cos(h),np.sin(h)),axis=1)
        assert sign_bound(bias[:,None]+slopes@vals.T)<=f+1e-10
    return val,f

def check(tag,g,ensemble):
    w=words(g)
    d=len(g[0])
    z=np.zeros((N,N),complex)
    sigma=np.zeros((d,d),complex)
    for weight,psi in ensemble:
        overlaps,s=pure_overlaps(w,psi)
        z+=weight*overlaps
        sigma+=weight*s
    lam=np.maximum(np.linalg.eigvalsh(sigma),0)
    assert abs(lam.sum()-1)<1e-10
    pos=(chi.conj()*z).mean().real
    neg=(chi*z).mean().real
    f=max(abs(pos),abs(neg))
    z0,z1,z2=[z[k==j].mean() for j in range(3)]
    assert abs(z0.imag)+abs(z1-z2.conjugate())<1e-10
    val,f0=analyzer_tests(z0.real,z1.real,z1.imag)
    assert abs(f-f0)<1e-10
    assert f<=math.sqrt(d/N)*np.sqrt(lam).sum()+1e-10
    assert f<=d/27+1e-10
    p=max(0.,(1-pos)/2)
    if d==27:
        assert np.sum(abs(lam-1/d))<=4*math.sqrt(p)+1e-9
        assert d*lam.min()>=max(0,1-2*math.sqrt(d*p))**2-1e-10
        q=rng.normal(size=(d,d))+1j*rng.normal(size=(d,d))
        t=q.conj().T@q
        assert np.trace(t@sigma).real+1e-10>=max(0,1-2*math.sqrt(d*p))**2*np.trace(t).real/d
    print(tag,'D',d,'p %.8f F %.8f two-axis bound %.8f'%(p,f,val))
    return z,sigma

def setup():
    g=probes(3)
    x=rng.normal(size=27)+1j*rng.normal(size=27)
    x/=np.linalg.norm(x)
    y=np.eye(27)[0]
    z,sig=check('ideal',g,[(1,x)])
    assert np.max(abs(z-chi))<1e-10
    assert np.max(abs(sig-np.eye(27)/27))<1e-10
    noisy=list(g)
    noisy[0]=np.diag(np.exp(.04j*np.arange(27)/27))@noisy[0]
    check('perturbed mixed',noisy,[(.3,x),(.7,y)])
    q=probes(2)
    psi=np.eye(8)[0]
    for i,j in combinations(range(6),2):
        v=q[i]@q[j]@psi
        u=q[j]@q[i]@psi
        assert np.linalg.norm(v-(omega if i//2==j//2 else 1)*u)<1e-10
    check('all 15 elementary pairs pass on same state',q,[(1,psi)])

def spoof():
    # Six signed qutrit sectors plus a scalar. Check fixed matrices
    # sector by sector over every pair rather than changing probes.
    matched=(k==0)
    for edge in range(3):
        for sign in (-1,1):
            ops=[np.eye(3,dtype=complex) for _ in range(6)]
            ops[2*edge]=np.diag(omega**(sign*np.arange(3)))
            ops[2*edge+1]=np.roll(np.eye(3),1,axis=0)
            z,_=pure_overlaps(words(ops),np.eye(3)[0])
            assert np.max(abs(z-omega**((sign*local[:,:,edge])%3)))<1e-10
            matched |= (abs(z-chi)<1e-10)
    assert matched.all()
    print('Label-dependent preparation D 19 passes',int(matched.sum()),'of',N**2)

def stats():
    p0=1/54
    n=math.ceil(math.log(.05)/math.log1p(-p0))
    assert n==161 and (1-p0)**n<.05<=(1-p0)**(n-1)
    print('Calibrated zero failures',n,'null probability %.8f'%((1-p0)**n))
    def at_most_eight(p):
        return sum(math.comb(1000,j)*p**j*(1-p)**(1000-j) for j in range(9))
    print('At most 8 of 1000 false positive %.8f miss %.8f'%
          (at_most_eight(p0),1-at_most_eight(.003)))
    ideal=3/(2+math.sqrt(3))
    null=ideal*(26/27+2/N)/(1+2/N)
    midpoint=(null+ideal)/2
    bound=math.exp(-32000*(ideal-null)**2/8)
    assert bound<.05
    print('Two analyzer mean null %.9f ideal %.9f midpoint %.9f'%(null,ideal,midpoint))
    print('Two analyzer 32000 trials one-sided error bound %.8f'%bound)
    for _ in range(1000):
        r=rng.random()
        angle=rng.uniform(0,2*np.pi)
        analyzer_tests(rng.uniform(-1,1),r*np.cos(angle),r*np.sin(angle),n=4)

if __name__=='__main__':
    if not __debug__: raise RuntimeError('Assertions required')
    setup()
    spoof()
    stats()
