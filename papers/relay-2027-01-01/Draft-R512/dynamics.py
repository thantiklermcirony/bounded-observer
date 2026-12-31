"""R512. Numerical checks of real interactions and the complex coupling sign."""
import numpy as np
from itertools import combinations
if not __debug__:
    raise RuntimeError("Enable assertions.")


def bases(d):
    a = np.eye(d)
    skew, sym = [], [np.outer(x,x) for x in a]
    for i,j in combinations(range(d),2):
        e = np.outer(a[i],a[j])/np.sqrt(2.)
        sym.append(e+e.T)
        skew.append(e-e.T)
    return np.array(sym),np.array(skew)


def pair(L,R):
    return np.array([np.kron(a,b) for a in L for b in R])


def star4():
    a=np.zeros((6,6))
    for i,s in enumerate([1,-1,1,1,-1,1]):a[i,5-i]=s
    return a


def sectors(d):
    if d!=4:return [np.eye(d*(d-1)//2)]
    return [(np.eye(6)+s*star4())/2 for s in (1,-1)]


def measure(K,m,n):
    a,b=bases(m)
    c,d=bases(n)
    S,T=pair(a,c),pair(b,d)
    U=K@S-S@K
    arr=T.reshape(len(T),-1)@U.reshape(len(U),-1).T
    X=K.reshape(m,n,m,n)
    local=np.kron(np.trace(X,axis1=1,axis2=3)/n,np.eye(n))
    local+=np.kron(np.eye(m),np.trace(X,axis1=0,axis2=2)/m)
    kstar=np.sum((K-local)**2)
    lhs=np.sum(arr**2)
    assert abs(m*n*kstar/4-lhs)<1e-7
    sec=[np.sum((np.kron(p,q)@arr)**2) for p in sectors(m) for q in sectors(n)]
    assert abs(sum(sec)-lhs)<1e-7
    if kstar>1e-8:assert min(sec)>1e-9
    return kstar,lhs,sec


rng=np.random.default_rng(512)
print('Real dimensions, squared interaction norm, leakage coefficient, projected pieces')
for m,n in [(2,2),(2,4),(3,4),(4,2),(4,4),(4,5),(3,5),(5,3)]:
    A=rng.integers(-7,8,size=(m*n,m*n)).astype(float)
    a,b,s=measure(A-A.T,m,n)
    print(m,n,f'{a:.5f}',f'{b:.5f}',*(f'{v:.5f}' for v in s))
    _,sk=bases(m)
    assert measure(np.kron(sk[0],np.eye(n)),m,n)[1]<1e-16

# Dedicated 4 x 4 tests including pure chiral terms, no local control assumption in the check.
sym,sk=bases(4)
for h in [1,-1]:
    a=sk[0]+h*sk[-1]
    _,_,weights=measure(np.kron(a,sym[-1]),4,4)
    assert np.allclose(weights,[1,1,3,3] if h==1 else [3,3,1,1])
print('Pure chirality controls: both 4 x 4 signs passed.')

X=np.array([[0,1],[1,0]],complex)
p=np.diag([1.,0.])
q=np.diag([0.,1.])
def D(y):return 1j*(X@y-y@X)
def L(y):return (X@y+y@X)/2
U=np.kron
for a in [-2.,-1.,-.75,0.,1.,1.8]:
    def g(r,s):return U(D(r),L(s))+a*U(L(r),D(s))
    left=-np.vdot(g(q,p),g(p,p)).real
    right=-np.vdot(g(p,q),g(p,p)).real
    assert np.allclose([left,right],[1-a*a,a*a-1])
    assert (min(left,right)>=0)==(abs(a)==1)
    print(f'coupling {a: .2f} curvatures {left: .5f} {right: .5f}')
