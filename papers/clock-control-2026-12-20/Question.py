"""Checks for Which question comes later? Python 3, NumPy, no downloads."""
from pathlib import Path
from itertools import combinations,product
from fractions import Fraction as F
from math import sqrt
from collections import defaultdict
import csv
import numpy as np
import ticks
if not __debug__:raise SystemExit("Enable assertions.")
root=Path(__file__).resolve().parents[2]
bio=root/'experiments/2026-12-18-records/biofinal/channels'
qdir=root/'experiments/2026-12-19-measurements/reset/source'
def rows(p):
    with p.open(encoding='utf-8-sig',newline='') as stream:return list(csv.DictReader(stream))

def read(t,x,y):
    assert x*x+y*y==1
    a,b=ticks.ones.copy(),ticks.zero.copy()
    a[ticks.start]=F(x)
    b[ticks.start]=F(y)
    for _ in range(t):a,b=ticks.step(a,b)
    return tuple(4160*p for p in ticks.regions(ticks.power(a,b)))

def dot(a,b):return sum(x*y for x,y in zip(a,b))
def det(a,b):return a[0]*b[1]-a[1]*b[0]
def table(t):
    p,q,r,s=[read(t,*w) for w in [(1,0),(-1,0),(0,1),(0,-1)]]
    c=tuple((x+y)/2 for x,y in zip(p,q))
    R=tuple((a-b,u-b) for a,u,b in zip(p,r,c))
    assert all(u+v==2*b for u,v,b in zip(r,s,c))
    for k in range(-12,13):
        v=F(1-k*k,1+k*k),F(2*k,1+k*k)
        assert read(t,*v)==tuple(y+dot(row,v) for y,row in zip(c,R))
    print('Tick',t, 'constant',*(int(x) for x in c),'rows',[(int(x),int(y)) for x,y in R])
    return c,R
for t in range(4):
    C,R=table(t)
    assert sum(C)==4160
    assert all(sum(v)==0 for v in zip(*R))
    if t<3:assert det(R[0],R[1])==0
    if t>=2:
        # Bit probability (29+20*n.v)/130. Decoder endpoints use
        # coefficients -29/20 and 101/20 along the chosen unit axis.
        G=R[1]
        h=dot(G,G)
        for numerator in [-29,101]:
            for c,r in zip(C,R):
                z=F(numerator,20)*dot(r,G)
                assert (c*c*h if z<0 else (4160-c)**2*h)>z*z
    if t==2:assert R==((0,0),(-100,0),(100,0))
assert C==(1925,490,1745) and R==((-5,-40),(-170,200),(175,-160))
assert h==68900 and abs(det(R[0],G))==abs(det(R[2],G))==7800
assert 262**2<h<263**2 and dot(R[0],G)<0 and dot(R[2],G)<0
assert dot(R[0],G)**2<28**2*h
assert F(7800**2,4160**2*h)==F(9,256*689)
print('Sharp one-score error %.10f. Coherent two-outcome readout has valid decoder endpoints.'%(3/(16*sqrt(689))))
# Invariant reference. Two adjacent sector projections with t=3/10.
t=F(3,10)
assert (1+24*t)/39==F(41,195)
assert 100*t*(1-t)==21
assert dot(R[2],G)==-61750
for coeff in (-F(41,5),F(154,5)):
    for c,r in zip(C,R):
        z=coeff*dot(r,G)
        assert (c*c if z<0 else (4160-c)**2)*21*h > z*z
assert F(490,262)+F(1745*263,61750)<F(52,5)
assert F(10,26)*F(1,2)*F(1,2)==F(5,52)
print('Invariant bit: three-level endpoints valid. Two-level maximum 5/52 below necessary visibility.')
# A late classical bit made only from the region must fail at this accuracy.
lo=(F(1925-42,4160)-F(42,262))/(1-F(490-42,4160))
hi=F(28+42,262-42)
assert lo>hi
print('Region-only lower bound > 42/4160. Incompatible slopes %.6f and %.6f.'%(float(lo),float(hi)))

def triangle(X):
    # Distance to the opposite segment in maximum norm. Minimize a
    # piecewise linear maximum at endpoints and line intersections.
    ds=[]
    for i,t in enumerate(X):
        a,b=[x for j,x in enumerate(X) if i!=j]
        lines=[(s*(z-v),s*(u-v)) for s in (-1,1) for z,u,v in zip(t,a,b)]
        points=[F(0),F(1)]+[F(x-y,u-v) for (x,u),(y,v) in combinations(lines,2)
                        if u!=v and 0<=F(x-y,u-v)<=1]
        ds.append(min((max(x-y*p for x,y in lines),p) for p in points))
    return ds
