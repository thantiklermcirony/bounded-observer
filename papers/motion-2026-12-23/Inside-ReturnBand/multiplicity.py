"""R38. The weaker return test at any fixed order. The copy count enters only
through the register size, the phase labels and the fractional residuals.
Exact integer and rational checks, then numerical checks of matrix identities."""
from fractions import Fraction as Q
from math import ceil, comb, factorial, gcd, lcm, log, pi, prod, sqrt
from itertools import product
import numpy as np
from blind import choose

def fractions(q):
    return sum((Q(1,j) for j in range(1,q+1)),Q())

def row(h,x):
    return [choose(h+x,j)*choose(h-x,h-j)/comb(2*h,h) for j in range(h+1)]

def tables(n,d):
    if d==1:
        yield (n,)
    else:
        for i in range(n+1):
            for tail in tables(n-i,d-1):
                yield (i,)+tail

def ratio(c,turns):
    N=sum(c)
    u=[N*a for a in turns]
    r=[Q(k,N) for k in c]
    ints=[int(v) for v in u]
    a0=sum(x*t for x,t in zip(r,ints))%1
    beta=[Q(1)]+[v-j for v,j in zip(u,ints)]
    assert turns[0]==0
    return [a0]+r[1:],[beta[0]]+beta[2:]

def size(c):
    return factorial(sum(c))//prod(factorial(v) for v in c)

def split(r,d):
    # Pair consecutive residues with their reflections about the midpoint.
    assert d%r.denominator==0
    q=r.denominator
    I=np.eye(d)
    j=np.arange(d)
    u=(-j*r.numerator%q)
    t=(u-(q-1)/2)/q
    v=np.roll(t,-1)
    z=float(r)-t+v
    assert np.max(np.abs(z-np.rint(z)))<2e-15 and min(z)>-1e-12 and max(z)<1+1e-12
    def pair(t):
        P=np.zeros((d,d));R=P.copy()
        for a in np.unique(t):
            if a>0:
                ix=np.where(t==a)[0];iy=np.where(t==-a)[0]
                for H,sign in [(P,1),(R,-1)]:
                    H[ix,ix]=(1+a)/2;H[iy,iy]=(1-a)/2
                    H[ix,iy]=H[iy,ix]=sign*sqrt(1-a*a)/2
            if a==0:
                iz=np.where(t==0)[0]
                P[iz,iz]=1
        return [P,R]
    terms=pair(t)+pair(-v)+[np.diag(np.rint(z))]
    for A in terms:
        assert np.linalg.norm(A@A-A)<1e-12
    assert np.linalg.norm(sum(terms)-(2+float(r))*I)<1e-12
    return terms

def convolve(X,Y):
    C=np.zeros((len(X)+len(Y)-1,*X[0].shape))
    for k,B in enumerate(Y):
        C[k:k+len(X)]+=X@B
    return C

def amplitude(vals,s):
    return np.exp(-2j*pi*np.arange(len(vals))*s)@np.array(vals).reshape(len(vals),-1)

def stages(h):
    seq=[1.]
    for j in range(1,h):
        a=1/(2-2**(1/(2*j+1)))
        seq=[s*t for s in (a,1-2*a,a) for t in seq]
    assert seq==seq[::-1] and abs(sum(seq)-1)<1e-12
    return seq

def jets(projections,h,coeffs):
    # Formal Taylor terms of the exponential part alone, before unit rescaling.
    d=len(projections[0][0]);I=np.eye(d)
    J=np.zeros((2*h+1,d,d));J[0]=I
    mu=-sum(P[0]*P[1]/2 for P in projections).trace()*2/d
    for s in coeffs:
        for P,b in projections+projections[::-1]:
            B=[I]+[P*((-s*b/2)**k/factorial(k)) for k in range(1,2*h+1)]
            J=convolve(J,B)[:2*h+1]
    return [np.linalg.norm(J[k]-I*mu**k/factorial(k)) for k in range(2*h+1)]

def matrix_case(c,turns,h,L=None):
    r,beta=ratio(c,turns)
    D=len(beta)
    seq=stages(h)
    if L is None:L=ceil(16*D*float(fractions(h))*sum(map(abs,seq)))
    d=lcm(*(x.denominator for x in r))
    assert size(c)%d==0
    I=np.eye(d)
    a=sum(float(v)*float(b) for v,b in zip(r,beta))
    target=sum(i*float(t) for i,t in zip(c,turns))
    assert abs((a-target)-round(a-target))<1e-12
    projections=[(P,float(b)) for v,b in zip(r,beta) for P in split(v,d)]
    assert max(jets(projections,h,seq))<1e-9
    scalar=np.ones(1)
    A=I[None,:,:]
    for s in seq:
        factors=[]
        for P,b in projections:
            w=np.array(row(h,Q(s*b)/(2*L)),float)
            factors.append(np.array([x*(I-P)+y*P for x,y in zip(w,w[::-1])]))
            scalar=np.convolve(scalar,w)
            scalar=np.convolve(scalar,w)
        for B in factors+factors[::-1]:A=convolve(A,B)
    assert np.max(np.abs(A-A.transpose(0,2,1)))<1e-14
    assert min(np.linalg.eigvalsh(A).ravel())>0
    assert np.linalg.norm(A.sum(axis=0)-I)<1e-12
    assert len(A)==10*h*D*len(seq)+1
    # Normalize the energy by the common bound for stability.
    W=(len(A)-1)*L+D
    for k in range(1,2*h+1):
        X=((a+L*np.arange(len(A)))/W)**k
        Y=((-2*sum(map(float,beta))+L*np.arange(len(A)))/W)**k
        actual=(X@A.reshape(len(A),-1)).reshape(d,d)
        assert np.linalg.norm(actual-(Y@scalar)*I)<1e-12
    # Compare every lag of the return profile, not just selected times.
    for lag in range(len(A)):
        q=scalar[lag:]@scalar[:len(A)-lag]
        assert np.linalg.norm((A[lag:]@A[:len(A)-lag]).sum(axis=0)-q*I)<1e-12
    return A,scalar,a,L

