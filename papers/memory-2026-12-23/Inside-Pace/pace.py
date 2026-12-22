"""Finite tests of the proposed continuity criterion. No laboratory data."""
from fractions import Fraction as F
from math import comb, pi, log, ceil, exp, tanh, sqrt, sin, cos, factorial
def chain(N,z,p=(3,2,1)):
    # Each type vertex stores the number of basis words still unused.
    # Match an edge starting from the higher probability end of each chain.
    a,b,c=z
    assert a+b+c==0 and a!=0
    ratio=F(p[0])**a*F(p[1])**b*F(p[2])**c
    if ratio>1:a,b,c=-a,-b,-c
    count={(i,j):comb(N,i)*comb(N-i,j) for i in range(N+1) for j in range(N-i+1)}
    matched=dist=swaps=0
    for i,j in sorted(count,reverse=a<0):
        k=N-i-j
        partner=i+a,j+b
        if partner not in count: continue
        m=min(count[i,j],count[partner])
        if not m:continue
        count[i,j]-=m;count[partner]-=m
        u=p[0]**i*p[1]**j*p[2]**k
        v=p[0]**(i+a)*p[1]**(j+b)*p[2]**(k+c)
        assert u>=v
        matched+=(u+v)*m
        dist+=(u-v)*m
        swaps+=m
    assert sum(count.values())+2*swaps==3**N
    w=F(matched,sum(p)**N)
    d=F(dist,sum(p)**N)
    assert 0<=w<=1 and d==w*abs((ratio-1)/(ratio+1))
    return w,d,swaps

from itertools import product
import numpy as np
if not __debug__:raise RuntimeError("Run with assertions enabled")
def close(a,b):np.testing.assert_allclose(a,b,rtol=3e-10,atol=3e-11)
def adj(x):return x.conj().T
def ancilla(U,X,p):
    # Evolve both branches, then read the minus port of the control.
    M=U@X-X@U
    return np.trace(M@p@adj(M)).real/4
def swap_check():
    for p,pairs,target in [
     ((4,2,1), [('02','11')],F(8,49)),
     ((25,20,16), [('011','002'),('101','020'),('110','200'),('111','012'),('112','022'),('121','202'),('211','220')],F(114400,226981))]:
        n=len(pairs[0][0])
        labels=[''.join(w) for w in product("012",repeat=n)]
        X=np.eye(3**n)
        for a,b in pairs:
            i,j=labels.index(a),labels.index(b)
            X[[i,j]]=X[[j,i]]
        probs=[F(int(np.prod([p[int(x)] for x in w])),sum(p)**n) for w in labels]
        assert sum(probs)==1
        rho=np.diag(np.array(probs,dtype=float))
        close(X@X,np.eye(len(labels)))
        close(X@rho@X,rho)
        assert chain(n,(1,-2,1),p)==(target,0,len(pairs))
        for e in (0,1.2,2,2.7,3,5):
            H=np.array([w.count('1')+e*w.count('2') for w in labels])
            for t in np.linspace(0,2*pi,61):
                V=np.diag(np.exp(-1j*t*H))
                close(ancilla(V,X,rho),float(target)*sin(t*(e-2)/2)**2)
        print(n,'copies,',len(pairs),'swaps. Disturbance 0. Alarm at pi for (0,1,2) = 0 and (0,1,3) =',target,f'= {float(target):.9f}')
