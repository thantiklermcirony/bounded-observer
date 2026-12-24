"""Finite controlled-exchange tests. Synthetic inputs only. Python 3.12, NumPy."""
from math import pi,sqrt,cos,sin,log,comb,ceil
from fractions import Fraction as Q
import numpy as np
rng=np.random.default_rng(120872)

def weights(K):
    k=np.arange(1,K+1,dtype=float)
    return (1-k/(K+1))**2/k

def bound(D):
    if D==1:return 0.
    return pi/(2*D)*sum(abs(1/np.tan((2*j-1)*pi/(2*D))) for j in range(1,D+1))

def exact():
    # Alternating series and pi=16 atan(1/5) - 4 atan(1/239).
    at=lambda d,n:sum(Q((-1)**j,(2*j+1)*d**(2*j+1)) for j in range(n))
    l=16*at(5,18)-4*at(239,7)
    h=16*at(5,19)-4*at(239,8)
    assert l<h
    W=sum((1-Q(k,65))**2/k for k in range(1,65))
    assert W==sum(Q(1,k) for k in range(1,65))-Q(96,65)
    # C4=pi/sqrt(2), use the squared inequality.
    assert ((Q('.6699926037')-Q(1,2))*4*W)**2*2<l*l
    assert ((Q('.6699926038')-Q(1,2))*4*W)**2*2>h*h
    tail=Q(sum(comb(1000,k)*67**k*33**(1000-k) for k in range(720,1001)),100**1000)
    assert tail<Q(374,10**6)
    print('K=64 four-area upper bound in (0.6699926037, 0.6699926038).')
    print('Binomial(1000, 0.67) upper tail from 720: %.12f. Exact rational checks.'%float(tail))

def grid(d,theta):
    j=np.arange(1,d,2,dtype=float)
    return (4/pi)*np.sin(np.outer(theta,j))@((1-j/d)/j)

def examples():
    n=np.arange(1,4097)
    x=np.sqrt(n)
    k=np.arange(1,65)
    for K in range(1,65):
        u=pi/(K+1)
        assert abs(np.sin(u*x[:K*K]).min()-sin(u))<2e-14
        for t in rng.uniform(-20,20,100):
            assert min(abs(np.sin(t*k[:K])))<=sin(u)+2e-12
    print('Two areas, worst success at N=4096: %.9f.'%(.5+sin(pi/65)/4))
    w=weights(64)
    for d in (32,64,128,256):
        y=.5+grid(d,x*pi/128)/4
        mean=np.average(y[k*k-1],weights=w)
        assert mean<=.5+bound(d)/(4*w.sum())+1e-12
        if d==256:assert y.min()>.71 and mean>.72
        print('Grid %3d   worst %.9f   square mean %.9f'%(d,y.min(),mean))
    # Helstrom measurement per sector. The second readout receives total energy.
    times=rng.uniform(0,8,size=24)
    z=np.exp(2j*np.outer(x,times)).mean(axis=1)
    y=.5+.25*np.sqrt(1-abs(z)**2)
    for zz in np.exp(-1j*np.outer(x[::83],times))/sqrt(len(times)):
        p=np.outer(zz,zz.conj())
        assert abs(np.linalg.eigvalsh(p-p.conj())[-1]-sqrt(1-abs(zz@zz)**2))<1e-12
    assert y.min()>.68
    print('Energy-indexed readout, 24 random areas, worst %.9f.'%y.min())

def entropy(vals):
    return -sum(v*log(v) for v in vals if v>1e-14)

def ldet(a):return np.linalg.slogdet(a)[1]
def norm1(a):return np.linalg.svd(a,compute_uv=False).sum()
def triangular():
    K=64
    w=weights(K)
    for D in range(2,13):
        O=np.sign(np.subtract.outer(np.arange(D),np.arange(D)))
        assert abs(pi/2*norm1(O/D)-bound(D))<1e-12
        for j in range(24):
            G=rng.normal(size=(D,1+j%D))+1j*rng.normal(size=(D,1+j%D))
            rho=G@G.conj().T
            rho/=rho.trace()
            t=rng.uniform(0,2*pi,D)
            p=np.diag(rho).real
            eigen,V=np.linalg.eigh(rho)
            C=entropy(p)-entropy(eigen)
            B=rho*O
            F=pi*norm1(B)/2
            bp=O*np.sqrt(np.outer(p,p))
            assert F<=bound(D)+1e-10
            assert pi*norm1(bp)/2<=bound(D)+1e-10
            # A diagonal-only classical program has no response.
            X=np.exp(-1j*np.outer(np.arange(1,K+1),t))
            Z=(X.T*w)@X.conj()
            delta=(Z-Z.conj())/2
            assert np.linalg.norm(np.diag(p)*delta)<1e-12
            z=norm1(rho*delta)
            for val in (z,F):
                assert val<=bound(D)+1e-10
                if val>1:assert C>=val-1-log(val)-1e-10
            for a in (.0001,.2,1.,20.,1e5):
                I=np.eye(D)
                A=I+a*rho
                R=ldet(A+a*B)-ldet(A)
                assert abs(R-(np.log1p(a*p).sum()-np.log1p(a*eigen).sum()))<2e-9
                assert ldet(I+a*bp)<=ldet(I+a*O/D)+1e-9
                d=.25
                penalty=np.log(np.maximum(1.,(1+a*eigen)/(1+d))).sum()
                assert R+penalty>=ldet(I+a*B/(1+d))-3e-9
                inv=V@np.diag(1/np.sqrt(np.minimum(1+d,1+a*eigen)))@V.conj().T
                assert R+penalty>=ldet(I+a*inv@B@inv)-3e-9
    print('264 pure or mixed programs, 1320 determinant comparisons and spectral bounds.')

