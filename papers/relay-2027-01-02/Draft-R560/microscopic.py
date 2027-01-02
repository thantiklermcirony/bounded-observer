"""Local identities for the microscopic energy. No sampling of equilibrium."""
import os,sys,itertools
from pathlib import Path
for k in ('OPENBLAS_NUM_THREADS','OMP_NUM_THREADS','MKL_NUM_THREADS'):
    os.environ[k]='1'
sys.path.insert(0,str(Path(__file__).resolve().parent/'reference'))
import numpy as np
import stack_holds_it as F
dag=F.H.dag
F.doors(5)
F.S.KIND.update(G=F.S.tables(5),pairs=True)
F.HOW.update(layers=3,sort='whole')
rng=np.random.default_rng(560)
if not __debug__:raise RuntimeError('Enable assertions')
def square(w):return np.vdot(w,w).real
def ring(U):
    return sum(.5*square(U[i]@dag(U[j])@U[k]-U[k]@dag(U[j])@U[i])
               for i,j,k in itertools.combinations(range(5),3))
def quartic(Y):
    q=0
    for i,j,k in itertools.combinations(range(5),3):
        a,b=Y[i]-Y[j],Y[k]-Y[j]
        q+=.5*square(a@b-b@a)
    return q
def rnd(n):
    return np.linalg.qr(rng.normal(size=(n,n))+1j*rng.normal(size=(n,n)))[0]
for q in (3,4,6,8):
    U=np.array([rnd(q) for _ in range(5)])
    V=U@dag(U[4])
    assert abs(ring(U)-(10*q-F.H.rings(U).sum()))<1e-10
    assert abs(ring(U)-ring(V))<1e-10
    if q<=4:
        m=F.count(U,3,'whole')
        assert abs(m-F.count(V,3,'whole'))<1e-8
        assert abs(m-np.linalg.slogdet(F.row(U,3))[1])<1e-8
        assert abs(F.price(U,7.,1,.05)-7*(ring(U)-10*q)+m)<1e-8
    Y=F.H.draw(rng,q)
    Y[4]=0
    Y-=np.trace(Y,axis1=1,axis2=2)[:,None,None]/q*np.eye(q)
    Y/=np.linalg.norm(Y)
    F4=quartic(Y)
    z=np.exp(1j*rng.uniform(-np.pi,np.pi,5))[:,None,None]
    errors=[]
    for e in (.1,.01,.001):
        W=F.H.turn(Y,z*np.eye(q),e)
        errors.append(abs(ring(W)/e**4/F4-1))
    assert errors[-1]<.002
    print('q',q,'shape',q*q-1,'relative quartic errors',*[f'{x:.3g}' for x in errors])

for test in range(40):
    z=np.exp(1j*rng.uniform(-np.pi,np.pi,5))
    U=np.array([np.diag([v,1]) for v in z])
    p=np.stack([np.ones(5),z],axis=1)
    k=25-abs(sum(z))**2
    assert abs(np.linalg.det(dag(p)@p)-k)<1e-10
    x=rng.normal(size=5)+1j*rng.normal(size=5)
    normal=x-p@np.linalg.solve(dag(p)@p,dag(p)@x)
    h=np.zeros_like(U)
    h[:,0,1]=x
    h[:,1,0]=x.conj()
    e=1e-5
    assert abs(ring(F.H.turn(h,U,e))/e**2-k*square(normal))<2e-5
print('40 separated pair Jacobians and transverse quadratic forms passed.')
print('The limiting Gamma law is a prediction for the equilibrium measure.')
