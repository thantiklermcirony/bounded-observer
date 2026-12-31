"""Deterministic cross-checks of R512 clock diagnostics. No hardware or fitted data."""
import numpy as np
from math import log,ceil

if not __debug__:
    raise RuntimeError('Enable assertions.')


def resolve(L,S):
    n=S.shape[1]
    assert np.linalg.eigvalsh((L+L.T)/2).max()<1e-11
    assert np.allclose(S.T@S,np.eye(n))
    R=np.linalg.inv(np.eye(len(L))-L)
    B=S.T@R@S
    G=(B+B.T)/2-B.T@B
    E=R@S-S@B
    cost=E.T@E
    diss=-(R@S).T@((L+L.T)/2)@(R@S)
    assert np.allclose(G,cost+diss)
    assert np.linalg.eigvalsh(G).min()>-1e-11
    if np.max(np.abs(G))<1e-10:
        assert np.allclose(L@S,S@(np.eye(n)-np.linalg.inv(B)))
    return np.array([np.trace(M) for M in (G,cost,diss)])


R=np.array([[0.,-1.],[1.,0.]])
I=np.eye(2)
Z=np.diag([1.,-1.])
X=np.array([[0.,1.],[1.,0.]])
print('Model, total, leakage, dissipation')
for name,L,S in [('closed',R,I),('missing',R,I[:,:1]),('loss',-I,I[:,:1]),('both',R-I,I[:,:1])]:
    v=resolve(L,S)
    print(name,*(f'{x:.6f}' for x in v))
    if name in ('missing','loss'):assert abs(v[0]-.25)<1e-10

rng=np.random.default_rng(512)
for n in range(2,10):
    for d in range(1,n+1):
        A=rng.normal(size=(n,n))
        V=rng.normal(size=(n,n))
        for L in [A-A.T,A-A.T-V@V.T/n]:
            S=np.linalg.qr(rng.normal(size=(n,d)),mode='reduced')[0]
            resolve(L,S)
print('88 random matrix checks of the projected resolvent identity.')

# Non-normal dissipative examples. Compute exp by a convergent Taylor sum
# on a grid. Integrate squared compressed norm by positive Gauss weights.
def expL(L,t):
    Q=np.eye(len(L))
    term=Q.copy()
    for i in range(1,75):
        term=(term@L)*(t/i)
        Q=Q+term
    return Q


nodes,weights=np.polynomial.legendre.leggauss(80)
for L in [np.array([[-.2,1.1],[-1.1,-.9]]),np.array([[-1.,2.],[0.,-1.]])]:
    assert np.max(np.linalg.eigvalsh(L+L.T))<1e-12
    def loss(t):return 1-expL(L,t)[0,0]**2
    D=sum(w*loss(t+1)/2 for t,w in zip(nodes,weights))
    vals=[loss(t) for t in np.linspace(0,2,241)]
    assert np.min(vals)>=-1e-10 and max(vals[:121])<=4*D
    assert max((1-i/240)*v for i,v in enumerate(vals))<=2*D
    print(f'Non-normal uniform [0,2] example: D={D:.8f}, max to median={max(vals[:121]):.8f}.')

# A directly measurable control for two alternatives, distinct from the
# comparison-only test in shared.py. Same random angle applied to both replicas.
p0=np.kron(I/2,(I+X)/2)
Y=1j*R
for name,A in [('local',np.kron(I,R)),('joint',np.kron(R,Z))]:
    assert np.allclose(A@A,-np.eye(4))
    corr=[]
    for phase in 2*np.pi*np.arange(256)/256:
        U=np.eye(4)*np.cos(phase/2)+A*np.sin(phase/2)
        p=U@p0@U.T
        xb,zb,yy=[np.trace(p@M).real for M in (np.kron(I,X),np.kron(I,Z),np.kron(Y,Y))]
        assert abs(xb-np.cos(phase))<1e-12
        assert np.allclose((zb,yy),(-np.sin(phase),0) if name=='local' else (0,np.sin(phase)))
        corr.append([xb,zb,yy])
    data=np.array(corr)
    assert np.max(np.abs(data.mean(axis=0)))<1e-12
    agreement=(1+(data**2).mean(axis=0))/2
    print(name,'same-stop agreement on X, Z, YY',*(f'{x:.5f}' for x in agreement))
    assert np.allclose(agreement,[.75,.75,.5] if name=='local' else [.75,.5,.75])
print('Calibrated Z-pair midpoint test, 5 percent per simple hypothesis:',ceil(32*log(20)))

# Same one-stop visible state, different comparison with a second survivor.
# S is span(I,X), the pure +X input is (I+X)/2. Gauss-Laguerre
# integrates exp(-t) times each component. The production answers
# below are independently computed by exact rational Laplace integrals.
from fractions import Fraction as F
nodes,weights=np.polynomial.laguerre.laggauss(64)
P=(I+X)/2
for name,xy in [('turn',[np.cos(nodes),np.sin(nodes)]),('dephase',[np.exp(-nodes),nodes*0])]:
    rho=np.stack([(I+x*X+y*Y)/2 for x,y in zip(*xy)])
    assert np.linalg.eigvalsh(rho).min()>-1e-12
    avg=np.einsum('j,jab->ab',weights,rho)
    assert abs(np.trace(X@avg).real-.5)<1e-10
    shared=np.einsum('j,jab,jba',weights,rho,rho).real
    independent=np.trace(avg@avg).real
    a,b=(F(7,8),F(1)) if name=='turn' else (F(13,16),F(5,6))
    assert abs((1+independent)/2-float(a))<1e-10
    assert abs((1+shared)/2-float(b))<1e-10
    print(name,'visible X = 1/2, survivor plus rates independent, shared:',a,b)
assert F(5,6)**17<F(1,20)<F(5,6)**16
print('Independent midpoint bound:',ceil(512*log(20)),'Shared all-plus rule: 17.')
