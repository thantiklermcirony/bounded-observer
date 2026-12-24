"""One reused measuring head. Check local amplitudes, exact counts, two physical clocks."""
from math import comb,sqrt,pi
from fractions import Fraction as F
from pathlib import Path
import sys
import numpy as np
from scipy.sparse import diags
from scipy.sparse.linalg import expm_multiply
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'Baseline'))
from machine import words,gates,keys,dag,psi,tags,apparatus,tr
if not __debug__:
    raise RuntimeError('Enable assertions')

def close(x,y):
    np.testing.assert_allclose(x,y,atol=6e-11,rtol=6e-11)

N=1417
K=14
M=192
D=10*K

def head():
    # Start the actual R80 six modes and four degenerate registers in their launch state.
    ix=words.index((0,0,0,1,1,1))
    alpha=np.eye(20,dtype=complex)[:,ix]
    L=np.zeros((20,M),complex)
    L[:,0]=alpha
    s=L.ravel()
    G=list(gates())
    for U in G:s=U@s
    S=s.reshape(20,M)
    prob=np.sum(abs(S)**2,axis=0)
    assert len(G)==8 and min(prob)>0
    close(prob.sum(),1)
    Q=np.zeros((4,4,6,2))
    for (a,b),E in apparatus().items():
        sig=psi.T@E.T@psi.conj()
        for c,L in enumerate([L for j in (0,2) for L in tags(j)]):
            for j,f in enumerate([1,-1]):
                Q[keys.index(a),keys.index(b),c,j]=tr(sig@(np.eye(8)+f*L))/12
    close(Q.ravel(),prob)
    data=S/np.sqrt(prob)
    recovered=np.empty_like(S)
    for y in range(M):
        # Complex reflection, including phase to make every final amplitude positive.
        v=data[:,y]
        phase=(v[ix]/abs(v[ix])) if abs(v[ix])>1.e-14 else 1
        diff=v+phase*alpha
        U=-phase.conjugate()*(np.eye(20)-2*np.outer(diff,diff.conj())/np.vdot(diff,diff))
        close(U@v,alpha)
        close(dag(U)@U,np.eye(20))
        recovered[:,y]=U@S[:,y]
        close(dag(U)@recovered[:,y],S[:,y])
    close(recovered,np.outer(alpha,np.sqrt(prob)))
    # Inverse from a successful branch back through the eight gates.
    for U in reversed(G):s=U.getH()@s
    close(s.reshape(20,M),np.outer(alpha,np.eye(M)[0]))
    print('All 192 transcripts, conditional restoring unitaries and inverse gates passed.')
    print('Per-record probability range %.12f to %.12f. Entropy %.9f bits.'%
          (min(prob),max(prob),-np.dot(prob,np.log2(prob))))
    return prob

def bath(N,m,k):
    pop=N
    good=N
    mix=F(1)
    for i in range(1,k+1):
        capacity=comb(N,i+1)
        good=min(m*good,capacity)
        mix*=min(1,F(capacity,m*pop))
        pop=capacity
        assert F(good,N*m**i)==min(1,F(pop,N*m**i))
    return F(good,N*m**k),mix
def fuel():
    assert bath(N-1,M,K)[0]<1==bath(N,M,K)[0]
    print('Through 14 with 1416 bath cells %.12f. 1417 cells give certainty.'%float(bath(N-1,M,K)[0]))
    full,mixed=bath(N,M,K)
    more=bath(N,M,K+1)[0]
    print('Retained shell %.12f. Fully scrambled %.12f. Extend to 15 retained %.12f.'%
          (float(full),float(mixed),float(more)))
    # Exhaustive on the full alphabet for the digit extraction and inverse.
    for z in range(M):
        for x in range(M):
            a=(z+x)%M
            b=(x-a)%M
            assert (a+b)%M==x and (-b)%M==z
            if z==0: assert a==x and b==0
    # Check the bijection for extremal bath indices in the full apparatus.
    for i in range(1,K+1):
        g0=N*M**(i-1)
        for r in [0,1,g0//2,g0-1]:
            for z in range(M):
                t=M*r+z
                assert t<comb(N,i+1) and divmod(t,M)==(r,z)
    return mixed

def finite():
    def miss(n):
        return F(sum(comb(n,j)*3**(n-j) for j in range(D)),4**n)
    n=781
    assert miss(n)<F(1,10**6)<miss(n-1)
    print('Finite path. Worst misses for 780 and 781 gaps %.12g %.12g.'%(float(miss(n-1)),float(miss(n))))
    g=np.sqrt(np.arange(1,n+1)*np.arange(n,0,-1))/2
    A=-1j*diags([g,g],[-1,1],format='csr')
    initial=np.eye(1,n+1,0).ravel().astype(complex)
    states=expm_multiply(A,initial,start=0,stop=2*pi,num=13,traceA=0)
    for j,v in enumerate(states):
        p=np.sin(j*pi/12)**2
        target=[comb(n,k)*p**k*(1-p)**(n-k) for k in range(n+1)]
        close(abs(v)**2,target)
    close(abs(states[-1]),initial)
    return miss(n)

def radial():
    l=5
    v=30
    T=16384
    i=np.arange(D+1)
    f=(D-i)*(i+l+1)
    g=i*(D-i+l+1)
    off=np.sqrt(f[:-1]*g[1:])
    B=np.diag(l*(l+1)+f+g)-np.diag(off,1)-np.diag(off,-1)
    vals,A=np.linalg.eigh(B)
    close(vals,(i+l)*(i+l+1))
    close(A[::-1],A*(-1.)**i)
    phases=np.exp(-1j*pi*(1+np.sqrt(vals+.25)))
    close((A*phases)@A.T,phases[0]*np.eye(D+1)[::-1])
    center=F(2*v+1,2)
    assert B[0,0]==v*(v-1)
    edge=D*(1+l)*(D+l)
    close(B[0,1]**2,edge)
    var=center+F(edge)/((center-1)*(center-2))
    bound=var/T**2
    assert bound<F(1,10**6)
    print('Escape path. Width %d. Centered moment %s. Uniform late miss <= %.12g.'%(D,var,float(bound)))
    print('Initial RMS separation %.6f. Mean total energy %.9f.'%(
          T*sqrt(float(center)),18+float(center)*(1+1/T**2)/2))
    return bound

if __name__=='__main__':
    p=head()
    mixed=fuel()
    for fail in (finite(),radial()):
        assert (1-fail)>F(999999,10**6) and mixed<F(32,1000)
    print('14 full words. Both constructions exceed 0.999999 in their specified windows.')
    print('Large system evaluated by exact shell ranks, unitary factors and reduced clocks.')
