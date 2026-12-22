"""Static branch spin model. Python 3 + NumPy only, deterministic."""
from itertools import product
from math import pi, sqrt, cos
from functools import reduce
import numpy as np

v = 24/25  # neutral comparison n=3,m=4
X, Y, Z = (np.array(p,complex) for p in ([[0,1],[1,0]], [[0,-1j],[1j,0]], [[1,0],[0,-1]]))
I = np.eye(2, dtype=complex)
kron = lambda seq: reduce(np.kron, seq, np.eye(1, dtype=complex))
comm = lambda a,b: a@b-b@a
anti = lambda a,b: a@b+b@a
sq = lambda a: np.linalg.norm(a)**2/len(a)
fmt = lambda a: ' '.join(f'{x:.8f}' for x in a)


def near(a,b):
    assert np.max(np.abs(a-b)) < 2e-10


def ports(d):
    q = d//2
    gs = [kron([Z]*j+[p]+[I]*(q-1-j)) for j in range(q) for p in [X,Y]]
    return gs + ([kron([Z]*q)] if d%2 else [])


def place(a, i, dims):
    return kron([a if j==i else np.eye(r) for j,r in enumerate(dims)])


def propagator(H):
    w, U = np.linalg.eigh(H)
    return lambda t: (U*np.exp(-1j*t*w))@U.conj().T


def pulse(G):
    d, r = len(G), len(G[0])
    x = [place(X,i,[2]*d) for i in range(d)]
    F = sum(np.kron(a,b) for a,b in zip(G,x))/sqrt(d)
    err = sum(sq(anti(a,b)) for j,a in enumerate(G) for b in G[:j])
    near(sq(F@F-np.eye(len(F))), err/d**2)
    # Columns span the input with all flag bits zero.
    U = propagator(F)(pi/2)[:,::2**d].reshape(r,2**d,r)
    hist = np.zeros(d+1)
    for j in range(2**d):
        hist[bin(j).count('1')] += sq(U[:,j,:])
    c = min(pi**2/128, (pi/4-1/3)/(max(d,4)-1))
    assert sqrt(hist[0])+1e-11 >= c*err/d**2
    near(hist.sum(),1.)
    return hist


def star(G, tag):
    d, r = len(G), len(G[0])
    dims = [r]+[2]*d
    O = place(Z,1,dims)
    H = sum(place(Y,j+1,dims)-v*np.kron(a,place(X,j,[2]*d))
            for j,a in enumerate(G))/2
    d1 = 1j*comm(H,O)
    d2 = 1j*comm(H,d1)
    m2, m4 = sq(d1),sq(d2)
    near(m2,1+v**2)
    near(m4,m2**2+v**4/4*sum(sq(comm(G[0],a)) for a in G[1:]))
    U = propagator(H)
    def C(t):
        a = U(t)
        return np.vdot(O, a.conj().T@O@a).real/len(a)
    h = .6
    D4 = 2*(C(2*h)-4*C(h)+3)/h**4
    assert D4 <= m4+1e-10
    rev = 2*pi/sqrt(1+v**2)
    if tag in ('Clifford','commuting'):
        for t in (.13,h,2*h,rev):
            expected = (2*cos(t)+cos(t*sqrt(1+3*v**2)))/3
            near(C(t), expected if tag=='Clifford' else cos(t*sqrt(1+v**2)))
    print(f'{tag:11s}',fmt(pulse(G)), '|',fmt([m2,m4,D4,C(rev)]))


