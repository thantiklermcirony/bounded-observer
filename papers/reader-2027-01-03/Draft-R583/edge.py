"""R583. One-site speed, the two-probe test and the fixed-grid ambiguity.

No external calls. All frequencies are in angular units and hbar = 1.
"""
from math import asin, comb, cos, pi, sin, sqrt, tan
from fractions import Fraction
import numpy as np


def dims(n, j):
    return comb(n - 1, j - 1) if j else 0, comb(n - 1, j)


def wt(q, n, j):
    return q**(j-1) * (1-q)**(n-j)


def capacity(q, n):
    return sum(wt(q, n, j) * min(dims(n, j)) for j in range(1, n))


def reflect(bits,direction):
    height=0
    for i,b in enumerate(bits):
        height+=2*b-1
        if height==direction:
            return tuple(1-x for x in bits[:i+1])+bits[i+1:]


def first_passage():
    q=Fraction(1,3)
    count=0
    for n in range(2,15):
        seen=set()
        totals=[0]*(n+1)
        for val in range(2**(n-1)):
            bits=tuple((val >> i) & 1 for i in range(n-1))
            hit=reflect(bits,-1)
            if hit is None:
                continue
            assert hit not in seen
            seen.add(hit)
            assert sum(hit)==sum(bits)+1 and reflect(hit,1)==bits
            totals[sum(hit)]+=1
            count+=1
        assert totals==[min(dims(n,j)) for j in range(n+1)]
    print('First-hit prefix matching through 14 sites:',count,'pairs')
    for q in (Fraction(1,3),Fraction(1,10),Fraction(49,100)):
        for n in range(2,65):
            hit=sum(Fraction(comb(2*k,k),k+1)*q**k*(1-q)**(k+1)
                    for k in range(n//2))
            assert capacity(q,n)==hit<1
    print('189 rational Catalan sums equal rank capacities')
    print('K at q=1/3:',[(n,round(capacity(1/3,n),7)) for n in (2,3,4,6,8,10,20,100)])
    print('1-K at q=1/3 and n=300: %.4e'%float(1-capacity(Fraction(1,3),300)))


def minimum(p, K, q, m):
    """Return minimal mu*t, optimal width*time, upper-state weight."""
    assert 0 < p <= K + 1e-12
    if abs(K-p) < 1e-13:
        return pi*(m-1+K/(2*(1-q))), pi, .5
    u=p/K
    c=K/(2*(1-q))
    lo, hi=2*asin(sqrt(u)), pi
    def rad(y):
        return sqrt(max(0, 1-u/sin(.5*y)**2))
    for _ in range(64):
        y=.5*(lo+hi)
        s=rad(y)
        if (m-1+c*(1-s))*2*s*tan(.5*y) < c*y*(1-s*s):
            lo=y
        else:
            hi=y
    y=.5*(lo+hi)
    a=.5*(1-rad(y))
    return y*(m-1+2*c*a), y, a


def bands(n, m, W):
    for j in range(n+1):
        yield W*(m*j-int(j>0)), W*(m*j-int(j==n))


def passive(intervals, m):
    limits={0:(0.,0.)}
    for _ in range(m):
        updated={}
        for i,(a,b) in limits.items():
            for j,(l,h) in enumerate(intervals):
                x,y=updated.get(i+j,(float('inf'),-float('inf')))
                updated[i+j]=min(x,a+l),max(y,b+h)
        limits=updated
    return all(limits[j][1]<=limits[j+1][0]+1e-10 for j in range(len(limits)-1))


def hamiltonian(n,m,W,a,rng=None):
    # Within each sector order occupied vectors first, then empty ones.
    blocks=[]
    for j,(l,h) in enumerate(bands(n,m,W)):
        s,e=dims(n,j)
        d=s+e
        if rng is None or s*e==0:
            r=min(s,e)
            A=np.diag([l]*s+[h]*e)
            for k in range(r):
                A[k,k]=l+a*W
                A[k+s,k+s]=h-a*W
                A[k,k+s]=A[k+s,k]=sqrt(a*(1-a))*W
        else:
            v=rng.normal(size=(d,d))+1j*rng.normal(size=(d,d))
            u,_=np.linalg.qr(v)
            spec=np.r_[l,rng.uniform(l,h,d-2),h]
            A=(u*spec)@u.conj().T
        blocks.append(A)
    return blocks


def read(q,blocks,t):
    n=len(blocks)-1
    mu=loss=curvature=0.
    for j,H in enumerate(blocks):
        s,e=dims(n,j)
        if s:
            b=wt(q,n,j)
            mu+=b*np.trace(H[:s,:s]).real
            curvature+=b*np.linalg.norm(H[s:,:s])**2
            E,V=np.linalg.eigh(H)
            U=(V*np.exp(-1j*t*E))@V.conj().T
            loss+=b*np.linalg.norm(U[s:,:s])**2
        if e:
            mu-=wt(q,n,j+1)*np.trace(H[s:,s:]).real
    return mu,loss,curvature


def tests():
    count=0
    for n in range(2,8):
        for q in (1/8,1/3,.49):
            K=capacity(q,n)
            for m in (1,2,3,5,9):
                for ratio in (.02,.27,.91,1.):
                    expected,W,a=minimum(ratio*K,K,q,m)
                    H=hamiltonian(n,m,W,a)
                    mu,loss,S=read(q,H,1.)
                    assert abs(loss-ratio*K)<1e-10 and abs(expected-mu)<1e-10
                    intervals=[(np.linalg.eigvalsh(b).min(),np.linalg.eigvalsh(b).max()) for b in H]
                    assert passive(intervals,m) and not passive(intervals,m+1)
                    count+=1
                if m>1:
                    a=(m-1)/(2*(m-1)+K/(1-q))
                    mu,loss,S=read(q,hamiltonian(n,m,1.,a),1.)
                    assert abs(mu**2-4*(m-1)*((m-1)/K+1/(1-q))*S)<1e-9
    print(count,'finite-duration minima, passivity and next-copy failures matched')
    print('72 moment optima matched')
    rng=np.random.default_rng(583)
    for i in range(360):
        n=2+i%6
        m=1+i%7
        q=rng.uniform(.06,.49)
        K=capacity(q,n)
        W=rng.uniform(.1,9.)
        blocks=hamiltonian(n,m,W,.5,rng)
        mu,p,S=read(q,blocks,1.)
        assert mu>=minimum(p,K,q,m)[0]-1e-10
        assert mu>=minimum(p,1,q,m)[0]-1e-10
        assert mu**2>=4*(m-1)*((m-1)/K+1/(1-q))*S-1e-9
    print('360 random sector Hamiltonians satisfy both bounds')
    print('p=1/2, q=1/3, m=3, n unknown. Minimum mu*t %.9f'%minimum(.5,1,1/3,3)[0])


def tail(n,k,p):
    return sum(comb(n,j)*p**j*(1-p)**(n-j) for j in range(k,n+1))


def protocol():
    # T0=pi, sender first qubit, other site left at odds 2:1.
    q=1/3
    H=hamiltonian(2,2,1.,.5)
    mu,p,S=read(q,H,2*pi/3)
    assert abs(p-.5)<1e-12 and abs(mu-1.5)<1e-12
    full=np.zeros((4,4))
    full[0,0],full[3,3]=H[0][0,0],H[2][0,0]
    full[np.ix_([2,1],[2,1])]=H[1]
    energies,V=np.linalg.eigh(full)
    prep=np.kron(np.ones((2,2))*.5,np.diag([1-q,q]))
    raising=np.kron(np.array([[0.,0.],[1.,0.]]),np.eye(2))
    t0=pi
    L=16*t0
    points,ws=np.polynomial.legendre.leggauss(128)
    contrast=0.
    for a,w in zip(points,ws):
        t=L*(a+1)/2
        U=(V*np.exp(-1j*t*energies))@V.T
        final=U@prep@U.conj().T
        coh=2*np.trace(raising.T@final)
        assert abs(coh-(np.exp(-1j*t)+np.exp(-2j*t))*.5)<1e-11
        contrast+=w*(1-t/L)*np.real(coh*np.exp(1j*t))
    assert abs(contrast-.5)<1e-12
    print('Direct simulation of reset, phase scan and delay integral matched')
    print('mu=%.6f loss=%.6f curvature=%.6f Ramsey contrast=%.6f'%(mu,p,S,contrast))
    # Rational upper bounds absorb rounding in sin^2(3pi/16) and (1+pi^-2)/2.
    bounds=[Fraction(308659,10**6),Fraction(550661,10**6)]
    assert sin(3*pi/16)**2<float(bounds[0])
    assert (1+1/pi**2)/2<float(bounds[1])
    powr=Fraction(1)
    for (n,k,p),p0 in zip([(155,62,Fraction(1,2)),(136,89,Fraction(3,4))],bounds):
        bad=tail(n,k,p0)
        ok=tail(n,k,p)
        powr*=ok
        print('%d of %d, null tail below %.9f, alternative tail %.9f'%(k,n,float(bad)+1.e-9,float(ok)))
        assert bad<Fraction(1,100)
    print('Joint power %.9f'%float(powr))
    assert powr>Fraction(99,100)
    N=np.diag([0.,1.,1.,2.])
    alternative=full+120*N
    assert passive([(0,0),(121,122),(243,243)],122)
    assert not passive([(0,0),(121,122),(243,243)],123)
    for H2 in (full,alternative):
        assert np.linalg.norm(H2@N-N@H2)<1e-12
    for k in range(121):
        t=k*pi/60
        def unitary(A):
            w,v=np.linalg.eigh(A)
            return (v*np.exp(-1j*t*w))@v.T
        assert np.linalg.norm(unitary(full)-unitary(alternative))<1e-11
    print('121 times on one grid give identical unitaries for depths 2 and 122')


if __name__=='__main__':
    first_passage()
    tests()
    protocol()
