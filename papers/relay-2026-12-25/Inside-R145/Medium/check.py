"""Four Majoranas per layer sharing one connected quadratic medium. J=hbar=1."""
from math import ceil, pi, sqrt
import numpy as np
from scipy.fft import dst
from scipy.linalg import expm

C=np.array([[4,0,1,0],[0,2,0,1],[1,0,3,0],[0,1,0,3]],dtype=float)/12
A=np.zeros((4,4)); A[3,2]=1; A[2,3]=-1
I=np.eye(4)
V=(4/3,2/3)
G=(-I[3]/3-I[1]/6,I[2]/3-I[0]/6)
K=(I[2]/18,-I[3]/18)

def algebra():
    assert np.linalg.eigvalsh(C).min()>0 and np.trace(C)==1.
    comm=np.vstack([np.kron(I,D)-np.kron(D.T,I) for D in (A,C)])
    assert np.linalg.matrix_rank(comm)==15
    for i,(v,g,k) in enumerate(zip(V,G,K)):
        np.testing.assert_allclose(A@g,(4*C-v*I)@I[i],atol=1e-15)
        np.testing.assert_allclose(A@k,(4*C-v*I)@g,atol=1e-15)
        bound=(2*np.linalg.norm(C@I[i])/3+2*np.linalg.norm(C@g)
               +4*np.linalg.norm(C@k)+v*np.linalg.norm(k))
        assert bound<4/5
    print('Check of cut norm, commutant dimension one and first two packet corrections passed.')

def resolved(x,n):
    # x[j,:]=i^j y[j,:] makes the spatial part symmetric after multiplying L by i.
    z=1j**(np.arange(n)%4)
    modes=dst(z[:,None].conj()*x[:n],type=1,norm='ortho',axis=0)
    blocks=4*np.cos(pi*np.arange(1,n+1)/(n+1))[:,None,None]*C+1j*A
    eig,U=np.linalg.eigh(blocks)
    coeff=np.einsum('nji,nj->ni',U.conj(),modes)
    def evolve(t):
        waves=np.einsum('nij,nj->ni',U,np.exp(-1j*t*eig)*coeff)
        y=z[:,None]*dst(waves,type=1,norm='ortho',axis=0)
        assert abs(y.imag).max()<2e-9
        result=np.zeros_like(x); result[:n]=y.real
        return result
    return evolve

def dense(n):
    # Full spin Hilbert space, onsite terms on all layers, including any isolated end.
    ident=np.eye(2); X=ident[::-1]; Z=np.diag([1.,-1.]); Y=1j*X@Z
    def tensor(parts):
        r=np.ones((1,1))
        for M in parts:r=np.kron(r,M)
        return r
    ops=[tensor([Z]*j+[P]+[ident]*(2*n-1-j)) for j in range(2*n) for P in (X,Y)]
    def mc(x):return sum(a*o for a,o in zip(x.ravel(),ops))
    one=np.eye(4**n)
    on=-.5j*sum(ops[4*j+2]@ops[4*j+3] for j in range(n))
    bonds=[-1j*sum(C[p,q]*(ops[4*j+p]@ops[4*j+4+q]) for p,q in zip(*np.nonzero(C))) for j in range(n-1)]
    assert abs(np.linalg.eigvalsh(bonds[0]).max()-1)<1e-12
    rng=np.random.default_rng(6000+n)
    x,z=rng.standard_normal((2,n,4))
    x[1:]=0; z[1:]=0
    x/=np.linalg.norm(x); z/=np.linalg.norm(z)
    rho=(one+mc(x))/len(one)
    effect=(one+mc(z))/2
    assert np.linalg.eigvalsh(rho).min()>-1e-12
    assert np.linalg.norm(effect@effect-effect)<1e-11
    for m in (n-1,n):
        H=on+sum(bonds[:m-1]); evolve=resolved(x,m)
        for t in (.31,1.33,4.11,9.22,17.13):
            U=expm(-1j*t*H)
            r=U@rho@U.conj().T
            y=evolve(t)
            assert np.linalg.norm(r-(one+mc(y))/len(one))<1e-11
            assert abs(np.trace(effect@r)-(1+np.sum(z*y))/2)<1e-11

def envelope(y,w):
    return np.where(abs(y)<w,np.cos(pi*y/(2*w))**4,0.)/sqrt(35*w/64)

def packet(d,w,i):
    j=np.arange(-4*w,d+2)
    x=envelope(j+2*w,w)[:,None]*I[i]
    b=(-(-1.)**(j-d-1)*envelope(-j-2*w,w))[:,None]*I[i]
    assert abs(np.sum(x*x)-1)<1e-12 and abs(np.sum(b*b)-1)<1e-12
    assert not np.any(x[j>0]) and not np.any(b[j>0])
    return x,b,(2*d+3+4*w)/V[i]

def residual(v,t,w,delta):
    shift=1+v*abs(delta)
    assert shift<=w-2
    factor=sqrt((2*w+3)*64/(35*w))
    return factor*((shift+sqrt(5)/3)*3*pi/(4*w)+pi**2/(9*w*w)
                   +sqrt(2)*t*(4/5)*3*pi**3/(2*w**3))

def examine(d,i,w):
    x,b,T=packet(d,w,i)
    middle=[]; samples=[]; early=[]
    for sign,n in ((1,len(x)-1),(-1,len(x))):
        move=resolved(x,n)
        for off in (-sqrt(w),0,sqrt(w)):
            t=T+off/V[i]
            y=move(t)
            R=residual(V[i],t,w,t-T)
            assert np.linalg.norm(y-sign*b)<=R+1e-10
            p=(1+sign*np.sum(b*y))/2
            assert p>=1-R*R/4-1.e-10
            samples.append(p)
            if off==0:middle.append(p)
        if i==1:early.append((1+np.sum(b*move(T/2)))/2)
    return T/d,middle[0],middle[1],max(0,1-residual(V[i],T,w,0)**2/4),min(samples),abs(early[0]-early[1]) if i==1 else None

if __name__=='__main__':
    if not __debug__:raise RuntimeError('Enable assertions')
    algebra()
    for n in (2,3,4):dense(n)
    print('30 full spin evolutions through eight qubits agreed within 1e-11.')
    print('d      w   mode   time/d     short     long    midpoint bound   min of three times   slow contrast at fast time')
    for d in (16,64,256,1024,4096,16384,65536):
        w=ceil(4*sqrt(d))
        for i in range(2):
            ratio,s,l,b,f,e=examine(d,i,w)
            print(f'{d:5d} {w:4d}  {i+1:2d}   {ratio:8.5f}  {s:.7f}  {l:.7f}  {b:.7f}           {f:.7f}              '+('  -' if e is None else f'{e:.7f}'))
