"""Independent tests of the source commutant, grouping and conditioning."""
from itertools import combinations
from math import comb, log2
import numpy as np

def swaps(m):
    n=2*m
    basis=[sum(1<<i for i in ids) for ids in combinations(range(n),m)]
    d=len(basis)
    ix={x:i for i,x in enumerate(basis)}
    S=np.zeros((n-1,d,d))
    F=np.zeros((d,d))
    for i,x in enumerate(basis):
        F[ix[x^((1<<n)-1)],i]=1
        for j in range(n-1):
            if ((x>>j)&3) in (1,2):
                S[j,ix[x^(3<<j)],i]=1
    return S,F

def comm(A,B):
    return A@B-B@A

for m in [2,3]:
    S,F=swaps(m)
    d=len(F)
    I=np.eye(d)
    assert np.array_equal(F@F,I) and np.trace(F)==0
    for j,X in enumerate(S):
        for k,Y in enumerate(S):
            if abs(k-j)==1:
                assert np.array_equal(comm(X,comm(X,Y)),Y)
        assert np.array_equal(F@X,X@F)
    G=sum(np.kron(X,I)-np.kron(I,X.T) for X in S)
    G2=sum((np.kron(X,I)-np.kron(I,X.T))@(np.kron(X,I)-np.kron(I,X.T)) for X in S)
    vals=np.linalg.eigvalsh(G2)
    assert np.max(np.abs(vals[:2]))<1e-11 and vals[2]>0.01
    P=(I+F)/2
    assert np.linalg.matrix_rank(P)==d//2 and np.all(np.diag(P)==0.5)
    # Global neutrality does not imply any individual generators match.
    A=sum(S)
    assert not np.any(G@A.ravel()) and np.linalg.norm(G2@A.ravel())>0
    # A diagonal mixture of perfectly matched labels has nonzero variance.
    var=2*np.trace(S[0]@S[0])/d
    assert var>1
    print("m=%d D=%d kernel=2 compressed rank=%d dephased variance=%.8f"%(m,d,d//2,var))

# On the one-particle chain remove square roots by a diagonal similarity.
# The two entries of the jth swap are now 1 and j*(2*m-j).
# Each entry is an integer. Products fit int64 by the bounds below.
def bracket(M,N):
    def prod(P,Q):
        r=np.zeros_like(P)
        i,j=np.nonzero(P)
        if len(i)!=len(set(i)):return P@Q
        r[i]=P[i,j,None]*Q[j]
        return r
    return prod(M,N)-prod(N,M)
for m in [18,32,64,96]:
    n=2*m
    buckets=np.zeros((64,n,n),dtype=np.int64)
    for j in range(1,n):
        buckets[j%64,j-1,j]=1
        buckets[j%64,j,j-1]=j*(n-j)
    assert 8*n*n*(m**2)**3<2**63
    seen=set()
    for s,M in enumerate(buckets):
        A=buckets[(s-1)%64]
        B=buckets[(s+1)%64]
        left=bracket(A,bracket(A,M))
        right=bracket(B,bracket(B,M))
        expected=np.zeros_like(M)
        local=set()
        for j in range(1,n):
            if j%64!=s:continue
            v=4*(j-m)
            assert v not in local
            local.add(v)
            seen.add(j)
            expected[j-1,j]=v
            expected[j,j-1]=v*j*(n-j)
        assert np.array_equal(left-right,expected)
    assert seen==set(range(1,n))
    D=comb(n,m)
    weights=[comb(m,k)**2 for k in range(m+1)]
    assert sum(weights)==D
    fail=sum(weights[:18])
    assert D%2==0
    print("m=%d grouped terms isolated=%d D=%d reference bits>=%.6f unready=%.10g"%(m,n-1,D,log2(D)-1,fail/D))
    if m==18:assert D-fail==1
    if m==96:
        assert 2**186 < D//2 < 2**187
        assert fail*10**22 < 282*D
        assert fail*10**22 > 281*D
        # Norm of projecting a normalized coherent history to the ready part.
        assert 2*fail*10**18 < D
        print("m=96 reference needs at least 187 qubits of Hilbert capacity.")
print("Passing the total source alone admits extra solutions. Dephasing the pair fails local sharpness.")

# Certify filter separation on the folded transfer weights by direct replay.
from math import sin, cos, pi, sqrt
w=[sqrt(j*(192-j))/96 for j in range(193)]
assert min(w[1:-1])>1/7
tests=0
for j in range(1,192):
    for k in range(1,192):
        if j==k or (j-k)%64:continue
        u,v=max([(w[j+s],w[k+s]) for s in (-1,1)],key=lambda p:abs(p[0]-p[1]))
        assert abs(u-v)>=1/144-1e-14
        z=abs(u-v)/(u+v)
        p=1 if z>=0.5 else 2*round((1/z-1)/2)+1
        t=p*pi/(u+v)
        assert 0<t<680 and abs(cos(t*u)-cos(t*v))>1
        tests+=1
D=comb(192,96)
assert 993*D>2000*2**186
assert (4*191+3*192*191//2)*228536//2<7000000000
print("Filtering:",tests,"ordered collisions. A relative rms defect <=1e-12 still requires 187 qubits.")
