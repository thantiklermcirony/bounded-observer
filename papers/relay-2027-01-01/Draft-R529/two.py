"""Two-player variant of the R529 protocol. Synthetic tests only."""
from math import sqrt, pi
from itertools import product
import numpy as np
from scipy.stats import binom
from scipy.optimize import minimize_scalar

r=sqrt(3)
g=6+3*r-6*sqrt(2)
I=np.eye(2)
X=np.array([[0.,1.],[1.,0.]])
Z=np.diag([1.,-1.])
Y=np.array([[0.,-1j],[1j,0.]])
def eig_fnc(A,fn):
    w,U=np.linalg.eigh(A)
    return (U*fn(w))@U.conj().T
def rt(A):
    return eig_fnc(A,lambda x:np.sqrt(np.maximum(0.,x)))
def norm1(A):
    return np.linalg.svd(A,compute_uv=False).sum()
def positive(A):
    assert np.linalg.eigvalsh(A).min()>-1e-9

def coeffs(A,B):
    return [sum(np.kron(A[i],B[i]+s*B[(i+1)%3]) for i in range(3)) for s in [1,-1]]

def test_bound(A,B):
    na,nb=A[0].shape[0],B[0].shape[0]
    ra=sum(A)@sum(A)/9
    rb=sum(B)@sum(B)/9
    Ua=np.kron(ra,np.eye(nb))
    Ub=np.kron(np.eye(na),rb)
    one=np.eye(na*nb)
    C,D=coeffs(A,B)
    for R in (Ua,Ub):
        positive(3*rt(one+3*R)-C)
        positive(3*rt(3*(one-R))-D)
    positive(3*one+1.5*(Ua+Ub)-C)
    positive(3*r*one-1.5*r*(Ua+Ub)-D)
    return C,D

rng=np.random.default_rng(5292)
def noise(m,n):
    return rng.normal(size=(m,n))+1j*rng.normal(size=(m,n))
def reflection(n):
    q=noise(n,n)
    return eig_fnc(q+q.conj().T,lambda x:np.where(x>0,1.,-1.))
def state(n):
    q=noise(n,rng.integers(1,n+1))
    return (q@q.conj().T)/np.linalg.norm(q)**2
def partial(M,a,b,axis):
    return np.trace(M.reshape(a,b,a,b),axis1=axis,axis2=axis+2)
def random_checks():
    for i in range(400):
        na,nb=rng.integers(2,7,size=2)
        A,B=([reflection(n) for _ in range(3)] for n in (na,nb))
        C,D=test_bound(A,B)
        b=rng.random()
        P,Q=(1-b)*state(na*nb),b*state(na*nb)
        e1,e2=[(1-norm1(partial(P-Q,na,nb,j)))/2 for j in (1,0)]
        gap=6*(1-b)+3*r*b-np.trace(C@P+D@Q).real
        assert gap>=max(g*max(e1,e2),1.5*(e1+e2))-1e-9
    print('400 complex dimension pairs. One-sided and simultaneous operator bounds and both error laws passed.')

def exact():
    cyc=[(i,(i+1)%3) for i in range(3)]
    for s,t in [(1,6),(-1,4)]:
        assert max(sum(v[i]*(v[3+i]+s*v[3+j]) for i,j in cyc)
                   for v in product([1,-1],repeat=6))==t
    print('64 deterministic assignments on both branches. Classical maxima 6, 4.')
    ang=np.arange(3)*2*pi/3
    T=[np.cos(theta)*Z+np.sin(theta)*X for theta in ang]
    phi=np.array([1.,0.,0.,1.])/sqrt(2)
    C,D=test_bound(T,T)
    vals=[]
    for angle,K in [(pi/3,C),(-pi/6,D)]:
        c,s=np.cos(angle/2),np.sin(angle/2)
        U=np.array([[c,-s],[s,c]])
        v=np.kron(I,U)@phi
        vals.append(v@K@v)
        for j in range(2):
            assert np.allclose(partial(np.outer(v,v),2,2,j),I/2)
    assert np.allclose(vals,[3.,3*r])
    print('Both blind. Scores',*(f'{q:.10f}' for q in vals))
    for b in np.linspace(0.,1.,501):
        a=1-b
        d=min(r,2*b/np.hypot(a,b))
        M=[d/r*t+sqrt(max(0.,1-d*d/3))*Y for t in T]
        assert all(np.allclose(m@m,I) for m in M)
        value=0.
        for k,s in enumerate((1,-1)):
            A=[eig_fnc((M[i]+s*M[j]).T,lambda q:np.where(q<0,-1.,1.)) for i,j in cyc]
            value+=[a,b][k]*np.vdot(phi,coeffs(A,M)[k]@phi).real
        ceiling=6*np.hypot(a,b) if b<=r*a else 3*(a+r*b)
        assert abs(value-ceiling)<1.e-9
        target=lambda x:3*(a*sqrt(4-x*x)+b*x)
        opt=minimize_scalar(lambda x:-target(x),bounds=(0.,r),method='bounded')
        assert abs(max(-opt.fun,target(r),target(0))-value)<1.e-8
    print('501 priors. Blind-envelope matrices and independent scalar optima passed.')

def trials():
    alt=.5+(6+3*r)/24
    for label,y in [('both blind',(3+3*r)/2),('one blind',3*sqrt(2)),('classical',5.)]:
        null=.5+y/12
        print(f'{label} null {null:.10f}, ideal {alt:.10f}')
        N=np.arange(1,4000)
        k=binom.ppf(.99,N,null).astype(int)+1
        power=binom.sf(k-1,N,alt)
        i=np.flatnonzero(power>=.95)[0]
        n=int(N[i])
        crit=int(k[i])
        size=binom.sf(crit-1,n,null)
        assert size<=.01 and binom.sf(crit-2,n,null)>.01
        print(f'{crit} of {n}  size {size:.9f}  power {power[i]:.9f}')
    print('Fair source. Three alternative fixed designs, no data.')
if __name__=='__main__':
    print(f'Individual gamma {g:.10f}; sum coefficient {1.5:.1f}')
    exact()
    random_checks()
    trials()
