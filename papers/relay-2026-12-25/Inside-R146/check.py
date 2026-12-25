"""Synthetic checks of the finite-direction criterion. No experimental data."""
import numpy as np
from fractions import Fraction as F
from itertools import combinations,product
from scipy.linalg import block_diag
from scipy.optimize import brentq
from math import sqrt


def rays(n):
    e=np.eye(n)
    return list(e)+[a+b for a,b in combinations(e,2)]


def evaluations(p):
    return [x*x for x in p]+[2*a*b for a,b in combinations(p,2)]


def sym(v,n):
    mat=np.diag(v[:n])
    for val,(i,j) in zip(v[n:],combinations(range(n),2)):
        mat[i,j]=mat[j,i]=val
    return mat


def polynomial_checks():
    count=0
    for n in range(2,9):
        D=rays(n)
        A=np.array([evaluations(p) for p in D])
        assert round(abs(np.linalg.det(A)))==2**(n*(n-1)//2)
        for j,p in enumerate(D):
            v=np.linalg.solve(A,np.eye(len(A))[j])
            B=sym(v,n)
            G=np.eye(n)+.2*B/np.linalg.norm(B,ord=2)
            assert np.linalg.eigvalsh(G)[0]>=.799999999
            for i,q in enumerate(D):
                error=abs(q@G@q-q@q)
                assert error>1e-5 if i==j else error<1e-12
            count+=1
    print(count,'single omissions expose a second quadratic form in dimensions 2 through 8.')


pauli=np.array([[[0,1],[1,0]],[[0,-1j],[1j,0]],[[1,0],[0,-1]]])
I=np.eye(4)
def symbol(p,G,H,tilt):
    def block(Q):
        return np.einsum('i,ijk->jk',np.linalg.cholesky(Q).T@p,pauli)
    return block_diag(block(G),block(H))+(tilt@p)*I


def defect(M):
    A=M-np.trace(M)*I/4
    sq=A@A
    return np.linalg.norm(sq-np.trace(sq)*I/4,ord=2)


def spectral():
    rng=np.random.default_rng(144146)
    G=np.eye(3); H=G.copy(); H[0,1]=H[1,0]=.6
    drift=np.array([.1,.05,-.03])
    for v in rays(3):
        eig=np.linalg.eigvalsh(symbol(v,G,H,drift))
        a,b=eig[2:]-drift@v
        print(tuple(map(int,v)),'centred positive slopes %.8f %.8f'%(a,b))
    for _ in range(400):
        R=rng.normal(size=(3,3))
        Q=G+R.T@R
        S=rng.normal(size=(3,3))
        P=G+S.T@S
        t=rng.normal(size=3); t*=.4/np.linalg.norm(t)
        v=rng.normal(size=3)
        M=symbol(v,Q,Q,t)
        assert defect(M)<2e-10
        eig=np.linalg.eigvalsh(M)
        assert abs(eig[-1]-t@v-sqrt(v@Q@v))<1e-10
        # A simultaneous rotation of coordinates and polarizations is unnecessary.
        E=[defect(symbol(p,Q,P,t)) for p in rays(3)]
        bound=max(E)*(v@v+3*sum(abs(a*b) for a,b in combinations(v,2)))
        assert defect(symbol(v,Q,P,t))<=bound+2e-10
    print('400 tilted shared spectra and 400 split-spectrum defect estimates passed.')


def thresholds():
    count=0
    for x,y,z in product(range(1,10),repeat=3):
        if x<=y: continue
        t=F(x-y,2*(y+z))
        assert t>0 and F(x,2)+(F(1,2)+t)*y+t*z==x
        count+=1
    print(count,'exact recoil calculations passed.')
    # Use R145 speed values as hypothetical *energy* slopes, not a fit.
    x,y,z=4/3,2/3,2/3
    for r in (.1,.01,.001,.0001):
        def f(p):return x*p+.2*p**2
        def g(p):return y*p+.1*p**2
        def h(p):return z*p+.05*p**2
        def residual(t):return (f(r/2)+g(r*(.5+t))+h(r*t)-f(r))/r
        t=brentq(residual,0,1)
        assert abs(residual(t))<1e-10
        print('Scale %.4f: backward fraction %.7f'%(r,t))
    assert abs(t-.25)<.0001
    # Common L1 energy obeys every triangle despite failing the parallelogram test.
    pairs=list(product(range(-2,3),repeat=2))
    norm=lambda p:sum(map(abs,p))
    for a,b in product(pairs,repeat=2):
        assert norm(tuple(u+v for u,v in zip(a,b)))<=norm(a)+norm(b)
    print('625 L1 triangles passed. Parallelogram sides 8 and 4 differ.')


if __name__=='__main__':
    if not __debug__:raise RuntimeError('Enable assertions')
    polynomial_checks()
    spectral()
    thresholds()
