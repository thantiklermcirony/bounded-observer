"""Static fanout with the earliest allowed cross moment. No external controls."""
from math import ceil, factorial, sqrt, pi
import numpy as np
from scipy.sparse import csr_matrix, eye, kron, block_diag, diags
from scipy.sparse.linalg import expm_multiply

def test(m,k):
    # Register i is bit i, least significant first. Bit zero starts as the source.
    L=m-1
    d=2**m
    q=ceil(m/k)
    basis=np.arange(d)
    # Collapse each consecutive k-block, then take differences of its representatives.
    reps=list(range(0,m,k))
    gates=[(j,i) for j in reps for i in range(j+1,min(j+k,m))]
    gates+=list(reversed(list(zip(reps,reps[1:]))))
    assert len(gates)==L
    shifts=[((1<<min(k,m-j))-1)<<j for j in reps]
    def perm(p):return csr_matrix((np.ones(d),(p,basis)),shape=(d,d))
    free=sum(perm(basis^s) for s in shifts)
    p=basis.copy()
    maps=[p.copy()]
    for i,j in gates:
        p=p^(((p>>i)&1)<<j)
        maps.append(p.copy())
    assert maps[-1][0]==0 and maps[-1][-1]==1
    # Every within-clock summand remains a flip of at most k register bits.
    peak=0
    for p in maps:
        for a in shifts:
            delta=p^p[basis^a]
            assert np.all(delta==delta[0])
            peak=max(peak,int(delta[0]).bit_count())
    assert peak<=k
    maps=maps[::-1]
    for j,(a,b) in enumerate(gates[::-1]):
        u=maps[j]
        assert np.array_equal(maps[j+1],u^(((u>>a)&1)<<b))
    F=block_diag([perm(p) for p in maps],format='csr')
    hops=[sqrt((j+1)*(L-j))/2 for j in range(L)]
    clock=diags([hops,hops],[-1,1],shape=(m,m))
    H=F@(kron(clock,eye(d))+kron(eye(m),free))@F.T
    assert (H-H.T).nnz==0
    inp=np.zeros((m*d,2),complex)
    inp[0,0]=inp[1,1]=1
    out=np.zeros_like(inp)
    out[L*d,0]=out[-1,1]=1
    phase=(-1)**q*(-1j)**L
    for x in (inp,out):
        v=x[:,1]
        for n in range(q+1):
            val=np.vdot(x[:,0],v)
            assert abs(val-(0 if n<q else factorial(q)))<1e-9
            v=H@v
        t=.71
        z=np.vdot(x[:,0],expm_multiply(-1j*t*H,x[:,1]))
        expected=(-1j*np.sin(t))**q*np.cos(t/2)**L
        assert abs(z-expected)<1e-10
    for u in (.28,.97):
        t=pi*u
        v=expm_multiply(-1j*t*H,inp[:,0])
        assert abs(abs(np.vdot(out[:,0],v))**2-np.sin(t/2)**(2*L)*np.cos(t)**(2*q))<1e-10
    result=expm_multiply(-1j*pi*H,inp)
    err=np.linalg.norm(result-phase*out)
    assert err<1e-10
    # Both columns have the same phase. The map copies a basis label, not an unknown qubit.
    for b in (0,1):
        probs=abs(result[:,b].reshape(m,d))**2
        for i in range(m):
            assert abs(probs[:,((basis>>i)&1)==b].sum()-1)<1e-10
    print(f"{m:2d} {k:2d}  {m*d:5d}      {peak:d}            {q:d}           {factorial(q):2d}      {abs(z):.7f}")

print("m  k    dim   max readers   first power  moment   |return at 0.71|")
for m in range(2,10):
    for k in sorted({2,min(m,3),m}): test(m,k)
print("One static Hermitian matrix per row. All records correct at pi, common phase.")
print("Exact integer masks for each term. Moments checked to 1e-9, evolution to 1e-10.")

def single(m):
    """k=1 with uncounted memory behind the clock, using exact flip masks."""
    L=2*m
    n=2**(2*m)
    b=np.arange(n)
    def swap(i,j):
        c=((b>>i)^(b>>j))&1
        return b^(c<<i)^(c<<j)
    ops=[swap(i,m+i) for i in range(m)]
    ops += [b^(((b>>m)&1)<<(m+i)) for i in range(1,m)]
    ops += [swap(0,m)]
    p=b.copy()
    masks=[]
    for o in ops:
        # Each gate accesses only the indicated reader or no reader at all.
        p=o[p]
        for i in range(m):
            v=p^p[b^(1<<i)]
            assert np.all(v==v[0]) and int(v[0]%(1<<m)).bit_count()<=1
        masks.append(p.copy())
    assert p[0]==0 and p[(1<<m)-1]==1
    if m<=4:
        d=(L+1)*n
        def P(q):return csr_matrix((np.ones(n),(q,b)),shape=(n,n))
        G=block_diag([P(q) for q in masks[::-1]]+[eye(n)],format='csr')
        h=[sqrt((j+1)*(L-j))/2 for j in range(L)]
        H=G@(kron(diags([h,h],[-1,1]),eye(n))+kron(eye(L+1),sum(P(b^(1<<i)) for i in range(m))))@G.T
        inp=np.eye(d,2)
        target=np.zeros_like(inp)
        target[n*L,0]=target[n*L+(1<<m)-1,1]=1
        result=expm_multiply(-1j*pi*H,inp)
        assert np.linalg.norm(result-(-1)**m*(-1j)**L*target)<1e-10
        v=inp[:,1]
        for i in range(m+1):
            assert abs(v[0]-(0 if i<m else factorial(m)))<1e-9
            v=H@v
        print(f"k=1, m={m}. Dimension {d}, static transfer and first power {m} checked.")

for m in range(2,7):single(m)
print("One-reader terms with extra memory. Exact mask checks for m=2 through 6.")
