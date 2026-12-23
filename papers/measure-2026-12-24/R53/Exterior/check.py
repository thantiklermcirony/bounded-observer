"""Finite tests of the conserved-load reduction. Python 3 + NumPy, no input files."""
from fractions import Fraction as F
from itertools import product
from math import ceil, pi, sqrt
import numpy as np

if not __debug__:
    raise RuntimeError("Enable assertions")

omega=10**6
Y=10*pi*sqrt(5)/omega
short=.5/omega
rng=np.random.default_rng(5301)


def isometry(rows,cols):
    X=rng.normal(size=(rows,cols))+1j*rng.normal(size=(rows,cols))
    return np.linalg.qr(X)[0]


def adj(X):
    return X.conj().T


def adaptive():
    # Three probe levels, four exterior levels in three sectors.
    labels=(slice(0,1),slice(1,3),slice(3,4))
    def statistic(rho):
        t=rho.reshape(3,4,3,4)
        return [np.einsum('abcb->ac',t[:,sl,:,sl]) for sl in labels]
    v=isometry(12,1)
    state=v@adj(v)
    blocks=statistic(state)
    purity=np.trace(sum(blocks)@sum(blocks)).real
    assert purity<.99
    live=[(state,blocks)]
    worst=0.
    for _ in range(5):
        children=[]
        for rho,flags in live:
            # New operations at each node depend on the previous outcome path.
            composite=np.zeros_like(rho)
            probe=[]
            for sl in labels:
                d=sl.stop-sl.start
                V=isometry(3,3)
                W=np.zeros((4,4),complex)
                W[sl,sl]=isometry(d,d)
                composite+=np.kron(V,W)
                probe.append(V)
            evolved=composite@rho@adj(composite)
            for K in np.split(isometry(6,3),2):
                M=np.kron(K,np.eye(4))
                joint=M@evolved@adj(M)
                reduced=[K@U@X@adj(U)@adj(K) for X,U in zip(flags,probe)]
                worst=max(worst,max(np.max(abs(x-y)) for x,y in zip(statistic(joint),reduced)))
                children.append((joint,reduced))
        live=children
    assert len(live)==32 and worst<1e-13
    assert abs(sum(np.trace(sum(x)) for _,x in live)-1)<1e-12
    print(f"Entangled input purity of probe {purity:.6f}. 32 adaptive leaves, maximum block error {worst:.3e}.")
    # Equal probe and exterior marginals do not replace conditional states.
    I=np.eye(2)
    X=I[::-1]
    controlled=np.kron(I,np.diag([1.,0.]))+np.kron(X,np.diag([0.,1.]))
    outputs=[]
    for bits in ([1,0,0,1],[0,1,1,0]):
        rho=np.outer(bits,bits)/2
        assert np.allclose(np.einsum('abcb->ac',rho.reshape(2,2,2,2)),I/2)
        assert np.allclose(np.einsum('abad->bd',rho.reshape(2,2,2,2)),I/2)
        outputs.append(np.trace((controlled@rho@adj(controlled))[:2,:2]))
    assert outputs==[1.,0.]
    print("Same two marginals, different conditional states. Controlled-flip probabilities 1 and 0.")


def gaps(n,loads,y0,y1,order=8):
    # Rationalize differences of large square roots before integration.
    nodes,weights=np.polynomial.legendre.leggauss(order)
    a,b,c=(np.zeros_like(loads,dtype=float) for _ in range(3))
    for point,weight in zip(nodes,weights):
        x=np.exp(-((y1+y0)+(y1-y0)*point)/2)
        base=(1+x**3)**2 + (x**4/(2*n))*loads
        h0,h2,h4=np.sqrt(base),np.sqrt(base+x**4/n),np.sqrt(base+2*x**4/n)
        mult=2*omega*(y1-y0)*weight*x
        a+=mult/(h0+h2)
        b+=mult/(h2+h4)
        c+=mult/(2*h2)
    return a,b,c


def probe():
    n=3
    loads=np.arange(0,4*(n-1)+1,2)
    m=len(loads)
    p=np.stack([(1+np.sin(gaps(n,loads,i*short,(i+1)*short)[0]))/2 for i in range(m-1)])
    assert np.all(np.diff(p,axis=1)<0)
    laws=[]
    dual=[]
    for bits in product((0,1),repeat=m-1):
        law=np.prod(np.where(np.array(bits)[:,None],p,1-p),axis=0)
        laws.append(law)
        dual.append([np.prod([(bits[i]-p[i,k])/(p[i,j]-p[i,k])
                              for i,k in enumerate(q for q in range(m) if q!=j)]) for j in range(m)])
    laws=np.array(laws)
    dual=np.array(dual)
    err=np.max(abs(dual.T@laws-np.eye(m)))
    assert err<1e-6 and np.linalg.matrix_rank(laws)==m
    print(f"Five loads, four reset intervals. Dual identity error {err:.3e}, max score {abs(dual).max():.2e}.")


