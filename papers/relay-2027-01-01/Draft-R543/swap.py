"""Product tests at equal and unequal waits, compared to support-resolved generators."""
import numpy as np
from itertools import product
from math import prod
rng=np.random.default_rng(307)
def close(a,b=0,t=2.e-9):assert np.max(abs(np.asarray(a)-np.asarray(b)))<t
def tensor(items):
    a=np.array([[1.]])
    for b in items:a=np.kron(a,b)
    return a
def sym(dims):
    d=prod(dims)
    a=np.eye(d*d).reshape((*dims,*dims,d*d))
    for j in range(len(dims)):
        a=(a+np.swapaxes(a,j,j+len(dims)))/2
    return a.reshape(d*d,d*d)
def support(H,dims):
    # Orthogonal expansion by conditional traces, independent of the two-copy test.
    n=len(dims)
    def average(X,j):
        z=np.moveaxis(X.reshape((*dims,*dims)),(j,j+n),(0,1))
        D=dims[j]
        z=np.tensordot(np.eye(D)/D,np.trace(z,axis1=0,axis2=1),axes=0)
        return np.moveaxis(z,(0,1),(j,j+n)).reshape(H.shape)
    wt=0
    energy=0
    for mask in product(range(2),repeat=n):
        Q=H.copy()
        for j,y in enumerate(mask):
            t=average(Q,j)
            Q=Q-t if y else t
        w=np.linalg.norm(Q)**2/len(H)
        q=[1/(d+1) for d,y in zip(dims,mask) if y]
        c=2*(1+prod(q)-2*prod((1+t)/2 for t in q))
        if sum(mask)>1:
            assert c>=4/9-1.e-12
            energy+=w
        else:close(c)
        wt+=w*c
    return wt,energy
def probes(dims,H):
    d=len(H)
    P=sym(dims)
    D=prod(x*(x+1)//2 for x in dims)
    I=np.eye(d*d)
    G=np.kron(np.eye(d),H)+np.kron(H,np.eye(d))
    direct=np.linalg.norm((I-P)@G@P)**2/D
    predicted,cost=support(H,dims)
    close(direct,predicted)
    E,U=np.linalg.eigh(H)
    W=E[-1]-E[0]
    Z=np.kron(U,U)
    coeff=abs(Z.conj().T@P@Z)**2/D
    R=(E[:,None]+E[None,:]).ravel()
    gap=R[:,None]-R[None,:]
    long=np.sum(coeff[abs(gap)>1.e-8])
    assert long*2*W*W+1.e-9>=direct
    def evolve(t):return (U*np.exp(-1j*E*t))@U.conj().T
    def err(a,b):return np.linalg.norm((I-P)@np.kron(a,b)@P)**2/D
    for t in [0.011,.17,.56,2.1]:
        a,b=evolve(t),evolve(t*1.22+.13)
        same=err(a,a)
        close(same,np.sum(coeff*(1-np.cos(gap*t))))
        assert err(a,b)+1.e-10>=(same+err(b,b))/2
        assert same<=direct*t*t+1.e-10
    return direct,cost,long

def local_design():
    w=np.exp(2j*np.pi/3)
    j=np.arange(3)
    states=list(np.eye(3))+[w**(a*j*j+b*j)/np.sqrt(3) for a,b in product(range(3),repeat=2)]
    close(sum(np.outer(np.kron(v,v),np.kron(v,v).conj()) for v in states)/12,sym([3])/6)
    return states
if __name__=='__main__':
    if not __debug__:raise RuntimeError('Enable assertions.')
    local_design()
    for dims in [(2,2),(3,3),(2,3,2),(2,2,2,2),(3,3,3)]:
        d=prod(dims)
        for run in range(2):
            h=rng.normal(size=(d,d))+1j*rng.normal(size=(d,d))
            probes(dims,(h+h.conj().T)/np.sqrt(2*d))
    print('12 qutrit preparation states reproduce the local symmetric average.')
    print('10 general Hamiltonians. Projection, contraction, spectral, mismatch and width bounds passed.')
    # Hidden collective square is invisible on every permutation, visible on general products.
    e=[-3,1,2]
    H=np.diag([sum(w)**2 for w in product(e,repeat=3)])
    w,c,l=probes((3,3,3),H)
    print('Squared total charge, leakage coefficient %.9f, infinite-time failure %.9f'%(w,l))
    assert w>0 and l>0
    # Perfect recurrences can conceal interactions in a tick-only experiment.
    p=sym((2,2))
    I=np.eye(4)
    U=lambda t:np.diag(np.exp(-1j*t*np.array([0,0,0,1])))
    err=lambda a,b:np.linalg.norm((np.eye(16)-p)@np.kron(a,b)@p)**2/9
    close(err(U(2*np.pi),U(2*np.pi)))
    assert err(U(np.pi),U(np.pi))>.01
    V=np.diag([1,-1,1,-1])
    close(err(V,V))
    assert err(I,V)>.1
    print('A revival hides coupling. Unequal waits can reject a purely local rotation.')

    # Exact rational failure for the collective square on a 163-point time grid.
    from math import comb
    from fractions import Fraction as Q
    def energy(x):return sum(e[i] for i in x)**2
    change=0
    rows=list(product(range(3),repeat=3))
    for a,b in product(rows,repeat=2):
        mult={}
        for mask in product(range(2),repeat=3):
            x=tuple((a,b)[l][j] for j,l in enumerate(mask))
            y=tuple((b,a)[l][j] for j,l in enumerate(mask))
            mult[x,y]=mult.get((x,y),0)+1
        for (x,y),c in mult.items():
            gap=energy(x)+energy(y)-energy(a)-energy(b)
            assert abs(gap)<163
            if gap:change+=c*c
    alt=Q(change,64*6**3)
    assert alt==Q(17,64)
    def below(p):return sum(comb(60,i)*p**i*(1-p)**(60-i) for i in range(6))
    print('163 delays, exact alternative',alt,'false alarm %.9f, miss %.9f'%
          (float(1-below(Q(1,50))),float(below(alt-Q(1,50)))))
