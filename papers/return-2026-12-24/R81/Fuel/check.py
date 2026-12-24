"""Finite two-way writer. Physical clock, bath, batteries, inputs and archive counted."""
from fractions import Fraction as F
from itertools import product
from math import comb, sqrt, pi
import numpy as np
from scipy.sparse import csr_matrix, bmat
from scipy.sparse.linalg import expm_multiply

if not __debug__:
    raise RuntimeError('Enable assertions')

def close(a,b):
    np.testing.assert_allclose(a,b,atol=2e-11,rtol=2e-11)

def capacity(N,j,m):
    g0=comb(N,j)
    live=g0
    p=F(1)
    reset=F(1)
    for k in range(1,N-j+1):
        g=comb(N,j+k)
        live=min(m*live,g)
        s=F(live,m**k*g0)
        assert s==min(F(1),F(g,m**k*g0)) and s<=p
        p=s
        reset*=min(F(1),F(N-j-k+1,m*(j+k)))
        assert reset<=s
        yield k,p,reset


def segmented(N,j,m,n,a):
    # Last independent mixing event is after i, or none at i=0.
    p=[F(1)]
    for k in range(1,n+1):
        val=F(0)
        for i in range(k):
            block=min(F(1),F(comb(N,j+k),m**(k-i)*comb(N,j+i)))
            branch=(1-a)**(k-i-1)*(a if i else 1)
            val+=p[i]*branch*block
        p.append(val)
    return p

def direct(N,j,m,n,a):
    # Propagate an unnormalized live bath population. No assumptions about a cut time.
    p=[F(1)]
    pop=[F(1,comb(N,j))]*comb(N,j)
    for k in range(1,n+1):
        size=comb(N,j+k)
        expanded=[v/m for v in pop for _ in range(m)]
        pop=(expanded+[F(0)]*size)[:size]
        p.append(sum(pop))
        pop=[(1-a)*v+a*p[-1]/size for v in pop]
    return p

def mixing():
    for N,j,m,n in [(6,1,2,4),(10,0,3,6),(11,1,2,8),(12,1,4,5)]:
        old=None
        for i in range(11):
            a=F(i,10)
            p=segmented(N,j,m,n,a)
            assert p==direct(N,j,m,n,a)
            if old is not None:
                assert all(x<=y for x,y in zip(p,old))
            old=p
    print('44 exact partial-mixing comparisons against direct shell probabilities.')
    for a in [F(0),F(1,20),F(1,10),F(1,2),F(1)]:
        p=segmented(128,1,16,14,a)
        print('Mix %.2f. Valid through word 14, %.10f'%(float(a),float(p[-1])))

def theory():
    tests=0
    for N in range(1,61):
        for j in range(N):
            for m in (2,3,4,16,192):
                tests+=len(list(capacity(N,j,m)))
    print(tests,'exact binomial cases passed prefix capacity and re-equilibration comparison.')
    print('N=128, j=1, 16 letters. Prefix, preserved bath, fully mixed in each new shell')
    for k,p,r in capacity(128,1,16):
        if k in (6,7,10,13,14,15,16):
            print('%2d  %.10f  %.10f'%(k,float(p),float(r)))
    # A stationary degenerate archive. The same local spectra can mask a global blank.
    for m in (2,3,16):
        x=np.eye(m)/m
        y=np.ones((m,m))/(m*m)
        close(x.sum(axis=0),y.sum(axis=0))
        close(x.sum(axis=1),y.sum(axis=1))
        for w,p in [(x,1),(y,1/m)]:
            z=np.zeros_like(w)
            for a,b in product(range(m),repeat=2):
                z[(a-b)%m,b]+=w[a,b]
            close(z[0].sum(),p)
    print('Matched local spectra. Two correlated 16-state cells reach 1, independent cells 1/16.')

def weights(N):
    out=[[] for _ in range(N+1)]
    for z in range(1<<N):
        out[z.bit_count()].append(z)
    return out