def distribution(n):
    # Independent exterior H = 2*Bin(2*(n-1),1/2). Use mode-relative weights.
    half=n-1
    cutoff=min(half,ceil(12*sqrt(half/2)))
    k=np.arange(1,cutoff+1)
    right=np.cumprod((half-k+1)/(half+k))
    weights=np.r_[right[::-1],1.,right]
    tail=0.
    if cutoff<half:
        ratio=(half-cutoff)/(half+cutoff+1)
        tail=2*right[-1]*ratio/(1-ratio)/sum(weights)
    assert tail<1e-27
    return 2*np.arange(half-cutoff,half+cutoff+1),weights/weights.sum()


def opposite(a,b):
    return abs(np.exp(1j*a)+np.exp(-1j*b)-2)**2/16


def witness(a,b):
    # The +1 outcome of the signed imaginary-coherence test, minus 1/2.
    return (np.sin(a)-np.sin(b))/4


def optimal_scalar():
    # Work in the three-dimensional cyclic subspace with the midpoint
    # scalar phase removed. The middle level is left unchanged.
    v=np.array([.5,1/sqrt(2),.5])
    launch=np.outer(v,v)
    flip=np.diag([-1,1,-1])
    def trace_distance(a,b):
        return .5*sum(abs(np.linalg.eigvalsh(a-b)))
    for d in (.01,.25,1.15,2.4):
        phase=np.diag([np.exp(1j*d),1,np.exp(1j*d)])
        a=(1+np.cos(d))/2
        best=a*launch+(1-a)*(flip@launch@flip)
        target=phase@launch@adj(phase)
        gap=abs(np.sin(d))/2
        assert abs(trace_distance(target,best)-gap)<1e-13
        for _ in range(16):
            # Arbitrary three-point distribution of comparison phases.
            mix=np.zeros((3,3),complex)
            for q,t in zip(rng.dirichlet(np.ones(3)),rng.uniform(-pi,pi,3)):
                U=np.diag([np.exp(1j*t),1,np.exp(-1j*t)])
                mix+=q*U@launch@adj(U)
            assert trace_distance(target,mix)>=gap-1e-13
            # Optimal mixture vs branch on an entangled input.
            U=np.kron(phase,np.eye(2))
            R=np.kron(flip,np.eye(2))
            v0=isometry(6,1)
            state=v0@adj(v0)
            assert trace_distance(U@state@adj(U),a*state+(1-a)*R@state@R)<=gap+1e-13
    print("Exact fixed-load scalar-mixture optimum replayed at four phase gaps.")


def run(n):
    loads,weights=distribution(n)
    pair=np.array([n-1,3*(n-1)])
    selected=np.r_[loads,pair]
    A,B,C=gaps(n,selected,0,Y)
    assert np.max(np.maximum(abs(A-C),abs(B-C)))<=2*omega*Y/(31*n)+1e-12
    assert abs(gaps(n,pair,0,Y,16)[0]-A[-2:]).max()<1e-11
    branch,local=opposite(A,B),opposite(C,C)
    H=gaps(n,np.array([2*(n-1)]),0,Y)[2]
    mean=opposite(H,H)[0]
    a,b,c=gaps(n,selected,0,short)
    assert np.min(witness(a,b))>.00375/n and np.all(witness(c,c)==0)
    assert np.max(a)<=1 and np.all(a>b)
    lb,lc=weights@branch[:-2],np.mean(branch[-2:])
    ab,ac=weights@local[:-2],np.mean(local[-2:])
    if n>=100000001:
        assert max(lb,ab,mean)<.000003 and min(lc,ac)>.965
    print(f"{n:10d}  {lb:.9g} {lc:.9g}   {ab:.9g} {ac:.9g}   {mean:.9g}   {n*min(witness(a,b)):.7g}")


if __name__=='__main__':
    # Uniform derivative bounds at large and short intervals.
    assert 10*F(22,7)*F(9,4) < 71
    assert (1+(1-F(71,10**6))**3)**3 > F(31,4)
    assert F(2*71,31*100000001)<F("4.59e-8")
    assert (1-F(1,2*omega))**5/(2*6*F(5,2))>F(".03")
    assert F(".03")/8==F(".00375")
    adaptive()
    probe()
    optimal_scalar()
    print("n          branch ind.    corr.        flagged ind.   corr.        mean both     n*min short excess (sampled)")
    for n in (1,3,101,10001,100000001):
        run(n)
