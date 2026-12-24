"""R79 block. Direct energy-sector, measurement, edge and characteristic-function checks."""
import itertools as it
import math
import numpy as np
from scipy.special import bdtr
from scipy.optimize import brentq

if not __debug__:
    raise RuntimeError("Enable assertions")

q=1/math.sqrt(3)
a,b=(1+math.sqrt(3))/2,(math.sqrt(3)-1)/2
r=b/a
R=1/r

def close(x,y,tol=2e-11):
    np.testing.assert_allclose(x,y,atol=tol,rtol=tol)

def base(u):
    return (1-r)/(1+r)*r**np.abs(u)

def transfer(p,s):
    z=np.r_[0.,p[:-1]]
    return (a*p-b*z) if s==1 else (a*z-b*p)

def check_inverse():
    I=np.eye(2)
    M=np.array([[a,-b],[-b,a]])
    K=np.array([[1+q,1-q],[1-q,1+q]])/2
    close(K@M,I)
    for n in range(1,6):
        grid=np.arange(-110,111)
        p=base(grid)
        for _ in range(n-1):
            p=np.convolve(p,base(grid),'same')
        profiles=[p]
        for j in range(n):
            nxt=[]
            for prev in profiles:
                u,w=transfer(prev,1),transfer(prev,-1)
                close(K@np.array([u,w]),np.array([prev,np.roll(prev,1)]))
                if nxt:
                    close(nxt[-1],u)
                else:
                    nxt.append(u)
                nxt.append(w)
            for x in nxt:
                assert x.min()>-3e-14
                close(x.sum(),1.)
                mu=np.dot(x,grid)
                close(np.dot(x,(grid-mu)**2),n-(j+1)/2)
            profiles=nxt
        # All rows are permuted versions indexed by the Hamming weights.
        W=np.array([profiles[x.bit_count()] for x in range(2**n)])
        Kn=np.array([[1.]])
        for _ in range(n):
            Kn=np.kron(Kn,K)
        target=np.array([np.roll(p,x.bit_count()) for x in range(2**n)])
        close(Kn@W,target)
    # A profile feasible for one launch fails the two-copy requirement.
    p=base(np.arange(-25,26))
    pp=transfer(p,1)
    assert pp.min()>-1e-13 and transfer(pp,1)[26]<-.2
    print("Inverse-channel and variance identities passed through five copies.")
    print("One geometric law fails two launches. Negative required weight %.9f."%transfer(pp,1)[26])

X,Y,Z,I=np.array([[0.,1.],[1.,0.]]),np.array([[0.,-1j],[1j,0.]]),np.diag([1.,-1.]),np.eye(2)
bits=list(it.product([1,-1],repeat=2))
bras=[]
for s,t in bits:
    E=(I+q*(s*Z+t*X+s*t*Y))/4
    y=E[0,:]/math.sqrt(E[0,0].real)
    close(np.outer(y.conj(),y),E)
    bras.append(y)
bras=np.array(bras)

def direct(n,L):
    grid=np.arange(-95,96)
    p=base(grid)
    for _ in range(n-1):
        p=np.convolve(p,base(grid),'same')
    keep=abs(grid)<=L
    mass=p[keep].sum()
    center=p[abs(grid)<=L-n].sum() if L>=n else 0.
    # A row is the running energy. Columns are input strings. Append one signal at a time.
    rows=[(p, (np.sqrt(p*keep)/math.sqrt(mass))[:,None],np.array([1.]))]
    for j in range(n):
        nxt=[]
        for prior,amp,ideal in rows:
            ws=np.array([transfer(prior,s) for s,t in bits])
            ii=np.nonzero((grid>=-L)&(grid<=L+j+1))[0]
            old=np.array([prior,np.roll(prior,1)])
            # Physical input subspace at each energy. The unused columns can be extended.
            for k in ii:
                cols=[]
                for i in range(2):
                    if -L<=grid[k]-i<=L+j:
                        assert old[i,k]>0
                        cols.append(bras[:,i]*np.sqrt(np.maximum(0.,ws[:,k])/old[i,k]))
                iso=np.array(cols).T
                close(iso.conj().T@iso,np.eye(len(cols)))
            for m,row in enumerate(bras):
                mat=np.zeros((len(grid),amp.shape[1]*2),complex)
                for i in range(2):
                    h=np.nonzero((grid-i>=-L)&(grid-i<=L+j))[0]
                    val=row[i]*np.sqrt(np.maximum(0.,ws[m,h])/old[i,h])
                    mat[h,i::2]=val[:,None]*amp[h-i]
                nxt.append((ws[m],mat,np.kron(ideal,row)))
        rows=nxt
    realized=[]; objective=[]
    for w,amp,ideal in rows:
        T=np.outer(ideal.conj(),ideal)
        F=amp.conj().T@amp
        # Telescoping amplitudes yield the same formula for every prefix and terminal history.
        support=abs(grid[:,None]-[j.bit_count() for j in range(2**n)])<=L
        theory=np.sqrt(np.maximum(0.,w[:,None])/mass)*support*ideal
        close(theory.conj().T@theory,F)
        objective.append(T)
        realized.append(F)
    close(sum(realized),np.eye(2**n)); close(sum(objective),np.eye(2**n))
    rng=np.random.default_rng(710+n)
    v=rng.normal(size=(60,2**n))+1j*rng.normal(size=(60,2**n))
    v/=np.linalg.norm(v,axis=1)[:,None]
    total=np.einsum('ij,hjk,ik->ih',v.conj(),np.array(realized)-objective,v,optimize=True)
    tv=np.abs(total).sum(axis=1).max()/2
    upper=min(math.sqrt(1-mass),1-center)
    assert tv<upper+1e-10
    print('n=%d D=%d, %d effects. Sample TV max %.8f. Uniform bound %.8f.'%
        (n,2*L+1,len(rows),tv,upper))

