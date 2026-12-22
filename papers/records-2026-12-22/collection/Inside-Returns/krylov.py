"""One uniform random-site heat bath. Python 3.9+, NumPy integer arithmetic.
The Gram determinant is a modular lower certificate. A zero would be inconclusive.
"""
from math import isqrt
import numpy as np

if not __debug__:
    raise RuntimeError("Enable assertions")
p=1000003
assert all(p%j for j in range(2,isqrt(p)+1))
C=2993*pow(5000,-1,p)%p   # (a^2+b^2)(a^3+b^3), a=9/10, b=1/10


def arms(lengths):
    # Hub 0 and consecutive labels increasing along each successive arm.
    edges=[]
    h=0
    for k in lengths:
        edges+=[(0,h+1)]+[(j,j+1) for j in range(h+1,h+k)]
        h+=k
    return edges


def law(edges):
    n=1+max(max(e) for e in edges)
    assert n<=10 and (1<<n)*p*p < 2**63
    states=np.arange(2**n,dtype=np.int64)
    shifts=np.arange(n,dtype=np.int64)
    signs=2*((states[:,None]>>shifts)&1)-1
    weights=np.ones(len(states),dtype=np.int64)
    field=np.zeros_like(signs)
    for i,j in edges:
        field[:,i]+=signs[:,j]
        field[:,j]+=signs[:,i]
        weights=weights*np.where(signs[:,i]==signs[:,j],9,1)%p
    # pi(x) proportional to 9^(number of aligned edges).
    weights=weights*pow(int(weights.sum()),-1,p)%p
    change=field*signs
    # Probability of selecting site i and flipping its spin in a full redraw.
    table={h:pow(n*(1+pow(9,h,p)),-1,p) for h in range(-3,4)}
    rates=np.array([[table[int(h)] for h in row] for row in change],dtype=np.int64)
    dest=states[:,None]^(1<<shifts)
    pairs=weights[:,None]*rates%p
    assert np.array_equal(pairs,pairs[dest,shifts])

    def P(f):
        return (f+np.sum(rates*(f[dest]-f[:,None]),axis=1))%p
    return signs,weights,P


def det(H):
    # Fully reduced modular pivots. Products of residues fit signed int64.
    A=H.copy()
    d=1
    for j in range(len(A)):
        pivots=np.flatnonzero(A[j:,j])
        if not len(pivots):
            return 0
        k=j+pivots[0]
        if k!=j:
            A[[k,j]]=A[[j,k]]
            d=-d
        t=int(A[j,j])
        d=d*t%p
        col=A[j+1:,j]*pow(t,-1,p)%p
        A[j+1:,j+1:]=(A[j+1:,j+1:]-col[:,None]*A[j,j+1:])%p
    return d


def certify(name,edges,D,all_roots=False):
    S,pi,P=law(edges)
    n=S.shape[1]
    deg=max(sum(i in e for e in edges) for i in range(n))
    scheduled=n if deg<=2 else (1<<(n-1))-n%2
    assert D==(4 if name=='symmetric star' else scheduled)
    i=np.arange(D)
    add=i[:,None]+i
    diff=abs(i[:,None]-i)
    witnesses=[]
    for root in range(n if all_roots else 1):
        f=S[:,root].copy()
        c=pi*f%p
        h=[]
        for _ in range(2*D-1):
            h.append(c@f%p)
            f=P(f)
        gram=np.array(h)[add]
        witness=det(gram)
        assert witness
        witnesses.append(witness)
        if root:
            continue

        # Direct Chebyshev iteration with the six-bit common activation.
        def Q(f):
            return (f+C*(P(f)-f))%p
        t=S[:,root].copy()
        u=Q(t)
        amp=[]
        for _ in range(2*D):
            amp.append(c@t%p)
            t,u=u,(2*Q(u)-t)%p
        amp=np.array(amp)
        M=(amp[add]+amp[diff])*pow(2,-1,p)%p
        pulse=det(M)
        assert pulse==witness*pow(C,D*(D-1),p)*pow(2,(D-1)*(D-2),p)%p
        # Optional larger Gram of forward powers of the actual unitary.
        # For the largest n the analytic 2D bound in Krylov.md suffices.
        if D<=255:
            j=np.arange(2*D)
            toe=det(amp[abs(j[:,None]-j)])
            assert toe
        else:
            toe='-'
        print(f'{name:16s} {n:2d} {scheduled:5d} {D:4d} {2*D-2:5d} {witness:7d} {pulse:7d} {str(toe):>7s}')
    if all_roots:
        print('  det(H) for each root in order:',*witnesses)


if __name__=='__main__':
    print(f'Prime {p}, v=4/5. P full uniform redraw, Q=(1-C)I+C P, C=2993/5000.')
    print('Root 0. Scheduled bound, uniform rank D, last Hankel lag and three determinants.')
    print('graph             n sched    D   lag   H(P)   M(Q)  Toe(2D)')
    certify('endpoint path',arms((7,)),8)
    certify('symmetric star',arms((1,1,1)),4)
    certify('arms 1,2,4',arms((1,2,4)),128,True)
    certify('1,2,5 plus 1-4',arms((1,2,5))+[(1,4)],255,True)
    certify('arms 1,2,6',arms((1,2,6)),512)
    print('PASS: exact nonzero minors. Dash omits the largest optional Toeplitz check.')
