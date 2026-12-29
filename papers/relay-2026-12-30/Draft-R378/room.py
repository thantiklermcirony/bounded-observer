"""Finite checks for Room.md. Run in the same directory as quantum.py."""
from quantum import check, dag, reverse, Z2, choi, single, vec, np
from itertools import product
from math import log2, ceil
from fractions import Fraction as Q


def orbit(d):
    """An orthogonal unitary basis of complex symmetric matrices, d even."""
    w=np.exp(2j*np.pi/d)
    for a in range(d):
        yield np.diag([w**(a*j) for j in range(d)])
    l=d//2
    for t in range(d-1):
        edges=[(d-1,t)]+[((t-j)%(d-1),(t+j)%(d-1)) for j in range(1,l)]
        for a in range(l):
            u=np.zeros((d,d),complex)
            for j,(p,q) in enumerate(edges):
                u[p,q]=u[q,p]=w**(2*j*a)
            yield u


def skew(d):
    v=np.kron(np.eye(d//2),Z2)
    i=np.eye(d)
    mats=list(orbit(d))
    for x in mats:
        check(x,x.T)
        check(dag(x)@x,i)
    us=[i]+[v@x for x in mats]
    r=len(us)
    assert r==d*(d+1)//2+1
    rows=np.array([vec(x) for x in us])
    check(rows@dag(rows),d*np.eye(r))
    L=d*(d+2)//2
    target=(np.eye(d*d)+np.outer(vec(i),vec(i))+reverse(v))/(d+2)
    copies=us+[i]*(d//2-1)
    assert len(copies)==L
    check(sum(map(single,copies))/L,target)
    p=[Q(1,d+2)]+[Q(1,L)]*(r-1)
    assert sum(p)==1
    spec=np.linalg.eigvalsh(choi(target,d)/d)
    check(spec,np.array([0.]*(d*d-r)+sorted(map(float,p))))
    rate=-sum(float(x)*log2(x) for x in p)
    print("d=%d rank=%d uniform=%d four gaps mixed [%d,%d] pure=%d rate=%.7f mixed=%.7f"%
          (d,r,L,r*r,L*L,r**4,rate,rate/2))
    return copies


def reuse(L):
    # The final Fourier factor cancels from every pairwise inner product.
    inds=np.arange(L)
    F=np.exp(2j*np.pi*inds[:,None]*inds/L)/np.sqrt(L)
    check(dag(F)@F,np.eye(L))
    assert np.max(abs(abs(F)**2-1/L))<1.e-12
    if L>12:
        return
    P=[np.diag(x) for x in np.eye(L)]
    hist=np.array([vec(F@b@F@a) for a in P for b in P])
    check(hist@dag(hist)/L,np.eye(L*L)/(L*L))


def dephase(d):
    phases=[np.diag(np.exp(2j*np.pi*k*np.arange(d)/d)) for k in range(d)]
    c=sum(map(single,phases))/d
    check(c,np.diag(vec(np.eye(d))))
    check(np.sum(abs(choi(c,d)/d)**2),1/d)


def word_cost():
    # d=4, round probabilities of all 3-letter words onto a smaller grid.
    p=[Q(1,6)]+[Q(1,12)]*10
    words=[a*b*c for a,b,c in product(p,repeat=3)]
    L=1501
    counts=[int(L*x) for x in words]
    left=L-sum(counts)
    for j in sorted(range(len(words)),key=lambda j:words[j]*L-counts[j],reverse=True)[:left]:
        counts[j]+=1
    tv=sum(abs(Q(k,L)-x) for k,x in zip(counts,words))/2
    assert sum(counts)==L and tv<=Q(len(words),2*L)
    print("Example three-letter rounding, d=4, total variation",str(tv))
    for b in range(1,32):
        for n in range(1,501):
            M=ceil((n+b-1)/(2*b))
            assert (n+b-2)//b+1<=2*M
            for phase in range(b):
                assert (n+phase-1)//b+1<=2*M
    print("All 248000 clock phase and coverage checks passed.")


if __name__=="__main__":
    assert __debug__
    for d in (2,4,6,8,10):
        dephase(d)
        reuse(d)
        reuse(len(skew(d)))
    word_cost()
    print("Unitary bases, Choi spectra, mixtures, dephasing and Fourier checks passed.")