def phase_matrix(d):
    j=np.arange(d)
    delta=np.subtract.outer(j,j)
    M=np.zeros((d,d),complex)
    mask=delta%2!=0
    M[mask]=-2j/(pi*delta[mask])
    eig,U=np.linalg.eigh(M)
    assert eig.min()>-1 and eig.max()<1
    A=(U*np.sqrt((1+eig)/2))@U.conj().T
    B=(U*np.sqrt((1-eig)/2))@U.conj().T
    G=np.block([[A,-B],[B,A]])
    assert np.linalg.norm(G.conj().T@G-np.eye(2*d))<1e-12
    return G

def returns():
    # Full program, label dilation, reversed comparison, projection and marginal.
    for d in (7,14,27):
        G=phase_matrix(d)
        F=np.exp(2j*pi*np.outer(np.arange(d),np.arange(d))/d)/sqrt(d)
        M=9
        x=rng.random(M)
        x/=np.linalg.norm(x)
        xx=np.pad(x,(1,1))
        X=sqrt(M+1)
        t=np.arange(d)*pi/(2*X)
        a=grid(d,np.sqrt(np.arange(1,M+2))*pi/(2*X))
        h=a@(xx[1:]*xx[:-1])
        assert 0<h<1
        V=np.zeros((M+1,2,2*d),complex)
        for n in range(1,M+2):
            for j,s in enumerate((1,-1)):
                phase=np.diag(np.exp(-1j*s*sqrt(n)*t))
                W=G@np.kron(np.eye(2),phase@F)
                y=W.conj().T@(W[:,0]*np.repeat([1,-1],d))
                assert abs(y[0]-s*a[n-1])<1e-12
                V[n-1,j]=y
        for sign in (1,-1):
            alpha=np.column_stack((xx[1:]+sign*xx[:-1],xx[1:]-sign*xx[:-1]))/2
            incoming=np.zeros_like(V)
            incoming[:,:,0]=alpha
            assert abs(np.linalg.norm(incoming)-1)<1e-12
            for u in (.5,.6,.9,1/(1+h*h)):
                out=(sqrt(u)*incoming+sign*sqrt(1-u)*alpha[:,:,None]*V)/sqrt(2)
                assert abs(np.linalg.norm(out)**2-(.5+h*sqrt(u*(1-u))))<2e-12
                full=abs(np.vdot(incoming,out))**2
                assert abs(full-(sqrt(u)+h*sqrt(1-u))**2/2)<2e-12
                if abs(u-1/(1+h*h))<1e-14:assert abs(full-(1+h*h)/2)<1e-12
    print('Three finite phase dilations and 24 compute-copy-reverse comparisons.')

def windows():
    # Small explicit finite menu illustrating cyclic coverage at every candidate x.
    n=np.arange(1,4097)
    x=np.sqrt(n)
    # Intervals in x separated by powers of two. Three of six at each start.
    v=[]
    for a,b in [(1,8),(2,16),(4,32),(8,64),(1,2),(1,4)]:
        d=ceil(24*b/a)
        y=np.zeros_like(x)
        if a==1 and b==2:
            for r in range(32):
                y+=grid(d,x*(r+.5)*pi/(64*b))/32
        # A too-short equally spaced list aliases at large x. Keep that failure.
        if a==1 and b==2:
            assert y.min()<-.09
            print('Failure kept. 32 midpoint settings for x in [1,2], outside minimum %.8f.'%y.min())
        # Choose enough midpoints that each harmonic sum is nonnegative.
        P=ceil(d*64/(4*b))
        j=np.arange(1,d,2)
        half=np.outer(x,j)*pi/(4*b*P)
        y=4/pi*(np.sin(P*half)**2/(P*np.sin(half)))@((1-j/d)/j)
        assert y[(x>=a)&(x<=b)].min()>.8 and y.min()>=-1e-12
        v.append(y)
    # With holdout interval |y|<tau, integrate the Fejer density directly.
    for idx,a in ((4,16),(5,32)):
        d=ceil(64*64/a)
        tau=pi*a/(4*64)
        k=np.arange(1,d)
        phase=np.outer(x*pi/128,k)
        abstain=tau/pi+2/pi*np.cos(phase)@((1-k/d)*np.sin(k*tau)/k)
        decisive=2/pi*np.sin(phase)@((1-k/d)*(np.cos(k*tau)-(-1.)**k)/k)
        assert min(abstain)>0 and max(abstain)<1
        assert max(abs(decisive)+abstain)<1+1e-10
        v[idx]=decisive+abstain*v[idx]
    y=np.mean(v,axis=0)
    assert y.min()>.45 and y.max()<1
    print('Six cyclic windows at 4096 placements, minimum contrast %.8f.'%y.min())

if __name__=='__main__':
    exact()
    examples()
    triangular()
    returns()
    windows()
    print('All finite checks passed.')