T=[tuple(x/4160 for x in read(3,*w)) for w in [(F(3,5),-F(4,5)),(1,0),(F(3,5),F(4,5))]]
arcs=triangle(T)
assert min(arcs)==(F(3,800),F(57,80))
print('Three-phase mixture floor',min(arcs)[0]/2,'at mixture',min(arcs)[1])
# A second independent check by trying all six orders on a triple.
def by_order(x,y):
    from itertools import permutations
    return min(max([F(0)]+[(z[i]-z[j])/2 for i,j in combinations(order,2)
                            for z in (x,{u:s*a for u,a in y.items()})])
               for s in (-1,1) for order in permutations(x))
def gap(x,y):
    both=[(F(0),None),(F(0),None)]
    for i,j in combinations(sorted(x.keys()&y.keys()),2):
        a=x[i]-x[j];b=y[i]-y[j]
        k=int(a*b<0)
        v=min(abs(a),abs(b))/2
        if v>both[k][0]:both[k]=(v,(i,j))
    return min(g for g,p in both),both
def king():
    out=defaultdict(lambda:defaultdict(list))
    for r in rows(qdir/'kingston_counts.csv'):
        for i in ('00','01','10','11'):
            out[(r['cut'],r['qubit'],r['campaign'])][i].append((int(r['y'+i]),int(r['n'+i])))
    return {k:{i:F(sum(a for a,b in v),sum(b for a,b in v)) for i,v in d.items()} for k,d in out.items()}
z=king()
for x in product(range(3),repeat=3):
    for y in product(range(3),repeat=3):
        a,b=dict(enumerate(x)),dict(enumerate(y))
        assert by_order(a,b)==gap(a,b)[0]
print('Two orders: 729 exhaustive triple checks.')
for cut in ('0.45','0.5','0.55'):
    scores=[gap(z[cut,q,'0'],z[cut,q,'1'])[0] for q in ('48','49','50')]
    print('Kingston',cut,'across campaigns in percentage points:',*(format(float(100*x),'.6f') for x in scores))
assert gap(z['0.5','50','0'],z['0.5','50','1'])[0]==F(1348,520749)
def cells():
    a=defaultdict(dict)
    for r in rows(bio/'currents.csv'):
        a[int(r['cell'])][(int(r['protocol']),int(r['sweep']))]=tuple(int(r['y'+str(t)]) for t in range(10,200,5))
    return a
data=cells()

cases=[(4,i+1) for i in range(16)]
m=np.array([[data[c][i] for i in cases] for c in sorted(data)],dtype=np.int64)
assert m.shape==(9,16,38)
assert abs(m).max()<10**8
times=list(combinations(range(38),2))
def show(g):return ' '.join(format(s/2000,'.4f') for s in g)
i,j=np.triu_indices(16,k=1)
D=m[:,i,:]-m[:,j,:]
def contrast(A,t,u):
    x,y=A[...,t],A[...,u]
    return np.sign(x)*np.sign(y)*np.minimum(abs(x),abs(y))
best=None
for t,u in times:
    v=contrast(D,t,u)
    low=v[:5].min(0);rev=(-v[:5]).min(0)
    p,q=int(low.argmax()),int(rev.argmax())
    candidate=(min(low[p],rev[q]),-t,-u,p,q)
    if best is None or candidate>best:best=candidate
