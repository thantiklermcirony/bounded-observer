"""R583. Connected interiors, exact port histories and finite access.
Local NumPy only. Qubit 0 is the most significant bit.
"""
from itertools import product
from math import pi, sqrt, factorial
import numpy as np

def cells(n):
    k = np.arange(2**n)
    bit = np.array([(k >> j) & 1 for j in reversed(range(n))])
    ups = []
    for j in range(n):
        v = np.zeros((len(k), len(k)), dtype=np.int64)
        idx = k[bit[j] == 0]
        v[idx + (1 << (n-1-j)), idx] = 1
        ups.append(v)
    return ups, bit, bit.sum(axis=0)

def hop(r, i, j):
    a = r[i] @ r[j].T
    return a + a.T

def ends(n, m, h, eps):
    r, bit, count = cells(n)
    om = 4*sqrt(2)*m + 2
    H = np.diag(om*count)
    H += sum(hop(r,i,j) for i in (0,1) for j in (2,3))
    sing = (np.diag(bit[2] ^ bit[3])-hop(r,2,3))/2
    H += h*sing
    if n >= 5:
        H += np.diag(bit[:4].sum(axis=0)*bit[4]/(8*m))
        H += np.diag(sum(2.**(-(k+2))*bit[k+4]*bit[k+5]
                        for k in range(n-5))/m) if n>5 else 0
        H += eps/(n-4)*(hop(r,0,4)+sum(hop(r,k,k+1) for k in range(4,n-1)))
    return H, count, sing, r

def units(H):
    E,V = np.linalg.eigh(H)
    return lambda t:(V*np.exp(-1j*t*E)) @ V.conj().T

def passive(H,count,m):
    assert np.linalg.norm((count[:,None]-count[None,:])*H)<1.e-11
    sectors = [np.linalg.eigvalsh(H[np.ix_(count==k,count==k)])
               for k in range(max(count)+1)]
    assert abs(min(x.min() for x in sectors)-H[0,0])<1e-9
    assert abs(max(x.max() for x in sectors)-H[-1,-1])<1e-9
    lo,hi = [0.],[0.]
    for p in range(1,m+2):
        L = np.full(len(lo)+max(count),np.inf)
        U = np.full_like(L,-np.inf)
        for j,es in enumerate(sectors):
            for i in range(len(lo)):
                L[i+j] = min(L[i+j],lo[i]+es[0])
                U[i+j] = max(U[i+j],hi[i]+es[-1])
        lo,hi = L,U
        assert (min(L[1:]-U[:-1])>=-1.e-9)==(p<=m)
    return H[-1,-1]-H[0,0]

def spectral(H,r):
    E,V = np.linalg.eigh(H)
    delta = np.abs(E[:,None]-E[None,:])
    return max(np.max(delta[np.abs(V.conj().T@A@V)>1e-8]) for A in (r[0],r[0]@r[0].T))

def comparison():
    steps = [0.31,0.46,0.12,0.25]
    rng = np.random.default_rng(583)
    gates = [np.linalg.qr(rng.normal(size=(4,4))+1j*rng.normal(size=(4,4)))[0]
             for _ in steps]
    def reduced(n,h,eps):
        H,N,_,_ = ends(n,2,h,eps)
        U = units(H)
        p = 2.**(-N)
        rho = np.diag(p/p.sum())
        for t,g in zip(steps,gates):
            M = U(t)@np.kron(g,np.eye(2**(n-2)))
            rho = M @ rho @ M.conj().T
        return np.trace(rho.reshape(4,-1,4,2**(n-2)),axis1=1,axis2=3)
    ports = reduced(5,0,0.)
    print('Coherent port sequence, m=2. Distances to the 5-site diagonal-linked example')
    print('n  span  exact_history_sample  weak_hop_sample  weak_hop_bound')
    for n in range(5,9):
        eps = .03
        ref = reduced(n,2,0.)
        near = reduced(n,2,eps)
        tr = lambda A:np.abs(np.linalg.eigvalsh(A-ports)).sum()/2
        assert tr(ref)<1.e-11 and tr(near)<=eps*sum(steps)
        B = ends(n,2,2,eps)[0][-1,-1]
        print('%d %.6f %.6f %.6f %.6f'%(n,B,tr(ref),tr(near),eps*sum(steps)))

