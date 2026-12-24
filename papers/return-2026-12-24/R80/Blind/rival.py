"""Construct a no-trace rival, with an interval certificate of its worst contrast."""
import numpy as np
from itertools import product
from flint import arb as R, ctx
ctx.prec=240
if not __debug__:
    raise RuntimeError('Enable assertions')

def rates():
    q=R('0.298583372726')
    y0=list(map(R,['0.6843495078857923','0.2711438860561198','0.4009656043320594','0.5453194735689222']))
    n=sum(a*a for a in y0).sqrt()
    x,y,z,w=[a/n for a in y0]
    a=(z*z+w*w).sqrt()
    b=(x*x+y*y).sqrt()
    X=x*x+w*w
    P=(x*x-w*w)/2
    U=x*z+y*w
    C=(a*x+b*w)/2
    eta=q*R(2).sqrt()/C
    den=((1-P)**2-(1-2*P)*eta**2).sqrt()
    t=(1-P)*(1-eta**2)/den
    j=P*eta**2/den
    J,K=j+t,j-t
    L,V=2*t-1,R(-1)
    assert 0<q<X and U>R(2).sqrt()*q and 0<eta<1
    assert P+den>q and 0<t<1 and -1<J<1 and -1<K<1 and 1-j*j/(eta*eta)>0
    assert eta**2>j>0
    lift=(P+den-q)/P
    assert 0<lift<1 and L+lift<1 and V+lift<1
    assert (((1+j)**2-t*t).sqrt()/2+((1-j)**2-t*t).sqrt()/2-eta).contains(0)
    assert ((L-V+K-J)/4).contains(0)
    print('No-trace example. q = 0.298583372726.')
    print('First transverse common reading',U/R(2).sqrt())
    print('Second energy reading',P+den)
    print('Returned coherence',C,'absolute population offset',P)
    return map(float,(q,x,y,z,w,a,b,J,K,L,V))

keys=list(product([1,-1],repeat=2))
I=np.eye(2)
X=np.array([[0.,1],[1,0]])
Y=np.array([[0.,-1j],[1j,0]])
Z=np.diag([1.,-1])
def adj(L):
    return L.conj().T
def check(a,b):
    np.testing.assert_allclose(a,b,atol=5.e-13,rtol=5.e-13)
def reduced(E,rho):
    return np.einsum('iajb,ba->ij',E.reshape(2,2,2,2),rho)
def score(E):
    return np.array([sum(fun(*k)*np.trace(A@M).real/2 for k,M in E.items())
            for fun,A in [(lambda s,r:s,Z),(lambda s,r:s*r,Y),(lambda s,r:r,X)]])

def rival():
    q,x,y,z,w,a,b,J,K,L,V=rates()
    m=q/(x*x+w*w)
    phi=np.array([a,b])
    amp=np.array([[[1,0],[x/b,y/b]],[[z/a,w/a],[0,1]]])
    first,second={},{}
    number=np.diag([0,1,1,2])
    for s,r in keys:
        A=np.zeros((4,4),complex)
        for i,n,k in product(range(2),repeat=3):
            l=i+n-k
            if l in range(2):
                A[k*2+l,i*2+n]=amp[i,n,k]*np.sqrt((1+(-1)**k*s*m)/4)*(r*np.exp(-1j*s*np.pi/4))**i
        first[s,r]=A
        M=np.diag((1+s*np.array([L,J,K,V]))/4).astype(complex)
        M[1,2]=r*np.exp(-1j*s*np.pi/4)*np.sqrt(M[1,1]*M[2,2])
        M[2,1]=M[1,2].conjugate()
        second[s,r]=M
        check(number@A,A@number)
        check(number@M,M@number)
        assert np.linalg.eigvalsh(M)[0]>-1.e-13
    check(sum(second.values()),np.eye(4))
    check(sum(adj(A)@A for A in first.values()),np.eye(4))
    rho=np.outer(phi,phi)
    one={k:reduced(adj(A)@A,rho) for k,A in first.items()}
    def post(i):
        R=np.kron((I+i*Z)/2,rho)
        B=sum(M@R@adj(M) for M in first.values())
        return np.trace(B.reshape(2,2,2,2),axis1=0,axis2=2)
    two={k:reduced(E,post(0)) for k,E in second.items()}
    bias=lambda i:sum(np.trace(reduced(M,post(i))).real/2 for (s,r),M in second.items() if s==1)
    check(bias(1),bias(-1))
    check(score(one),[q,(x*z+y*w)/np.sqrt(2),(x*z+y*w)/np.sqrt(2)])
    check(score(two)[1:],[q,q])
    assert min(score(two))>q-5.e-14
    print('Six contrasts',*(f'{r:.13f}' for r in [*score(one),*score(two)]))
    print('Second positive sign %.10f and %.10f. Both use the same physical reader.'%(bias(1),bias(-1)))
    print('The exact zero follows from L - V = J - K. All channels normalized and invariant.')

if __name__=='__main__':
    rival()
