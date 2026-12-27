"""A new packet after 12 or 16 old ones. Local ring.py and effect.py required."""
from ring import Q, beat, sites, np, grid, norm2, adj as star
from effect import limbs, product, adj, hermitian, pair
from itertools import combinations
from math import sqrt
from fractions import Fraction as F

labels = [sites(w) for w in range(5)]
names = [sum(1 << j for j in occupied) for occupied in combinations(range(8),4)]
starts = {j:labels[4].index(names[j]) for j in (0,17,33,52)}
R = 10**15
assert R**2 == Q


def blocks(j,w):
    mask = 1 << (j%8)
    z = [i for i,x in enumerate(labels[w]) if not x & mask]
    f = [i for i,x in enumerate(labels[w]) if x & mask]
    g = [labels[w-1].index(labels[w][i]-mask) for i in f]
    return z,f,g


def backward(U,n):
    """Heisenberg occupation effect of packet n+1 on all weight-four inputs."""
    L = [limbs(u) for u in U]
    A = [np.zeros_like(v) for v in L]
    for w in range(1,5):
        _,f,_ = blocks(n,w)
        r = L[w][:,:,f,:].copy(order='C')
        A[w] = product(adj(r), r)
    for j in reversed(range(n)):
        for w in range(4,max(3-j,0),-1):
            z,f,g = blocks(j,w)
            C = np.zeros_like(A[w])
            for row,col,v in ((z,z,A[w]),(f,g,A[w-1])):
                C[:,:,*np.ix_(row,row)] = v[:,:,*np.ix_(col,col)]
            A[w] = product(adj(L[w]),product(C,L[w]))
    return hermitian(A[4])


def approx(U):
    a,b = U
    return (a.astype(float)+1j*b.astype(float))/float(Q)


def mm(x,y):
    """Exact product on the 10^-15 grid. Result is on the 10^-30 grid."""
    assert all((v%R==0).all() for v in (*x,*y))
    return pair(product(limbs(x),limbs(y)))


def residual(x,y):
    return int(norm2((x[0]-y[0],x[1]-y[1])).sum())


