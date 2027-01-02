"""R582. Exact finite-passivity budgets and independent mirror-chain checks."""
from itertools import combinations
from collections import Counter
from math import sqrt,pi
import numpy as np

def params(n,m):
    r,s=divmod(n,2)
    return r,s,r*(r+s),2*m-1,m if s else 1

def split(t,L):
    q,p=divmod(t,L)
    return [q]*(L-p)+[q+1]*p

def design(n,m):
    """Use doubled energy units throughout. Widths w are in ordinary units."""
    r,s,M,L,d=params(n,m)
    h=lambda k:k*(k+s)
    A=[0]*(r+1)
    for k in range(d+1,r+1):
        A[k]=sum(2*h(j)+A[j] for j in split(k-d,L))
    B=n*m*M-M-A[r]
    w=[j*(n-j) for j in range(n+1)]
    centers=[]
    for j in range(n+1):
        x=2*j-n
        k=abs(x)//2
        F=(1 if x>=0 else -1)*(h(k)+A[k])
        centers.append(B+m*M*x-F)
    assert centers[0]==0 and centers[n]==2*B
    assert all(centers[j]+centers[n-j]==2*B for j in range(n+1))
    return B,w,centers,A

def check_passive(w,c,m):
    """Compute band envelopes at every total by exact discrete convolution."""
    hi=lo=[0]
    for _ in range(m):
        nxtmax=[None]*(len(hi)+len(w)-1)
        nxtmin=[None]*len(nxtmax)
        for j,z in enumerate(w):
            for k,v in enumerate(hi):
                a=v+c[j]+z
                b=lo[k]+c[j]-z
                if nxtmax[j+k] is None or nxtmax[j+k]<a:nxtmax[j+k]=a
                if nxtmin[j+k] is None or nxtmin[j+k]>b:nxtmin[j+k]=b
        hi,lo=nxtmax,nxtmin
    return min(l-h for l,h in zip(lo[1:],hi[:-1]))

def dual_certificate(n,m,w):
    """Sum literal comparisons to bound the bandwidth for arbitrary centers.
    A row lists its 2m sectors in a comparison. Entries after m are reflected.
    """
    r,s,M,L,d=params(n,m)
    rows=[]
    def visit(k):
        if k>=d:
            parts=split(k-d,L)
            rows.append([r+s+k]+[r-j for j in parts])
            for j in parts:
                if j:visit(j)
        else:
            assert s==1
            rows.append([r+1+k]+[r+1]*(m-k)+[r]*(m-1+k))
    visit(r)
    visit(r)
    while len(rows)<n:
        assert s==1
        rows.append([r+1]*(m+1)+[r]*(m-1))
    assert len(rows)==n
    # Add each comparison and its reflection to avoid assuming symmetric centers.
    net=Counter();cost=0
    for row in rows:
        assert len(row)==2*m and sum(row)==n*m+1
        for flip in (False,True):
            v=row[::-1] if flip else row
            a=v[:m];b=[n-j for j in v[m:]]
            assert sum(a)==sum(b)+1
            net.update(a);net.subtract(b)
            cost+=sum(w[j] for j in a+b)
    assert net[n]==2 and net[0]==-2 and all(net[j]==0 for j in range(1,n))
    assert cost%4==0
    return cost//4

def matrix_test(n,m):
    B,w,c,_=design(n,m)
    for j in range(n+1):
        basis=[sum(1<<i for i in a) for a in combinations(range(n),j)]
        ix={b:i for i,b in enumerate(basis)}
        d=len(ix)
        H=np.eye(d)*c[j]/2
        for a,b in enumerate(basis):
            for k in range(1,n):
                if (b>>(k-1))&3 in (1,2):
                    H[ix[b^(3<<(k-1))],a]=sqrt(k*(n-k))/2
        assert np.array_equal(H,H.T)
        z,U=np.linalg.eigh(H)
        assert abs(z[0]-(c[j]-w[j])/2)<1e-10
        assert abs(z[-1]-(c[j]+w[j])/2)<1e-10
        O=(U*np.exp(-1j*pi*z))@U.T
        phase=np.exp(-1j*pi*(c[j]+w[j])/2)
        target=np.zeros_like(O)
        for a,b in enumerate(basis):
            rev=int(format(b,'0%db'%n)[::-1],2)
            target[ix[rev],a]=phase
        assert np.linalg.norm(O-target)<1e-9
        # Spectral measure of the packed initial string at equality.
        counts=np.zeros(w[j]+1)
        for i,t in enumerate(z):
            counts[int(round(t-z[0]))]+=U[0,i]**2
        pascal=np.array([1.])
        for _ in range(w[j]):
            pascal=np.convolve(pascal,[.5,.5])
        assert max(abs(counts-pascal))<1e-10
    return 2**n

def main():
    print("Minimum T times bandwidth in units of pi")
    print(" n    m=1   m=2   m=3   m=4   m=8")
    tests=0
    for n in range(2,31):
        out={}
        for m in range(1,13):
            B,w,c,A=design(n,m)
            assert check_passive(w,c,m)==0
            assert check_passive(w,c,m+1)<0
            assert dual_certificate(n,m,w)==B
            r,s,M,L,d=params(n,m)
            assert B>=sum(w)+n*(m-1)*M
            assert B<=n*(2*m*M-1+s)/2
            if m==1:assert B==sum(w)
            if r<=d+L:assert A[r]==2*(1+s)*max(0,r-d)
            out[m]=B;tests+=1
        if n<=12:
            print('%2d'%n,*['%5d'%out[m] for m in (1,2,3,4,8)])
    print("Exact upper constructions, matching lower comparisons and next-copy failures:",tests)
    for n,m in [(5,2),(10,2),(10,3)]:
        B,w,c,A=design(n,m)
        print('n=%d m=%d simple=%d optimal=%d twice centers'%(n,m,sum(w)+n*(m-1)*max(w),B),c)
    total=sum(matrix_test(n,m) for n in range(2,10) for m in (1,2,4))
    print('Direct matrix tests, n=2..9 m=1,2,4. Mirror columns checked:',total)
    print('All tested sector endpoints, mirror phases and packed-string binomial measures matched')
if __name__=='__main__':main()