def graph(name,n,rows):
    # Inputs 0..n-1, flags n..n+len(rows)-1. None denotes a pinned endpoint.
    fs = [(n+f,x,w) for f,(a,b) in enumerate(rows)
          for x,w in ((a,-v),(b,1.)) if x is not None]
    N = n+len(rows)
    adj = [[] for _ in range(N)]
    for j,(f,x,_) in enumerate(fs):
        adj[f].append((x,j))
        adj[x].append((f,j))
    G = [ports(len(L)) for L in adj]
    dims = [len(g[0]) for g in G]
    D = int(np.prod(dims))
    eye = np.eye(D)
    def half(x,j):
        return G[x][[e for _,e in adj[x]].index(j)]
    Q = [kron([half(i,j) if i in (x,f) else np.eye(r)
               for i,r in enumerate(dims)]) for j,(f,x,_) in enumerate(fs)]
    H = sum(w*q/2 for (_,_,w),q in zip(fs,Q))
    root = next(i for i in range(n,N) if len(adj[i])==2)
    z = place(Z,root,dims)
    chi = {root:z}
    queue, tree = [root],set()
    for a in queue:
        for b,j in adj[a]:
            if b not in chi:
                chi[b] = (-1j if a<n else 1j)*chi[a]@Q[j]
                tree.add(j)
                queue.append(b)
    assert len(chi)==N
    for i,a in chi.items():
        near(a,a.conj().T)
        for j,b in chi.items():
            near(anti(a,b),2*eye if i==j else 0.)
    signs = {}
    for j,(f,x,_) in enumerate(fs):
        W = Q[j]@(1j*chi[x]@chi[f])
        if j in tree:
            near(W,eye)
        else:
            near(W@W,eye)
            near(W,W.conj().T)
            for q in [*Q,*chi.values()]:
                near(comm(q,W),0.)
            signs[j] = W
    U = propagator(H)(1.17)
    evolved = U.conj().T@z@U
    rank = D//2**len(signs)
    all_freqs = []
    for labels in product((1,-1),repeat=len(signs)):
        B = np.zeros((N-n,n))
        P = eye.copy()
        for j,s in zip(signs,labels):
            P = P@(eye+s*signs[j])/2
        near(np.trace(P),rank)
        for j,(f,x,w) in enumerate(fs):
            B[f-n,x] = w*dict(zip(signs,labels)).get(j,1)
        lam,V = np.linalg.eigh(B@B.T)
        prediction = np.sum(V[root-n]**2*np.cos(1.17*np.sqrt(lam.clip(min=0))))
        near(P@anti(evolved,z),2*prediction*P)
        for i in range(N):
            rhs = (sum(B[j,i]*chi[n+j] for j in range(N-n)) if i<n else
                   -sum(B[i-n,j]*chi[j] for j in range(n)))
            near(P@(1j*comm(H,chi[i])-rhs),0.)
        freq = np.linalg.svd(B,compute_uv=False)
        if name=='pinned line':
            near(freq[::-1],np.sqrt(1+v**2-2*v*np.cos(pi*np.arange(1,n+1)/(n+1))))
        if name=='three arms':
            near(freq,[sqrt(1+3*v**2),1.,1.])
            R = (freq[-1]/freq[0])**2
            ell, cubic = v*(1+2*R)/3, 2*v*(R-1)/3
            C = np.linalg.inv(B@B.T)
            near(ell,v*(C[0,0]+C[0,1]))
            near(cubic,2*v*C[0,1])
            for s in product((1,-1),repeat=3):
                near(ell*sum(s)+cubic*np.prod(s),np.tanh(np.arctanh(v)*sum(s)))
            print('Star to classical redraw: squared ratio, linear, cubic',fmt([R,ell,cubic]))
        if name=='reversed arms':
            near(freq,[sqrt(3+v**2),v,v])
            near((freq[-1]/freq[0])**2,v**2/(3+v**2))
        all_freqs.append(fmt(freq))
    print(f'{name:15s} dim={D:3d} sectors={2**len(signs)} rank={rank:3d}',
          ' | '.join(sorted(set(all_freqs))))


for d in range(1,10):
    gs = ports(d)
    r = 2**(d//2)
    for i,a in enumerate(gs):
        for j,b in enumerate(gs):
            near(anti(a,b),2*np.eye(r) if i==j else 0.)
for d in range(1,6):
    near(pulse(ports(d)),np.eye(d+1)[1])
print('PASS: Clifford relations d=1..9, exactly one flipped flag d=1..5.')
print('n=3,m=4; pulse P(0..3 flips) | second moment, fourth moment, finite D4(.6), C(t_rev)')
star(ports(3),'Clifford')
star([place(Z,i,[2]*3) for i in range(3)],'commuting')
star([X,(X+Y)/sqrt(2),Z],'tilted')
blank,one = pulse([Z]*3)[:2]
near(blank,cos(pi/(2*sqrt(3)))**6)
assert one**3 < .020 and (1-blank)**54 < .05 < (1-blank)**53
print('Graphs: distinct singular spectra by loop sector, descending frequencies.')
graph('three arms',4,[(0,1),(0,2),(0,3)])
graph('reversed arms',4,[(1,0),(2,0),(3,0)])
graph('four arms',5,[(0,1),(0,2),(0,3),(0,4)])
graph('pinned line',3,[(None,0),(0,1),(1,2),(2,None)])
graph('triangle',3,[(0,1),(1,2),(2,0)])
graph('triangle+leaf',4,[(0,1),(1,2),(2,0),(0,3)])
graph('three paths',2,[(0,1),(0,1),(0,1)])
print('PASS: spin matrices, strings, fluxes, Heisenberg equations, local return. Tolerance 2e-10.')
