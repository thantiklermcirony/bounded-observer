"""Retrospective check using Tan et al., arXiv:1612.01618, Table III, p. 9.
All-trials columns only for the analysis. No external downloads needed.
"""
import itertools
from math import atan2, hypot, cos, pi, sin, sqrt
import numpy as np
from scipy.optimize import brentq, linprog
from scipy.stats import beta

# Derived sufficient statistics, in printed table order. Failure for rows 1-11
# is BB+DD, and for row 12 BD+DB. Counts are heralded trials.
N = np.array([11650,11379,10559,9690,10675,11859,13554,11884,11987,11014,11295,10461])
loss = np.array([367,248,309,205,295,286,388,271,352,244,355,260])
# Source check, separate 50th-trial columns. Printed N and total of the four cells.
printed = np.array([117,114,106,97,107,118,136,119,120,111,113,105])
summed = np.array([116,114,106,97,108,118,135,119,120,111,113,104])
assert N.sum()==136007 and loss.sum()==3580
assert (printed.sum(),summed.sum())==(1363,1361)
print('Tan et al. Table III. 50th trial row discrepancies, excluded columns')
print('Row number, printed total, sum of cells')
for i in np.flatnonzero(printed!=summed):
    print(i+1,printed[i],summed[i])
L=12
r=np.arange(L)
a=(2*(r//2)+1)*pi/L
b=2*((r+1)//2)*pi/L
u=lambda x:np.stack([np.cos(x),np.sin(x)],-1)
X=np.einsum('ij,ik->ijk',u(a),u(b)).reshape(L,4)
obs=loss/N
y=1-2*obs
C=obs.sum()
assert round(C,3)==.315
print('All trials, retained columns. Counts, failures, I6, signed sum')
print(N.sum(),loss.sum(),f'{C:.8f}',f'{y.sum():.8f}')
A=r%4<2
B=~A
U=np.stack([np.ones(L),(-1)**r],1)
print('Training and withheld counts',N[A].sum(),N[B].sum())

def fit(H,t):
    assert np.linalg.matrix_rank(H[t])==H.shape[1]
    return np.linalg.pinv(H[t])@y[t]

def logscore(p,t):
    assert min(p)>0 and max(p)<1
    return np.sum(loss[t]*np.log(p)+(N[t]-loss[t])*np.log1p(-p))

def predict(t):
    h=~t
    cols=[H[h]@fit(H,t) for H in (U[:,:1],U,X)]
    ps=[(1-z)/2 for z in cols]
    print('Held rows',' '.join(map(str,r[h]+1)))
    print('model, log score in nats, mean absolute probability error')
    for name,p in zip(('constant','alternating','planar'),ps):
        print(name,f'{logscore(p,h):.6f}',f'{np.abs(p-obs[h]).mean():.7f}')
    print('Projected signed half sum, measured signed half sum',
           f'{cols[-1].sum():.8f}',f'{y[h].sum():.8f}')
    print('row, predicted failure, measured failure')
    for i,p in zip(r[h],ps[-1]):
        print(i+1,f'{p:.7f}',f'{obs[i]:.7f}')
    return np.array([logscore(p,h) for p in ps])

joint=predict(A)+predict(B)
print('Two-way log score minus the alternating model')
print('constant',f'{joint[0]-joint[1]:.6f}','planar',f'{joint[2]-joint[1]:.6f}')

# Here we fit both halves only to ask how close the estimated 12 rates
# come to a single matrix. Exact primal/dual agreement up to tolerance.
c=np.array([0,0,0,0,1])
M=np.column_stack([np.vstack((X,-X)),-np.ones(24)])
rhs=np.r_[y,-y]
res=linprog(c,M,rhs,bounds=[(None,None)]*5)
assert res.success
d=res.ineqlin.marginals
assert np.max(abs(M.T@d-c))<1e-10 and max(d)<1e-10
assert abs(res.fun-rhs@d)<1e-10
assert np.linalg.norm(res.x[:4].reshape(2,2),ord=2)<1
print('Smallest uniform change to fit all empirical failure rates',
      f'{res.fun/2:.8f}')

# Independent implementation of R526 finite optimum.
def schedule(V):
    if V==0: return np.r_[np.zeros(L),pi]
    if V==1: return np.linspace(0,pi,L+1)
    def advance(t):
        angles=[0,t]
        for _ in range(2,L//2+1):
            x=angles[-1]
            if x>pi/2: break
            # sin(x)sin(z)+V cos(x)cos(z) = V cos(t)
            p,q=sin(x),V*cos(x)
            level=V*cos(t)
            h=hypot(sqrt(1-V*V)*sin(x),V*sin(t))
            angles.append(atan2(p,q)+atan2(h,level))
        return angles
    t=brentq(lambda t: advance(t)[-1]-pi/2,0,pi/2-.001,xtol=1e-24)
    half=advance(t)[:-1]
    assert len(half)==L//2
    return np.array(half+[pi/2]+[pi-x for x in reversed(half)])

def spin(h,g):
    if h==0: return 0.
    x=schedule(min(g/h,1))
    return (h*np.cos(x[:-1])@np.cos(x[1:])+g*np.sin(x[:-1])@np.sin(x[1:]))

P=fit(X,A).reshape(2,2)
h,g=np.linalg.svd(P,compute_uv=False)
print('First-fold fitted planar matrix')
for row in P: print(' '.join(f'{entry:.8f}' for entry in row))
print('Measured-plane singular values',f'{h:.8f}',f'{g:.8f}')
print('Full spin optimum bounds at the point estimate',
      f'{spin(h,g):.8f}',f'{spin(1,h):.8f}')
print('Classical option',L-2)
print('Outside guessing upper, all planar axes',f'{(1+sqrt(1-g*g))/2:.8f}')
print('Outside guessing upper, first nominal Alice axis',
      f'{(1+sqrt(1-np.linalg.norm(u(a[0]+pi/2)@P)**2))/2:.8f}')

# Simultaneous bounds only under fixed independent binomial counts per row.
# Each of 6 CP intervals receives alpha/6 and each tail alpha/12.
v,n=loss[A],N[A]
lo=beta.ppf(.05/12,v,n-v+1)
hi=beta.ppf(1-.05/12,v+1,n-v)
corners=np.array(list(itertools.product(*zip(1-2*hi,1-2*lo))))
mat=(corners@np.linalg.pinv(X[A]).T).reshape(-1,2,2)
assert len(mat)==64
s=(mat[:,0,0]+mat[:,1,1])/2
t=np.hypot(mat[:,0,0]-mat[:,1,1],mat[:,0,1]+mat[:,1,0])/2
gmin=min(s-t)
assert 0<gmin<g
print('Assuming independent fixed counts, 95 percent simultaneous')
print('weaker planar singular value at least',f'{gmin:.8f}',
      'guessing at most',f'{(1+sqrt(1-gmin*gmin))/2:.8f}')

# Construct two states with the same visible correlations and different
# outside records. The coordinate order is Z, X, Y.
I=np.eye(2)
pauli=np.array([[[1,0],[0,-1]],[[0,1],[1,0]],[[0,-1j],[1j,0]]])
pair=np.array([[np.kron(p,q) for q in pauli] for p in pauli])
def root(T):
    rho=(np.eye(4)+np.einsum('jk,jkab->ab',T,pair))/4
    eig,Q=np.linalg.eigh(rho)
    assert min(eig)>-1e-13 and abs(sum(eig)-1)<1e-13
    assert np.max(abs(np.einsum('ab,jkba->jk',rho,pair)-T))<1e-12
    return (Q*np.sqrt(np.where(eig<1e-14,0,eig)))@Q.conj().T

def distinguish(R,z):
    A=np.kron(z[0]*pauli[0]+z[1]*pauli[1],I)
    return sum(abs(np.linalg.eigvalsh(R@A@R)))
def check(h,g):
    H=sqrt(max(0,h*h-g*g))
    c,d=(g/h,H/h) if h else (1,0)
    Tlo=np.diag([h,g,-h*g])
    Thi=np.array([[h,0,0],[0,g,H],[0,d,-c]])
    assert np.allclose(Tlo[:2,:2],Thi[:2,:2])
    assert np.allclose(np.linalg.svd(Thi,compute_uv=False),[1,h,h])
    Lroot,Hroot=root(Tlo),root(Thi)
    for z in u(np.linspace(0,pi,51)):
        expect=sqrt(max(0,1-z[0]**2*g**2-z[1]**2*h**2))
        assert abs(distinguish(Lroot,z)-expect)<4e-8
        assert distinguish(Hroot,z)<4e-8
    assert spin(h,g)<=spin(1,h)+1e-10
check(h,g)
for i in range(11):
    for j in range(i+1):
        check(i/10,j/10)
print('67 pairs of physical completions checked, each at 51 axes')
