"""Cross-check the determinant reduction against actual stack functions and free asymptotics."""
from pathlib import Path
import sys,os,itertools,ast
for key in ('OPENBLAS_NUM_THREADS','OMP_NUM_THREADS','MKL_NUM_THREADS'):
    os.environ[key]='1'
import numpy as np
from scipy.special import kv
from scipy.optimize import brentq
from axis import at,poly
if not __debug__:raise RuntimeError("Enable assertions")
ref=Path(__file__).resolve().parent/'reference'
sys.path.insert(0,str(ref))
from spin_holds_it import tables

# Read only the original function definitions. Exclude the time-based runs.
source=(ref/'check_stack.py').read_text(encoding='utf-8')
fs=[f for f in ast.parse(source).body if isinstance(f,ast.FunctionDef) and
    f.name in ('dag','layer','count','light')]
assert len(fs)==4
exec(compile(ast.Module(body=fs,type_ignores=[]),'check_stack.py','exec'))

def direct(th,L):
    b,c=layer(th,5,5,.5)
    h=np.kron(np.eye(L),b)-np.kron(np.eye(L,k=-1),np.eye(4))
    w=np.kron(np.eye(L),c)
    return np.block([[h,w],[-dag(w),dag(h)]])

def Q(t):
    return 5*t@t-t.sum()**2

def logdet(a):return np.linalg.slogdet(a)[1]
rng=np.random.default_rng(237)
for L in (1,2,4,8,12):
    p=poly(L)
    assert at(p,0)==21**(2*L)
    for u in (.00015,.02,.3,.7,1.8,2.95):
        t=np.array([u,0.,0.,0.,0.])
        x=-4*np.sin(u/2)**2
        pred=2*(np.log(float(at(p,x)))-4*L*np.log(2))
        v=logdet(direct(t,L))
        assert abs(pred-v)<2e-9,(pred,v)
        assert abs(count(t,5,5.,.5,L)-v)<1e-7
    for t in rng.uniform(-np.pi,np.pi,(12,5)):
        assert abs(count(t,5,5.,.5,L)-logdet(direct(t,L)))<1e-8
        assert abs(light(t)-2*np.log(25-abs(np.exp(1j*t).sum())**2))<1e-8
print('30 slice and 60 five-phase determinant comparisons passed, 60 gauge comparisons passed.')

print('L, max absolute error for local log determinant change, 12 directions scaled by 2^-L')
v=rng.normal(size=(12,5))
v[:,4]=0
for t in v:t/=np.sqrt(Q(t))
for L in (3,5,8,12,16,20):
    a=(1-4.**(-L))/.75
    base=logdet(direct(np.zeros(5),L))
    errs=[]
    for t in v:
        test=logdet(direct(t*2.**(-L),L))-base
        pred=2*np.log1p(Q(t)*a*a/4)
        errs.append(abs(test-pred))
    print(L,'%.3g'%max(errs))
assert max(errs)<1e-6
root=brentq(lambda x:x*x*kv(2,x)-1,1,4)
print('Bessel zero of x^2 K2(x)-1, approx %.9f'%root)
print('asymptotic ||N|| / 2^L %.9f'%(2*np.sqrt(5)*root/3))
print('asymptotic single balanced pair n / 2^L %.9f'%(np.sqrt(10)*root/3))
print('asymptotic one-angle slice n / 2^L %.9f'%(4*np.log(2)/3))

from math import gamma
print('D, d, spin, x at sign change, ||N|| b^L for b=.5')
for D in (3,4,5,6):
    d=D-1
    G=tables(D)
    s=G.shape[1]
    assert np.max(abs(G.sum(0)))<1e-12
    for i in range(D):
        for j in range(D):
            assert np.allclose(dag(G[i])@G[j]+dag(G[j])@G[i],
                               np.eye(s)*(2 if i==j else -2/d),atol=1e-12)
    def form(x):
        return 2**(1-d/2)/gamma(d/2)*x**(d/2)*kv(d/2,x)
    if d>2:
        a=brentq(lambda x:2*s*form(x)-(d-2),.1,20)
        print(D,d,s,'%.8f %.8f'%(a,a*np.sqrt(D/d)/.75))
    else:print(D,d,s,'no finite change in the leading term')
    for b in (.3,.5,.7):
        L=12
        A=(1-b**(2*L))/(1-b*b)
        for r in (D,1.6*D):
            for j in range(4):
                t=rng.normal(size=D)
                t[-1]=0
                t/=np.sqrt(D*t@t-t.sum()**2)
                def exact(t):
                    B,C=layer(t,D,r,1-b)
                    h=np.kron(np.eye(L),B)-np.kron(np.eye(L,k=-1),np.eye(2*s))
                    k=np.kron(np.eye(L),C)
                    return logdet(np.block([[h,k],[-dag(k),dag(h)]]))
                got=exact(t*b**L)-exact(0*t)
                predicted=s*np.log1p(A*A/d)
                assert abs(got-predicted)<.025,(D,b,r,got,predicted)
                assert abs(light(t)-(D-3)*np.log(D*D-abs(np.exp(1j*t).sum())**2))<1e-8
print('96 additional local checks in 2 to 5 phase dimensions at two prices and three residual factors passed.')
