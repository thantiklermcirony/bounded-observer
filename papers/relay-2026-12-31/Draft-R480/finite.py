"""R480. Uniform finite error for coherent sources.
Dyadic interval coefficients and checked integer bounds first.
Direct-matrix diagnostics use complex double precision separately.
"""
from functools import lru_cache
from itertools import product
from math import isqrt
from pathlib import Path
import importlib.util
import os
import sys

sys.dont_write_bytecode = True
for key in ("OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS", "OMP_NUM_THREADS"):
    os.environ[key] = "1"
import numpy as np

def sibling(name, local, draft):
    base = Path(__file__).resolve().parent.parent
    path = next((base/d/(name+".py") for d in (draft,local) if (base/d/(name+".py")).is_file()))
    spec = importlib.util.spec_from_file_location(name+draft, path)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod

clock = sibling("clock", "R478-shared", "Draft-R478")
C, U, mul = clock.as_i, clock.U, clock.times
zero, one = C(0), C(1)
eye = np.array([[one,zero],[zero,one]],dtype=object)
X = eye[::-1]
Z = np.array([[one,zero],[zero,-one]],dtype=object)
K = (7*X+Z*C(5).root())*(one/3)
labels = list(product((1,-1),repeat=3))
sc = 1 << 29

def sign_roots(x):
    a = x.root()
    return a,-a

# Ten eigenvalue indices. Negative phase is marked by a minus on the index.
roots = sign_roots(C(6))+sign_roots(C(2)/3)+sign_roots(C(58)/3)
roots += tuple(t+2*s for s in (-1,1) for t in roots[:2])
points = {0:(one,zero)}
for i,lam in enumerate(roots,1):
    x = (1+lam/8)/2
    y = (1-x*x).root()
    points[i],points[-i] = (x,y),(x,-y)

def pick(lam):
    j, = [i+1 for i,a in enumerate(roots) if (a-lam).lo <= 0 <= (a-lam).hi]
    return j

@lru_cache(None)
def modes(label):
    # P_lambda |z=0> split by output vertex.
    s,a,b = label
    if a != b:
        pairs = [(t,(eye+K*(C(e)/roots[0]))*(one/2),eye*0)
                 for t,e in zip(roots[:2],(1,-1))]
    else:
        pairs = []
        for j in (1,-1):
            if s==1:
                m = (C(10)-C(28)*a*j/3).root()
                axis,move,shift = K-2*a*j*X,eye,0
            else:
                m,axis,move,shift = roots[0],K,X,-2*a*j
            for e in (1,-1):
                p = (eye+axis*(C(e)/m))*(one/4)
                pairs.append((e*m+shift,p,j*move@p))
    result=[]
    for lam,P,Q in pairs:
        h = lam/8
        i = pick(lam)
        v = points[i][1]
        for e in (1,-1):
            result.append((e*i,h,one/2+e*(h-1)/(4*v),e*one/v,P,Q))
    return result

@lru_cache(None)
def transfer(i,j):
    # K_j(t)^* K_i(t). Combine equal harmonics before taking any norms.
    s,a,b = labels[i]
    t,c,d = labels[j]
    G0 = eye*(C(6+a*c+b*d)/8)
    H = lambda x: (-2*X+Z*(x*C(5).root()))*(one/3)
    G1 = ((5+a*c+b*d)*eye+H(t)@H(s))*(one/8)
    out = {}
    for l,h,r,u,A,B in modes(labels[i]):
        for k,g,q,w,P,Q in modes(labels[j]):
            y = u*w/8
            T = eye*(r*q-y*h*g)
            M = P.T@(T+G0*y)@A+Q.T@(T+G1*y)@B
            key = (0,0) if l==k else tuple(sorted((l,-k)))
            out[key] = out.get(key,eye*0)+M
    return out

def upper_norm(M):
    # Integer upper endpoint for the largest singular value of a real 2x2.
    (a,b),(c,d) = M
    def hypot(p,q):
        return 1+isqrt(p.size().hi**2+q.size().hi**2)
    return (hypot(a+d,b-c)+hypot(a-d,b+c)+1)//2

def phase(key):
    i,j=key
    return mul(points[i],points[j])

@lru_cache(None)
def envelope(i,j):
    # Only a constant survives when the labels coincide, or the flip
    # pair is the same and left. Its norm is one by unitarity.
    s,a,b = labels[i]
    t,c,d = labels[j]
    if (a,b)==(c,d) and (s==t or a!=b):
        return (((0,0),U),)
    return tuple(sorted((k,upper_norm(M)) for k,M in transfer(i,j).items()))

@lru_cache(None)
def zpow(key,n):
    p=phase(key)
    x,y=one,zero
    for c in bin(n)[2:]:
        x,y=mul((x,y),(x,y))
        if c=='1':
            x,y=mul((x,y),p)
    return x,y