def build(N,j,m,n,reset):
    # Integer indexing only within the fixed total-energy shell j+n.
    bath=weights(N)
    pairs=[(b,w) for w in range(1<<n) for b in range(1<<N)
           if b.bit_count()+w.bit_count()==j+n]
    pidx={p:i for i,p in enumerate(pairs)}
    M=m**n
    D=M*M*len(pairs)
    levels=[comb(N,j)]
    def code(x,a,b,w):
        return (pidx[b,w]*M+a)*M+x
    def decode(i):
        q,x=divmod(int(i),M)
        i,a=divmod(q,M)
        return x,a,*pairs[i]
    def make(k):
        # k starts at 0. Every allowed local transposition is applied in both directions.
        h=m**k
        bit=1<<k
        L=levels[-1]
        Lnext=min(m*L,len(bath[j+k+1]))
        levels.append(Lnext)
        swap={}
        # Extend swaps to every available pair, even those unused without mixing.
        for t in range(min(m*len(bath[j+k]),len(bath[j+k+1]))):
            r,z=divmod(t,m)
            source=(bath[j+k][r],1,z)
            target=(bath[j+k+1][t],0,0)
            swap[source]=target
            swap[target]=source
        image=np.zeros(D,dtype=int)
        for i in range(D):
            x,a,b,w=decode(i)
            letter=(x//h)%m
            z=(a//h)%m
            high=(w>>k)&1
            local=(b,high,z)
            b1,high1,z1=swap.get(local,local)
            w1=w+(high1-high)*bit
            x1=x+((-z1)%m-letter)*h if reset else x
            a1=a+((z1+letter)%m-z)*h
            image[i]=code(x1,a1,b1,w1)
        assert np.array_equal(np.sort(image),np.arange(D))
        return image
    return code,decode,[make(k) for k in range(n)],bath[j]

def explicit(reset):
    N,j,m,n=6,1,2,3
    M=m**n
    code,decode,gates,bath=build(N,j,m,n,reset)
    D=len(gates[0])
    expected=list(capacity(N,j,m))[:n]
    mask_counts=[0]*n
    probes={}
    for b,a in product(bath,range(M)):
        # Test all source amplitudes simultaneously for each initial environmental eigenstate.
        v0=np.array([code(x,a,b,M-1) for x in range(M)])
        v=v0
        perfect=True
        for k,G in enumerate(gates,start=1):
            v=G[v]
            d=m**k
            data=[decode(i) for i in v]
            assert len({(p[2],p[3]) for p in data})==1
            valid=data[0][3]%d==0
            assert valid<=perfect
            perfect=valid
            if valid:
                mask_counts[k-1]+=1
                for x,(s,t,bb,ww) in enumerate(data):
                    assert s==(x-x%d if reset else x)
                    assert t%d==x%d and bb.bit_count()==j+k
                    assert t//d==a//d and ww//d==(M-1)//d
        probes[perfect]=v0
        for G in reversed(gates):
            v=np.argsort(G)[v]
        assert np.array_equal(v,v0)
    p=[F(t,len(bath)*M) for t in mask_counts]
    assert p==[r[1] for r in expected]
    print('Reset' if reset else 'Copy','permutations in dimension',D,'all prefixes',*(str(s) for s in p))
    return gates,probes

def autonomous(gates,probes):
    # Bare energy is constant on this shell and only changes a common phase.
    D=len(gates[0])
    n=len(gates)
    rows=[[None]*(n+1) for _ in range(n+1)]
    for k,G in enumerate(gates):
        V=csr_matrix((np.ones(D),(G,np.arange(D))),shape=(D,D))
        rows[k+1][k]=sqrt((k+1)*(n-k))*V
        rows[k][k+1]=rows[k+1][k].T
    H=bmat(rows,format='csr')
    assert (H-H.T).nnz==0 and set(probes)=={True,False}
    for success,indices in probes.items():
        start=np.zeros((n+1)*D,complex)
        coeff=np.exp(1j*np.arange(len(indices))**2)/sqrt(len(indices))
        start[indices]=coeff
        sol=expm_multiply(-1j*H,start,start=0,stop=pi,num=7,traceA=0)
        for t,a in zip(np.linspace(0,pi,7),sol):
            predicted=np.zeros((n+1,D),complex)
            v=indices
            for k in range(n+1):
                if k:
                    v=gates[k-1][v]
                predicted[k,v]=coeff*sqrt(comb(n,k))*(-1j*np.sin(t))**k*np.cos(t)**(n-k)
            close(a,predicted.ravel())
        close(sol[-1],(-1)**n*start)
    print('Clock dimension',H.shape[0],'including tape. Seven times, both success and failure paths, full return.')

if __name__=='__main__':
    theory()
    mixing()
    explicit(False)
    autonomous(*explicit(True))