r,t,u,p,q=best
t,u=-t,-u
pairs=tuple((int(i[h])+1,int(j[h])+1) for h in (p,q))
assert (r,t,u,pairs)==(5352,0,36,((2,7),(6,9)))
v=contrast(D,t,u)
print('Protocol 4. Training cells 1-5, times',10+5*t,10+5*u,'ms, same / reversed',pairs)
print('Fixed comparisons, signed margins in pA:',show(np.minimum(v[:,p],-v[:,q])))
assert sum(np.minimum(v[5:,p],-v[5:,q])>0)==1
print('All 16 returns, either pair, tolerances in pA:',show(np.minimum(v.max(1),-v.min(1))))
for k in (3,4):
    sets=np.array(list(combinations(range(16),k)))
    ii,jj=np.triu_indices(k,k=1)
    A=m[:,sets[:,ii],:]-m[:,sets[:,jj],:]
    def score(t,u):
        v=contrast(A,t,u)
        return np.maximum(0,np.minimum(v.max(2),-v.min(2)))
    g=score(t,u)
    for n in (5,9):
        idx=int(g[:n].min(0).argmax())
        print('Size',k,'cells used',n,'qualifying',int((g[:n].min(0)>0).sum()),'of',len(sets))
        if g[:n,idx].min()>0:
            print('Best indices',*(sets[idx]+1),'tolerances',show(g[:,idx]))
    if k==4:
        assert (g.min(0)>0).sum()==118 and g.min(0).max()==4001
        assert list(sets[idx]+1)==[5,10,12,14]
        for f in range(9):
            x,y=({j:F(int(m[f,j,b]),1000) for j in sets[idx]} for b in [t,u])
            assert F(int(g[f,idx]),2000)==by_order(x,y)
    else:
        assert (g.min(0)>0).sum()==0
        alltimes=np.stack([score(a,b) for a,b in times])
        for n in (5,9):
            scores=alltimes[:,:n,:].min(1)
            r,h=np.unravel_index(scores.argmax(),scores.shape)
            a,b=times[r]
            print('All times, triples, cells used',n,'qualifying',int((scores>0).sum()),'of',scores.size)
            print('Best times',10+5*a,10+5*b,'indices',*(sets[h]+1),'tolerances',show(alltimes[r,:,h]))
        assert scores.size==393680 and (scores>0).sum()==238
        assert scores.max()==1524 and (a,b)==(6,35)
print('Exploratory archive comparisons, no independent noise estimates or new trials.')

# Independent matrix check. Form the 26-site unitary directly, compare it
# to the invariant token measurement over a grid of phases, and include an
# extremizer. Degenerate total-number sectors carry the off-diagonal terms.
N=26
I=np.eye(N,dtype=np.complex128)
V=I.copy()
for _ in range(3):
    for parity in (0,1):
        for j in range(parity,N-1,2):
            U=np.array([[1+1j,1-1j],[1-1j,1+1j]])/2
            V[j:j+2,:]=U@V[j:j+2,:]
assert np.max(abs(V.conj().T@V-I))<1e-12
rows=np.array([[-5,-40],[-170,200],[175,-160]])
base=np.array([1925,490,1745])
axis=rows[1]/np.linalg.norm(rows[1])
nu=axis[0]+1j*axis[1]
a=41/195;b=np.sqrt(21)/39
D=np.array([(base+(k-a)/b*(rows@axis))/4160 for k in [0,1]])
assert np.min(D)>0 and np.max(abs(D.sum(axis=1)-1))<1e-12
effect=np.zeros((6,6),dtype=complex)
for j in (1,2):
    m=np.zeros(6,dtype=complex)
    m[j]=np.sqrt(.3)
    m[3+j-1]=np.sqrt(.7)*nu
    effect+=np.outer(m,m.conj())
Z=np.diag([0,1,2,1,2,3])
assert np.max(abs(effect@Z-Z@effect))<1e-11
assert np.max(abs(effect@effect-effect))<1e-11
worst=0.;inv=0.;mid=0.
theta=np.r_[np.arange(4096)*(2*np.pi/4096),np.angle(1j*nu)]
z=np.exp(1j*theta)
wave=np.ones((26,len(theta)),complex)/np.sqrt(26)
wave[17,:]*=z
p=abs(V@wave)**2
truth=np.array([p[:12].sum(axis=0),p[12:14].sum(axis=0),p[14:].sum(axis=0)])
for phi in np.arange(17)*2*np.pi/17:
    u=np.vstack([np.ones_like(z)*5,z*np.exp(1j*phi)])/np.sqrt(26)
    ref=np.exp(1j*np.arange(3)*phi)/np.sqrt(3)
    state=(u[:,None,:]*ref[None,:,None]).reshape(6,-1)
    q=(state.conj()*(effect@state)).sum(axis=0).real
    pred=D.T@np.vstack([1-q,q])
    inv=max(inv,abs(q-a-b*np.real(z*nu.conjugate())).max())
    worst=max(worst,abs(pred-truth).max())
    mid=max(mid,abs(pred[1]-truth[1]).max())
assert abs(worst-3/(16*np.sqrt(689)))<1e-12 and max(mid,inv)<1e-12
print('Direct 26-site and token matrices:',len(theta)*17,'settings. Sharp error and phase invariance within 1e-12.')