def exact():
    count=0
    for N in range(1,46):
        for c in tables(N,3):
            turns=[Q(17,38),Q(31,37)]
            r,beta=ratio(c,[Q(0)]+turns)
            d=size(c)
            assert all((d*x).denominator==1 for x in r)
            lift=sum(x*y for x,y in zip(r,beta))
            assert (lift-sum(x*y for x,y in zip(c,[Q(0)]+turns))).denominator==1
            count+=1
    print('Exact phase lifts and block divisibility for',count,'types, 1 to 45 copies.')
    for h in range(1,9):
        H=fractions(h)
        for k in range(1,7):
            L=ceil(16*k*H)
            base=row(h,Q(0))
            w=row(h,Q(1,2*L))
            assert sum(w)==1 and min(w)>0
            # Product closeness at the largest tilt, bounded by a product envelope.
            major=prod((1+Q(1,2*L*j))**2 for j in range(1,h+1))
            assert major**(10*k)<2
            assert all(abs(x/y-1)<=major-1 for x,y in zip(w,base))
            for j in range(1,2*h+1):
                assert sum(x*(2*L*i)**j for i,x in enumerate(w))==sum(x*(2*L*i+1)**j for i,x in enumerate(w[::-1]))
    print('48 rational envelopes through order 17. Reflected moments agree.')

def numerical():
    checks=0
    for q in range(1,31):
        for m in range(q+1):
            split(Q(m,q),q);checks+=1
    print(checks,'five-projection constructions verified through dimension 30.')
    r,b=ratio((1,1),[0.,sqrt(2)-1])
    ps=[(P,float(y)) for x,y in zip(r,b) for P in split(x,2)]
    failed=jets(ps,2,[1.]);repaired=jets(ps,2,stages(2))
    assert max(failed[:3])<1e-13 and failed[3]>1e-5 and max(repaired)<1e-11
    print('Failed uncorrected cubic coefficient %.9f. Corrected through degree four.'%failed[3])
    count=0
    for h in (1,2,3):
        turns=[0.,sqrt(2)-1]
        for N in range(1,9 if h<3 else 4):
            for c in tables(N,len(turns)):
                A,p,a,L=matrix_case(c,turns,h)
                count+=1
    for h in (1,2):
        turns=[0.,log(2)/(2*pi),log(3)/(2*pi)]
        for N in range(1,7):
            for c in tables(N,len(turns)):
                A,p,a,L=matrix_case(c,turns,h)
                count+=1
    print(count,'numerical type blocks. Positive weights, moments and every Fourier lag verified.')
    # Test a coherent state in one multiplicity block, using a smaller L than the universal bound.
    turns=[0.,sqrt(2)-1]
    A,p,a,L=matrix_case((2,3),turns,1,L=1)
    t=.21
    B=amplitude(A,t).reshape(5,5)
    v=np.array([1,1j,1,-1j,1])/sqrt(5)
    ready=np.linalg.norm(B@v)**2
    ray=abs(v.conj()@B@v)**2
    assert ready-ray>1e-10
    print('Five copies, type (2,3), L=1, reduced time %.4f. Ready %.12f, ray %.12f.'%(t,ready,ray))
    # A direct finite realization. W is the ready isometry for an energy-diagonal device.
    E=a+L*np.arange(len(A))
    W=np.vstack([np.linalg.cholesky(C).T for C in A])
    assert np.linalg.norm(W.T@W-np.eye(5))<1e-12
    def motion(t):return (np.repeat(np.exp(-2j*pi*t*E),5)[:,None])*W
    assert np.linalg.norm(motion(1)-np.exp(-2j*pi*a)*W)<1e-12
    assert np.linalg.norm(W.T@motion(t/L)-np.exp(-2j*pi*a*t/L)*B)<1e-12
    print('Static dilation of the five-dimensional block has dimension',len(W))

if __name__=='__main__':
    if not __debug__:raise RuntimeError('Enable assertions')
    exact()
    numerical()