def sparse():
    z=(5,-8,3)
    # The two eight-letter strings have probabilities 243/6^8 and 256/6^8.
    m=F(499,6**8)
    N=ceil(log(.5)/np.log1p(-float(m)))
    assert (1-m)**N<F(1,2)<(1-m)**(N-1)
    print('First hit for shift (5,-8,3) exceeds half after',N,'blocks =',N*8,'copies.')
    first=next(n for n in range(8,202) if chain(n,z)[0]>F(1,2))
    print('The count matching for the same shift first exceeds half at',first,'copies.')
    print('copies    trace change    rival alarm    logarithmic alarm')
    for n in (8,32,56,57,100,200):
        mass,d,swaps=chain(n,z)
        assert d==mass*F(13,499)
        # energy (0,1,4) and the log law agree on E(1)-E(0)=1.
        gap=(3*log(3)-8*log(1.5))/log(1.5)
        assert z[1]+4*z[2]==4
        thermal=float(mass)*sin(pi*gap/8)**2
        print(f'{n:5}    {float(d):.9f}     {float(mass):.9f}    {thermal:.9f}')
    # A deliberately simpler parity matching used as an independent control.
    n=200
    hits=[0,0]
    for i in range(n-4):
        for j in range(8,n-i+1):
            k=n-i-j
            number=min(comb(n,i)*comb(n-i,j),comb(n,i+5)*comb(n-i-5,j-8))
            hits[i//5%2]+=number*(3**i*2**j+3**(i+5)*2**(j-8))
    w=F(max(hits),6**n)
    print(f'Parity matching at 200, trace change = {float(w*F(13,499)):.9f}, rival alarm = {float(w):.9f}')
    close(float(w),.5428695449686382)
def matrices():
    rng=np.random.default_rng(4529)
    for n in (2,3,5,8):
        for _ in range(50):
            p=rng.dirichlet(np.full(n,.75))
            V=np.linalg.qr(rng.normal(size=(n,n))+1j*rng.normal(size=(n,n)))[0]
            # Both arbitrary unitaries and Hermitian reflections.
            X=V if _%2==0 else V@np.diag([1]+[-1]*(n-1))@adj(V)
            rho=np.diag(p)
            shift=X@rho@adj(X)-rho
            d=np.sum(abs(np.linalg.eigvalsh(shift)))/2
            affinity=1-np.trace(np.diag(np.sqrt(p))@X@np.diag(np.sqrt(p))@adj(X)).real
            close(affinity,np.sum(abs(X)**2*(np.sqrt(p[:,None])-np.sqrt(p[None,:]))**2)/2)
            assert -1e-11<=affinity<=d+1e-11
            for s in (0,.01,-.3,.72,1.25,3,10):
                U=np.diag(np.exp(1j*s*np.log(p)))
                a=(ancilla(U,X,rho)+ancilla(U,adj(X),rho))/2
                assert a<=(1+2*s*s)*affinity+1e-10
    print('1,400 symmetrized unitary comparisons passed.')
    # Nonstationary pair. X preserves the mark, H is transverse to it.
    H=np.array([[0.,1.],[1.,0.]])
    rho=np.diag([.8,.2]);u=np.diag([1.,-1.])
    for n in (1,4,16,256,4096):
        V=np.eye(2)*cos(1/sqrt(n))-1j*H*sin(1/sqrt(n))
        f=np.trace(rho@adj(u)@adj(V)@u@V)
        close(f,cos(2/sqrt(n)))
        if n==4096:assert abs(f**n-exp(-2))<.0001
    print('Nonstationary control checked for five copy counts.')

def reflection(n):
    # Conditional on the sum of the digits q, every word has equal probability.
    # The nonlinear excess energy is its number of twos.
    allWeights=7**n
    second=0
    alarm=0
    hits=0
    total=0
    for q in range(2*n+1):
        lo=max(0,q-n); hi=q//2
        ways={k:comb(n,k)*comb(n-k,q-2*k) for k in range(lo,hi+1)}
        w=2**(2*n-q)
        total+=w*sum(ways.values())
        while lo<hi:
            size=min(ways[lo],ways[hi])
            ways[lo]-=size;ways[hi]-=size
            wt=2*w*size
            hits+=wt
            second+=wt*(hi-lo)**2
            alarm+=float(F(wt,allWeights))*sin(sqrt(91/(4*n))*(hi-lo)/2)**2
            if not ways[lo]:lo+=1
            if not ways[hi]:hi-=1
    assert total==allWeights and hits<=total
    curvature=F(second,allWeights*4*n)
    assert 0<=curvature<=F(4,91)
    return float(curvature),alarm
def samples():
    def low(n,k,p):
        return sum(comb(n,i)*p**i*(1-p)**(n-i) for i in range(k))
    false=1-low(8,2,F(1,100));miss=low(8,2,F(49,100))
    assert max(false,miss)<F(1,20)
    print(f'Eight shots, reject at two. If null <= .01 and alternative >= .49, false alarm <= {float(false):.10f} and miss <= {float(miss):.10f} (rounded).')
def finite_grid():
    # Three-level (3,2,1)/6. Every nonzero shift has odd-factor ratio 3^a 2^b.
    # Enumerate every individual labelled word through eight copies
    # and verify that all zero-log shifts have zero energy shift.
    for n in range(1,9):
        probs={}
        for w in product(range(3),repeat=n):
            mass=3**w.count(0)*2**w.count(1)
            e=w.count(1)+4*w.count(2)
            if mass in probs:assert probs[mass]==e
            probs[mass]=e
        assert len(probs)==(n+1)*(n+2)//2
    print('All exact spectral ties of the (3,2,1) reference through 8 copies preserve the rival energies.')
if __name__=='__main__':
    swap_check()
    samples()
    sparse()
    finite_grid()
    matrices()
    print('Conditional reflection of (4,2,1)/7. Exact squared gaps, numerical signals.')
    print('copies   curvature   signal at scaled time 1/sigma')
    for n in (2,4,8,16,32,64,128,256):
        k,s=reflection(n)
        print(f'{n:5}   {k:.9f}    {s:.9f}')
    print(f'limits  {4/91:.9f}    {(1-exp(-2))/2:.9f}')
