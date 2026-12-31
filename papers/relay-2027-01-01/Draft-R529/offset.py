"""Offset response, compressed measurements, round trips and equality cases."""
import numpy as np
from itertools import product
rng=np.random.default_rng(52970)
def chi(n):
    return np.array([[(-1)**((a&b).bit_count()) for b in range(n)] for a in range(n)],float)
def rand(*dims):
    return rng.normal(size=dims)+1j*rng.normal(size=dims)
def reflect(d):
    H=rand(d,d)
    _,U=np.linalg.eigh(H+H.conj().T)
    return (U*rng.uniform(-1,1,d))@U.conj().T
def trial(dims,N):
    # Directly construct mixed states, with the last axis a pure-state ensemble.
    P=rand(*dims,3)
    P=P/np.linalg.norm(P)
    w=chi(N)
    instruments=[]
    measures=[]
    transformed=[]
    for d in dims:
        A=np.stack([reflect(d) for _ in range(N)])
        instruments.append(A)
        U=[]
        for H in A:
            l,V=np.linalg.eigh(H)
            k=(V*np.sqrt(1-l*l))@V.conj().T
            U.append(np.block([[H,k],[k,-H]]))
        C=np.einsum('st,tij->sij',w,np.stack(U))/N
        M=(C@C)[:,:d,:d]
        assert np.max(abs(M.sum(axis=0)-np.eye(d)))<1e-11
        measures.append(M)
        transformed.append(C[:,:d,:d])
    def corr(ms):
        R=np.einsum('ijkz,uia,vjb,wkc,abcz->uvw',P.conj(),*ms,P,optimize=True)
        assert np.max(abs(R.imag))<1e-11
        return R.real
    raw=corr(instruments)
    F=np.zeros(N)
    for i,j,k in product(range(N),repeat=3):
        F[i^j^k]+=raw[i,j,k]/N**2
    h=w@F/N
    joint=corr(measures)
    ix=np.arange(N)
    agreement=joint[ix,ix,ix]
    assert abs(np.sum(joint)-1)<1e-11 and joint.min()>-1e-11
    assert np.max(abs(corr(transformed)[ix,ix,ix]-h))<1e-11
    s=abs(h).sum()
    Q=np.mean(F**2)
    assert abs(Q-h@h)<1e-11 and abs(h.sum()-F[0])<1e-11
    assert agreement.sum()>=s**4-1e-11
    assert s<=1+1e-11
    bound=(abs(h)**(2/3)).sum()**3
    assert bound<=min(dims)+1e-10 and bound*Q>=s**4-1e-11
    z=np.minimum(abs(h),agreement)
    assert z.sum()>=s+agreement.sum()-1-1e-11
    assert z.sum()**3<=Q*min(dims)+1e-11
    for i in range(3):
        l=np.trace(measures[i],axis1=1,axis2=2).real
        k=np.prod([joint.sum(axis=tuple(j for j in range(3) if j!=m))
                   for m in range(3) if m!=i],axis=0)
        assert np.all(h*h<=np.minimum(l,1)*k+1e-11)

def bent():
    # Four-bit example from Prior.md.
    n=16
    W=chi(n)
    a=[]
    for m in (0,1,2):
        vals=[]
        for x,y in product(range(4),repeat=2):
            hi,lo=divmod(y,2)
            Ly=2*lo+(hi^lo)
            z=[y,Ly,y^Ly][m]
            vals.append((-1)**((x&z).bit_count())/4)
        a.append(W@np.array(vals))
    assert np.all(np.abs(a)==1)
    F=sum(a[0][s^t]*a[1][s]*a[2][t] for s,t in product(range(n),repeat=2))/n**2
    coeffs=np.stack(a)@W/n
    success=np.prod(coeffs**2,axis=0).sum()
    assert success==F**4 and F==.25
    print(f'Four-bit equality case: product {F:.5f}, decoder agreement {success:.8f}')

if __name__=='__main__':
    for dims in [(2,2,2),(1,2,3),(2,3,4),(4,2,3)]:
        for N in [2,4,8]:
            for _ in range(25):
                trial(dims,N)
    print('300 asymmetric mixed-state and unsharp measurement checks passed.')
    bent()
    # Exhaust all classical deterministic sign lists on three sites with four masks.
    V=np.array(list(product([-1,1],repeat=4)))@chi(4)/4
    H=(V[:,None,None,:]*V[None,:,None,:]*V[None,None,:,:]).reshape(-1,4)
    assert np.max((abs(H)**(2/3)).sum(axis=1)**3)<1+1e-12
    assert np.all(np.sum(H**2,axis=1)+1e-12>=np.sum(abs(H),axis=1)**4)
    print('4096 deterministic triples satisfy the dimension and agreement inequalities.')
    p=np.array([.99,.005,.005,0])
    for signs in product([-1,1],repeat=4):
        F=chi(4)@(p*np.array(signs))
        h=chi(4)@F/4
        assert np.allclose(abs(h),p) and np.count_nonzero(abs(h)>1e-12)==3
    print('Uneven three-label response in all 16 sign conventions. Minimum rank 3 at saturation.')