def geometry():
    T = pi/2
    for h in (0.,2.):
        H,N,sing,r = ends(4,2,h,0)
        assert np.array_equal(H@sing,sing@H)
        ev = units(H)
        u,w = ev(T),ev(T/2)
        # b=1000,c=0100,i=0010,j=0001
        pr = np.abs([u[4,8],w[2,8],w[1,8],u[2,2]])**2
        assert np.allclose(pr,[1,.25,.25,h/2],rtol=0.,atol=1e-12)
        print('h=%d, b to c; b to i,j halfway; i to i: '%h+' '.join('%.2f'%x for x in pr))
    rows = 0
    for n,m,h,weak in product(range(4,9),(1,2,3,5),(0.,2.),(False,True)):
        if n==4 and weak:continue
        H,N,sing,r = ends(n,m,h,.25/m if weak else 0.)
        B = passive(H,N,m)
        F = spectral(H,r)
        assert B <= (3*n-3)*F+1e-8
        if m>1:assert B <= (n+(n-1)/(m-1))*F+1e-8
        rows += 1
    print('Spectra, m-passivity and next-copy failure checked for', rows, 'Hamiltonians')

def shell_witness(G):
    # Select targets that are initially empty and have nonzero signed shortest-path sums.
    n = len(G)
    r,bit,N = cells(n)
    d = np.full(n,n,dtype=int);d[0]=0
    for a in range(n):
        for i,j in zip(*np.nonzero(G)):
            d[j] = min(d[j],d[i]+1)
    if max(d)==n:return None
    R = max(d)
    amp = np.zeros_like(bit);amp[0,:]=1
    for a in range(1,R+1):
        for j in np.where(d==a)[0]:
            amp[j]=sum(G[i,j]*amp[i]*(1-2*bit[i]) for i in np.where(d==a-1)[0])
    targets = (amp!=0)&(bit==0)
    witness = np.argmax(targets.sum(axis=0))
    k = targets[:,witness].sum()
    assert k>=R+1 and n<=1+(k-1)*2**R
    assert targets[:,bit[0]==0].sum(axis=0).mean() >= 1+sum(2.**(-d[1:]))
    A = sum(G[i,j]*hop(r,i,j) for i in range(n) for j in range(i))
    # Diagonal terms may include all sites, irrespective of graph distance.
    A += np.diag(bit[-1]*bit[0]+(2*N+1))
    seq = [r[0]]
    for _ in range(R):seq.append(A@seq[-1]-seq[-1]@A)
    x = np.eye(2**n,dtype=np.int64)[:,witness]
    dest = witness
    coeff = 1
    for a in range(R,-1,-1):
        sites = np.where((d==a)&targets[:,witness])[0]
        coeff *= factorial(len(sites))
        for j in sites:
            x=seq[a]@x
            coeff *= amp[j,witness]
            dest += 1 << (n-1-j)
    assert coeff and x[dest]==coeff
    return int(k)

def signed():
    tally = {}
    for n in range(2,5):
        for co in product((-1,0,1),repeat=n*(n-1)//2):
            G = np.zeros((n,n),dtype=int)
            G[np.triu_indices(n,1)] = co
            G = G+G.T
            k = shell_witness(G)
            if k is None:continue
            tally[n,k]=tally.get((n,k),0)+1
            if np.all(G>=0):assert k==n
    print('Exact leading words on connected signed graphs, (n, witness length) and count:',sorted(tally.items()))
    G = np.array([[0,0,1,1],[0,0,1,-1],[1,1,0,0],[1,-1,0,0]])
    assert shell_witness(G)==3
    r,bit,N = cells(4)
    P = np.eye(16,dtype=int)[:,[4*(x//4)+2*(x%2)+(x%4)//2 for x in range(16)]]
    Q = P @ np.diag(1-2*bit[1])
    H = sum(G[i,j]*hop(r,i,j) for i in range(4) for j in range(i))
    assert np.array_equal(Q@H,H@Q) and np.array_equal(Q@r[0],r[0]@Q)
    assert Q[0,0]==1 and Q[-1,-1]==-1
    print('Frustrated diamond has exactly 3 possible consecutive loads, 4 sites')

if __name__=='__main__':
    geometry()
    comparison()
    signed()