def errbound(D,n):
    """Uniform TV obstruction. Exact binary marginal TV and the other bounds."""
    g=math.ceil(25*D*D/n)
    edge=1/(4*(1+R)*sum((R**(min(k,D-1-k)+1)-1)/(R-1) for k in range(D)))
    score=max(0.,(1-10*D*D/n)/2, 2.**(-g-1) if g<=D else 0.)
    θ=np.linspace(0,math.pi/max(1,D-1),1025)
    p=(1+q*np.sin(θ/2))/2
    half=(n-1)//2
    tv=bdtr(half,n,1-p)-bdtr(half,n,p)
    return max(edge,score,float(np.max(tv-np.sin((D-1)*θ/2))/2))

def tail(n,L):
    if L<0:
        return 1.
    w=(L+1)/n
    t=(2*w+math.sqrt(1+3*w*w))/(1+w)
    return min(1.,2*math.exp(-(L+1)*math.log(t)-n*math.log(2-(t+1/t)/2)))

def levels(n,error):
    L=0
    while min(math.sqrt(tail(n,L)),tail(n,L-n))>error:
        L+=1
    m=1
    while errbound(m,n)>error:
        m+=1
    assert m<=2*L+1
    print('TV %.2g, n=%d, D >= %d required. D=%d sufficient.'%(error,n,m,2*L+1))

def phase_test():
    for n in range(1,40):
        for D in range(1,1+n//25):
            g=math.ceil(25*D*D/n)
            k=[D//g + int(i<D%g) for i in range(g)]
            assert len(k)==g and min(k)>=1 and sum(k)==D
            assert 20*sum(j*j for j in k)<=n
    # Randomly rotate the preparations and rotate the record estimators back.
    rng=np.random.default_rng(7912)
    for k in [1,2,3]:
        m=20*k*k
        θ=rng.uniform(0,2*math.pi,5000)
        angle=rng.uniform(0,2*math.pi,(len(θ),m))
        beta=angle+θ[:,None]
        z=rng.uniform(size=angle.shape)
        # r=±1 has mean q cos beta. Given r, y=sr has mean q sin beta/(1+r q cos beta).
        signs=np.where(2*z<1+q*np.cos(beta),1.,-1.)
        y=np.where(2*rng.uniform(size=z.shape)<1+q*np.sin(beta)/(1+signs*q*np.cos(beta)),1.,-1.)
        u=np.mean(np.exp(-1j*angle)*(signs+1j*y)/math.sqrt(2),axis=1)
        score=np.real((u/np.abs(u)*np.exp(-1j*θ))**k)
        assert score.mean()>.5
    print('Randomized phase challenges passed for powers 1, 2 and 3.')

def variance_test():
    # Analytic contour estimate in Variance.md
    i0=math.sqrt(math.pi/.18)
    i2=i0/(2*.18)
    i4=3*i2/(2*.18)
    j1=math.sqrt(i0*(i0+i2))
    j3=math.sqrt((i0+i2)*(i0+2*i2+i4))
    assert j1<8.2 and j3<44.5
    assert math.exp(.501+.106)/(6*math.pi)<.1
    assert .1*(.05*j1+.019*j3)<.126
    assert math.tanh(.025)*10*math.exp(-.5)>.15
    assert .25*math.exp(.126+.028)*.028<.009
    # Coarse numerical checks of the centered sequence. FFT is a periodization.
    M=16384
    θ=np.fft.fftfreq(M)*2*math.pi
    k=np.fft.fftfreq(M)*M
    for n in [2,20,200,2000,20000,2000000]:
        m=n//2
        v=max(10,2*n**(1/3))
        τ=1/(2*v)
        c=np.cosh(τ)-1
        Q=np.exp(v*v*(np.cos(θ)-1))*c/(c+1-np.cos(θ))
        C=(a*np.exp(1j*θ)-b)/(a-b*np.exp(1j*θ))
        for j in [0,1,m//2,m]:
            f=Q*C**j*np.exp(-1j*round(j*math.sqrt(3))*θ)
            seq=np.fft.fft(f).real/M
            assert seq.min()>-1e-11
            assert np.min(seq-.015/v*np.exp(-τ*abs(k)))>-1e-11
        if n>=2:
            mismatch=lambda x:math.sqrt(3)*x-x+2*math.atan2(-b*math.sin(x),a-b*math.cos(x))
            u=brentq(lambda x:n*mismatch(x)-math.pi,0.,math.pi,xtol=2e-14)
            close(n*mismatch(u),math.pi,5e-9)
            lo=2/u**2
            hi=v*v+1/c
            assert lo<hi
            print('n=%d, variance above n/2 between %.5f and %.5f (smooth construction).'%(n,lo,hi))

if __name__=='__main__':
    check_inverse()
    for n,L in [(1,4),(2,5),(3,6),(4,6)]:
        direct(n,L)
    phase_test()
    for n in [1,10,100,1000,10000]:
        for err in [.01,.000001]:
            levels(n,err)
    variance_test()