def check_effect(A,n):
    """Prove a strict upper for all occupations by a positive factor."""
    u = {12:19309,16:11800}[n]
    C = u*(Q//100000)*np.eye(70,dtype=object)-A[0],-A[1]
    L = grid(np.linalg.cholesky(approx(C)))
    assert residual(C, mm(L,star(L))) * 10**20 < Q**2
    cap = F(u,100000)+F(1,10**9)
    assert cap < F(1,5)
    assert cap*(1-cap) < ({12:F('.894724'),16:F('.822609')}[n]-F(1,2))**2
    print('packet',n+1,'all occupation probabilities below',float(cap))


def joint(U,start):
    """Reduce the old light at each step. Keep the new site and residual body."""
    L = [limbs(u) for u in U]
    A = [np.zeros_like(np.stack(u)) for u in U]
    A[4][0,start,start] = Q
    for j in range(17):
        A = [np.stack(pair(product(product(u,limbs(a)),adj(u)))) for u,a in zip(L,A)]
        if j in (12,16):
            bit = 1<<(j%8)
            def slot(x):
                return 128*bool(x&bit)+(x&(bit-1))+(x//(2*bit))*bit
            M = np.zeros((2,256,256),dtype=object)
            for w in range(5):
                rows = [slot(x) for x in labels[w]]
                M[:,*np.ix_(rows,rows)] = A[w]
            yield j,M
        for w in range(1,5):
            _,f,g = blocks(j,w)
            A[w-1][:,*np.ix_(g,g)] += A[w][:,*np.ix_(f,f)]
            A[w][:,f,:], A[w][:,:,f] = 0,0


def term(n):
    """Within 2^-41 of -(n/R) log2(n/R), using integer repeated squaring."""
    n = int(n)
    assert 0 <= n <= R
    if not n:
        return F(0)
    z = n*R
    k = 0
    while z < Q:
        z *= 2
        k += 1
    frac = 0
    for _ in range(42):
        b = int(z*z >= 2*Q*Q)
        z = z*z//((1<<b)*Q)
        frac = 2*frac+b
        assert Q <= z < 2*Q
    return F(n,R)*(k-F(frac,2**42))


def entropy(A):
    """Check every sector spectrum by a near-unitary eigenbasis."""
    ans = F(0)
    for w in range(5):
        ix = np.array([i for i in range(A.shape[1]) if i.bit_count()==w])
        M = A[:,*np.ix_(ix,ix)]
        H = approx(M)
        d,Z = np.linalg.eigh((H+H.conj().T)/2)
        v = np.rint(d.clip(0,1)*R).astype(np.int64).astype(object)
        G = grid(Z)
        eye = Q*np.eye(len(ix),dtype=object)
        assert residual(mm(star(G),G),(eye,eye*0))*10**24 < Q**2
        check = pair(product(limbs(M),limbs(G)))
        assert residual(check,np.stack(G)//R*v)*10**24 < Q**2
        ans += sum(map(term,v))
    return ans


def information(M,pnum):
    """Combined absolute entropy error below 1e-7 per register."""
    x = min(R,max(0,pnum//R))
    h = term(x)+term(R-x)
    num = entropy(M)-entropy(M[:,:128,:128]+M[:,128:,128:])
    e = F(1,10**7)
    assert num>2*e and h>e
    return F(1,2)+(num-2*e)/(2*(h+e)),F(1,2)+(num+2*e)/(2*(h-e))


def root(M):
    d,Z = np.linalg.eigh(M)
    return (Z*np.sqrt(d.clip(min=0)))@Z.conj().T


def optimize(A,B):
    """Numerical proposals only. A,B are the two weighted blocks of T."""
    S = np.eye(128)/128
    for j in range(100):
        Y = A@S@A.conj().T+B@S@B.conj().T
        d,V = np.linalg.eigh(Y)
        assert d.min() > 0
        W = (V*d**(-.5))@V.conj().T
        G = A.conj().T@W@A+B.conj().T@W@B
        f = np.sqrt(d).sum()
        low,high = f*f,f*np.linalg.eigvalsh(G)[-1]
        if high-low < 1e-6 or j == 99:
            break
        S = G@S@G.conj().T
        S = .99999999*S/S.trace() + .00000001*np.eye(128)/128
    return root(S),root(Y)*np.linalg.eigvalsh(G)[-1]


def certificate(Mint,pnum,tau):
    """Validate a near optimal isometric decoder and a matching dual bound."""
    M = approx(Mint)
    M = (M+M.conj().T)/2
    # Factor the weighted state in each total excitation sector w.
    gamma = np.array([int(round(R*sqrt(1-tau))),int(round(R*sqrt(tau)))],dtype=object)
    assert Q//25 < pnum < 24*Q//25 and min(gamma)>0
    assert max(abs(gamma**2-np.array([Q-pnum,pnum],dtype=object))) * 10**13 < Q
    cols = [np.array([x for x in range(128) if x.bit_count()==w],int) for w in range(5)]
    cols.append(np.empty(0,int))  # cols[-1]
    rows, pieces = [], []
    r = err = 0
    for w in range(5):
        ix = np.r_[cols[w],128+cols[w-1]]
        H = M[np.ix_(ix,ix)]
        d,V = np.linalg.eigh(H)
        X = np.sqrt(d[d>1e-14])[:,None]*V[:,d>1e-14].conj().T
        alpha = gamma[ix//128]
        T = X*(alpha.astype(float)/R)
        rows.append(np.arange(r,r+len(T)))
        r += len(T)
        pieces.append((ix,T))
        G = grid(T)
        err += residual(np.stack(mm(star(G),G))*Q,
                        Mint[:,*np.ix_(ix,ix)]*np.outer(alpha,alpha))
    assert err*10**25 < Q**4 and r<=163
    T = np.zeros((r,256),complex)
    for row,(ix,v) in zip(rows,pieces):
        T[np.ix_(row,ix)] = v
    S,B = optimize(T[:,:128],T[:,128:])
    D = np.zeros_like(T)
    for w,row in enumerate(rows):
        # Polar row isometry on this sector, with columns (b, c).
        ix = pieces[w][0]
        S0 = S[np.ix_(cols[w],cols[w])]
        S1 = S[np.ix_(cols[w-1],cols[w-1])]
        W = np.zeros((len(ix),len(ix)),complex)
        W[:len(S0),:len(S0)] = S0
        if len(S1):
            W[len(S0):,len(S0):] = S1
        L,_,Vh = np.linalg.svd(T[np.ix_(row,ix)]@W,full_matrices=False)
        D[np.ix_(row,ix)] = L@Vh
        G = grid(D[np.ix_(row,ix)])
        eye = np.eye(len(row),dtype=object)*Q
        assert residual(mm(G,star(G)),(eye,0*eye))*10**22 < Q**2
    # Stack decoder and state instead by residual body weight.
    B = (B+B.conj().T)/2
    Br,Bi = grid(B)
    assert np.array_equal(Br,Br.T) and np.array_equal(Bi,-Bi.T)
    total = 0
    for w in range(5):
        x = rows[w]
        y = rows[w+1] if w<4 else np.empty(0,int)
        def stack(F):
            return np.vstack([F[np.ix_(x,cols[w])],F[np.ix_(y,128+cols[w])]])
        t = stack(T)
        tg = grid(t)
        s = mm(star(tg),grid(stack(D)))
        total += int(norm2(s).sum())
        # Block diagonal dual (B_w,B_{w+1}) minus t t*.
        cap = np.zeros((2,len(x)+len(y),len(x)+len(y)),dtype=object)
        for j,J in enumerate((Br,Bi)):
            cap[j,:len(x),:len(x)] = J[np.ix_(x,x)]
            cap[j,len(x):,len(x):] = J[np.ix_(y,y)]
        rem = cap-np.stack(mm(tg,star(tg)))
        L = grid(root(approx(rem)))
        assert residual(rem,mm(L,star(L)))*10**18 < Q**2
    # The b=1 copy of row sector zero has no corresponding body weight.
    assert Br[0,0] >= 0 and len(rows[0]) == 1
    low = F(total,Q**2)/(1+F(1,10**11))-F(1,10**5)
    high = F(int(Br.trace()),Q)+F(r,10**9)+F(1,10**5)
    assert 0 < high-low < F(1,10000)
    return low,high


def interval(bounds):
    l,h = bounds
    return '[%.5f,%.5f]'%((l*10**5//1)/10**5, -((-h)*10**5//1)/10**5)


def main():
    V = [beat(w) for w in range(5)]
    A = {}
    for n in (12,16):
        A[n] = backward(V,n)
        check_effect(A[n],n)
    avg = {n:[] for n in A}
    print('old start occupation  MI-share interval  Bell interval     own interval')
    for name,start in starts.items():
        for n,Mint in joint(V,start):
            pnum = int(A[n][0][start,start])
            p = pnum/Q
            assert F('.054')+F(1,10**18) < F(pnum,Q) < F('.101')-F(1,10**18)
            assert F('.054')**2 + F('.946')**2 < F('.898')
            share = information(Mint,pnum)
            bell = certificate(Mint,Q//2,.5)
            own = certificate(Mint,pnum,p)
            assert own[0] > F(9,10) > bell[1]
            avg[n].append((p,*share,*bell,*own))
            print('%3d %5d  %.7f'%(n,name,p),interval(share),interval(bell),interval(own),flush=True)
    for n in avg:
        p,a,b,l,h,x,y = [sum(col)/4 for col in zip(*avg[n])]
        print('%3d  mean  %.7f'%(n,p),interval((a,b)),interval((l,h)),interval((x,y)))


if __name__ == '__main__':
    main()
