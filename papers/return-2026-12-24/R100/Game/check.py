"""Archive-conditioned model predictions only. No future-question game was played."""
from pathlib import Path
import itertools,json,runpy
import numpy as np
from math import sqrt
data=Path(__file__).resolve().parents[1]/'Evidence'
fit=runpy.run_path(str(data/'check.py'))
A,B=fit['A'],fit['B']
W=B.sum(1)
states=np.array([[1,0],[-3/5,4/5],[-12/13,-5/13]])
R=B/W[:,None]
eff=np.linalg.solve(np.column_stack((np.ones(3),states)),R)
assert np.linalg.norm(eff[1:])<1/sqrt(2)
samples=json.loads((data/'counts.json').read_text())['samples']
H=np.array([[1,1,-1,-1],[1,-1,1,-1],[1,-1,-1,1]])/2
def score(M):
    late=np.linalg.norm(M,axis=1).sum()
    early=max(np.linalg.norm(np.array(z)@M) for z in itertools.product([-1,1],repeat=len(M)))
    return np.array([.5+early/(2*len(M)),.5+late/(2*len(M)),(late-early)/(2*len(M))])
def d2(T):return np.linalg.norm(np.linalg.svd(T,compute_uv=False)[2:])
def games(J,S):
    p=J.sum(1)
    V=J@S
    V-=np.outer(p,V.sum(0))
    assert np.linalg.norm(V.sum(0))<1e-12
    M=H@V
    assert np.all(np.linalg.norm(M,axis=1)<=.5+1e-12)
    U,t,Basis=np.linalg.svd(V,full_matrices=False)
    assert np.allclose(V,U@np.diag(t)@Basis)
    pair=U[:,:2].T/sqrt(2)
    assert np.max(np.ptp(pair,axis=1))<=1+1e-11
    fixed=score(M)
    chosen=score(pair@V)
    assert np.isclose(chosen[2],(t[0]+t[1]-np.hypot(t[0],t[1]))/(4*sqrt(2)))
    return fixed,chosen,pair,V
for j,group in enumerate(samples.values()):
    T=np.array(next(v['four'][0] for v in group if v['xy']==[9,3])).reshape(4,4)/200000
    F=A[j*4:j*4+4] if j<2 else np.rint(fit['refit'](T)*1e9)
    J=F*W;J=J/J.sum()
    Q=J@R
    assert np.linalg.norm(Q-T)<.0125
    p=J.sum(1)
    fixed,chosen,pair,V=games(J,states)
    assert np.allclose(Q,np.outer(p,Q.sum(0))+V@eff[1:])
    g=d2(T)-.0125
    L=np.array([g**2/3,(2-sqrt(2))*g/4])
    assert fixed[-1]>L[0]>0 and chosen[-1]>L[1]>0
    print('Layout %03d'%(0,1,3)[j])
    print('  D2=%.9f, compatible loss floor %.9f'%(d2(T),g))
    print('  fixed game   early %.9f late %.9f gap %.9f   uniform lower bound %.10f'%(*fixed,L[0]))
    print('  chosen game  early %.9f late %.9f gap %.9f   uniform lower bound %.10f'%(*chosen,L[1]))
    # A readable classical memory can copy its input label once and use it forever.
    for name,pay in [('fixed',H),('chosen',pair)]:
        t=pay@(J-np.outer(p,J.sum(0)))
        clas=.5+abs(t).sum()/(2*len(t))
        print('  classical %s early = late %.9f'%(name,clas))
    print('  chosen score rows (subtract the independent comparator entry)')
    for row in pair:print('   ',' '.join('%+.9f'%x for x in row))
rng=np.random.default_rng(10096)
for _ in range(1000):
    J=np.diag(rng.dirichlet(np.ones(4)))
    S=rng.normal(size=(4,3));S/=np.maximum(1,np.linalg.norm(S,axis=1))[:,None]
    E=rng.normal(size=(3,3));E/=np.linalg.norm(E,axis=1)[:,None]
    e=np.vstack((E,-E))/6
    Q=J@(1/6+S@e.T)
    fixed,chosen,_,V=games(J,S)
    assert fixed[-1]+1e-12>=d2(Q)**2/3
    assert chosen[-1]+1e-12>=(2-sqrt(2))*d2(Q)/4
print('1000 random qubit games passed. Archive data do not include these interventions.')