@lru_cache(None)
def pack(keys):
    # Combining at most two local keys. Columns carry the real and
    # imaginary coordinates, an upper weight and the exact constant mask.
    assert len(keys)<=2
    rows=[]
    for terms in product(*(envelope(i,j) for i,j,r in keys)):
        p,w,zero_mode = (one,zero),one,True
        for ((i,j,r),(key,m)) in zip(keys,terms):
            p = mul(p,zpow(key,r))
            w = w * clock.I(0,m)
            zero_mode &= key==(0,0)
        x,y = [a.lo*sc//U for a in p]
        assert max(abs(x),abs(y)) <= sc+2
        assert all(a.hi*sc <= (u+2)*U for a,u in zip(p,(x,y)))
        rows.append((x,y,(w.hi*sc+U-1)//U,int(zero_mode)))
    assert len(rows)<=64**len(keys)
    assert max(r[2] for r in rows) <= 2*sc
    assert sum(r[2] for r in rows) < 4**len(keys)*sc+2
    return np.array(rows,dtype=np.int64).T

@lru_cache(None)
def pair(keys):
    # |1-p*q|=|p-conj(q)|. Lower chord bound in units of 1/sc.
    x,y,w,m = pack(keys[:-1])[:,:,None]
    u,v,b,l = pack(keys[-1:])
    S = np.maximum(abs(x-u)-2,0)**2 + np.maximum(abs(y+v)-4,0)**2
    d = np.sqrt(S).astype(np.int64)
    assert d.min()>=0 and d.max()<4*sc
    d -= (d*d>S)
    assert np.all(d*d<=S)
    skip = (m*l)>0
    assert np.all((d==0)==skip)
    d[skip]=1
    # w*b/d upper-bounds sc times coefficient norm divided by chord.
    # Each term and the total must fit in a signed 64-bit integer.
    wprod = w*b
    assert int(w.sum())*int(b.sum())//int(d.min()) + d.size < (1<<63)
    v = (wprod+d-1)//d
    v[skip]=0
    return int(v.sum())

def uniform(rates):
    # One physical source sign per tuple. The label order matches the
    # matrix blocks below. Reuse equal envelopes, without imposing symmetry.
    groups = [s for block in (range(4),range(4,8)) for s in product(block,repeat=len(rates))]
    seen,index={},{}
    for i,j in product(range(8),repeat=2):
        key = envelope(i,j)
        index[i,j] = seen.setdefault(key,(i,j))
    def row(a):
        return sum(pair(tuple((*index[i,j],r) for i,j,r in zip(a,b,rates)))**2
                   for b in groups)
    bound = max(row(a) for a in groups)
    return (isqrt(bound)+sc)//sc


def mid(M):
    return np.array([[a.middle() for a in row] for row in M])

def complex_point(k):
    x,y = phase(k)
    return complex(x.middle(),y.middle())

def constant(i,j):
    s,a,b = labels[i]
    t,c,d = labels[j]
    if i==j or (a!=b and (a,b)==(c,d)):
        return np.eye(2)
    if a==b or c==d:
        return np.zeros((2,2))
    beta = np.sqrt(6)
    return sum((np.eye(2)+mid(K)/e)*(1-1/(8*(1-((8+e)/16)**2)))/2
               for e in (beta,-beta))

def physical_verify():
    w = sibling("direct", "R477-static", "Draft-R477")
    I = np.eye(2)
    V = np.array([[1,1],[1,-1]])/np.sqrt(2)
    F = np.kron(V,V)
    G = np.kron(I,np.diag([1.,0.]))+np.kron(w.X,np.diag([0.,1.]))
    launch = w.k(w.v[:,None], np.eye(4), w.zero[:,None], F)
    states = [launch, launch]
    steps = [w.physical(1),w.physical(-1)]
    times = np.arange(513)
    data = np.empty((len(times),8,8,4,4),complex)
    for t in times:
        columns=[]
        for j in (0,1):
            # Transform output displays back to simultaneous flip labels.
            f = np.einsum('aqcd,qb->bdac', states[j].reshape(40,4,4,4), F)
            ix = np.arange(4)
            columns.extend(f[ix,ix])
            f[ix,ix] = 0
            assert np.max(abs(f)) < 1.e-11
            states[j] = steps[j] @ states[j]
        assert np.max(abs(columns[1]-columns[5])) < 1.e-11
        assert np.max(abs(columns[2]-columns[6])) < 1.e-11
        U = np.array(columns)
        data[t] = np.einsum('jal,iak->ijlk',U.conj(),U)
    for i,j in product(range(8),repeat=2):
        T = transfer(i,j)
        co = np.array([mid(M) for M in T.values()])
        z = np.array([complex_point(k) for k in T])
        model = np.einsum('tk,kij->tij',z[None,:]**times[:,None],co)
        assert np.max(abs(model-(G@data[:,i,j]@G)[:,::2,::2])) < 1.e-10
        assert np.max(abs(G@np.kron(model,I)@G-data[:,i,j])) < 1.e-10
        assert np.max(abs(mid(T.get((0,0),eye*0))-constant(i,j))) < 1.e-12
    print("physical 160x160, both source signs and all carrier overlaps through tick 512 agree")
    return data[:,:,:,::2,::2]

def spectral_pair(r,N):
    keys = sorted({k for i,j in product(range(8),repeat=2) for k in transfer(i,j)})
    Z = np.array([complex_point(k) for k in keys])
    Z = Z/abs(Z)
    E = np.zeros((len(keys),8,8,2,2),complex)
    for i,j in product(range(8),repeat=2):
        for k,M in transfer(i,j).items():
            E[keys.index(k),i,j] = mid(M)
    E = E.reshape(len(keys),-1)
    q = Z[:,None]*(Z[None,:]**r)
    weights = np.ones_like(q)
    mask = abs(q-1)>1.e-12
    w = q[mask]
    weights[mask] = w*(1-w**N)/(N*(1-w))
    return (E.T@weights@E).reshape((8,8,2,2)*2)

def pair_map(data,r,N):
    # Same source, two displays per device. Use the active two-spinor.
    if N is None:
        G = np.array([[constant(i,j) for j in range(8)] for i in range(8)])
        D = np.outer(G,G).reshape((8,8,2,2)*2)
    elif data is None:
        D = spectral_pair(r,N)
    else:
        assert N==256
        a = data[1:257].reshape(256,-1)
        b = data[r:r*257:r].reshape(256,-1)
        D = (a.T@b/256).reshape((8,8,2,2)*2)
    q = np.array([(i,j) for group in (range(4),range(4,8))
                 for i in group for j in group])
    out = D.transpose(0,4,1,5,2,6,3,7).reshape(8,8,8,8,4,4)
    i,j = q.T
    return out[i[:,None],j[:,None],i,j]

def distance(A,B):
    return np.sum(abs(np.linalg.eigvalsh(A-B)))/2

def diagnostics(data):
    # A source entangled with an external qubit. Independently, a pure
    # state of both spins, both display pairs and a passive 3-level system.
    # Compress |++>,|--> of the source and its external qubit isometrically.
    rng = np.random.default_rng(48051)
    y = rng.normal(size=(16,3,4))+1j*rng.normal(size=(16,3,4))
    y /= np.linalg.norm(y)
    assert 0 < abs(np.vdot(y[0],y[1])) < np.linalg.norm(y[0])*np.linalg.norm(y[1])
    amp = np.vstack([y,y])/np.sqrt(2)
    def state(G):
        s = np.einsum('ial,ijkl,jbk->iajb',amp,G,amp.conj()).reshape(96,96)
        assert np.max(abs(s-s.conj().T)) < 1.e-11
        assert abs(s.trace()-1) < 1.e-10
        assert np.linalg.eigvalsh(s).min()>-1.e-11
        return s
    H = pair_map(data,2,None)
    D = state(H)
    P = np.repeat(np.array([i in (1,2) and j in (1,2)
                             for i,j in product(range(4),repeat=2)]),3)
    A = 2*D[:48,:48]
    p = float(np.linalg.norm(y[P[::3]])**2)
    off = P[:,None]*A*P
    assert abs(off.trace()-p) < 1.e-11
    assert np.max(abs(A*P-P[:,None]*A)) < 1.e-11
    assert np.max(abs(D-np.block([[A,off],[off,A]])/2)) < 1.e-11
    print("entangled preparations with two references, predicted flag probability %.8f" % p)
    for rate in (2,1):
        # The repeated rate violates the premise and is a negative control.
        assert np.max(abs(pair_map(data,rate,256)-pair_map(None,rate,256))) < 1.e-10
        for N in (256,65536,1000000):
            measured = state(pair_map(None,rate,N))
            diff = distance(D,measured)
            if rate==2:
                assert diff < 1331/N
            print("two devices, rates 1 and %d, ticks 1..%d, distance to flag model %.8f" %
                  (rate,N,diff))

if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Enable assertions")
    print("uniform trace-distance bound min(1,C/N)")
    for rates,target in [((1,),273),((1,2),1331),((1,3),375),((1,4),373),((1,2,4),2413)]:
        c = uniform(rates)
        assert c == target
        print("rates",rates,"C",c)
    diagnostics(physical_verify())
