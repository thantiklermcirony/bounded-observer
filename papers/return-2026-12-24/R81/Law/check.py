"""Finite detector carriers, sector-resolved direction tests and exact rational bounds."""
from fractions import Fraction as F
from itertools import product
from math import cos, pi, isqrt, prod
import numpy as np
from scipy.optimize import root
if not __debug__:
    raise RuntimeError('Enable assertions')

def close(a,b):
    np.testing.assert_allclose(a,b,atol=8e-12,rtol=8e-12)

def marks():
    # Split both quantum jumps of the scalar clock without changing its generator.
    I=np.eye(10)
    T=np.zeros_like(I)
    for j in range(8):
        T[j,j+1]=T[j+1,j]=((j+1)*(8-j))**.5
    U=np.outer(I[9],I[8])
    def dissipator(B):
        Q=B.T@B
        return np.kron(B,B)-(np.kron(I,Q)+np.kron(Q,I))/2
    rate,back=7.,7./891
    master=-1j*(np.kron(T,I)-np.kron(I,T))+rate*dissipator(U)+back*dissipator(U.T)
    stationary=np.diag([1.]*9+[891.])/900
    close(master@stationary.ravel(),0.)
    for p,q in [(2/3,1/3),(.5,.5),(.8,.7),(.999,.001)]:
        split=-1j*(np.kron(T,I)-np.kron(I,T))
        for A,r,h in [(U,rate,p),(U.T,back,q)]:
            for a in (h,1-h):
                split+=dissipator((r*a)**.5*A)
        close(master,split)
    p,q=F(2,3),F(1,3)
    w=[p*(1-q),(1-p)*q]
    assert (w[0]-w[1])/sum(w)==F(3,5)
    pairs=[(p*q,0),(w[0],1),(w[1],-1),((1-p)*(1-q),0)]
    fw,bw={},{}
    for seq in product(range(4),repeat=5):
        fw[seq]=prod(pairs[i][0] for i in seq)
        bw[seq]=prod(pairs[[0,2,1,3][i]][0] for i in seq)
        assert fw[seq]/bw[seq]==F(4)**sum(pairs[i][1] for i in seq)
    assert sum(fw.values())==sum(bw.values())==1
    print('Four identical unmarked generators. 1024 marked words pass the likelihood law.')
    flip=[0,2,1,3]
    def reverse(w):
        return tuple(flip[v] for v in w[::-1])
    def move(w):
        return w[1:]+w[:1]
    def theta(w):
        return reverse(move(w))
    for C in (1,4,16,64,1024):
        excess={w:max(F(0),fw[w]-C*bw[w])/(1+C) for w in fw}
        model={w:fw[w]-excess[w]+excess[reverse(w)] for w in fw}
        pi={w:(model[w]+model[reverse(w)])/2 for w in fw}
        assert sum(pi.values())==sum(model.values())==1
        for w in fw:
            assert theta(theta(w))==move(theta(move(theta(w))))==w
            assert model[w]==model[move(w)]
            assert pi[w]==pi[move(w)]==pi[theta(w)]
            assert bw[w]==fw[reverse(w)] and model[w]<=C*model[reverse(w)]
        density=[model[w]/pi[w] for w in fw]
        assert max(density)<=C*min(density)
        dist=sum(abs(fw[w]-model[w]) for w in fw)/2
        assert dist==sum(excess.values())
        print('Five visits, contrast %4d, minimum TV %s (%.8f)'%(C,dist,float(dist)))
    assert 1-sum(u*u for u,_ in pairs)==F(56,81)

def average(a):
    return (np.r_[0,a[:-1]]+np.r_[a[1:],0])/2

def trial(D):
    # A heuristic proposal. Only certify() decides whether the bracket is valid.
    m=(D+1)//2
    if m==1:
        return np.array([.5,.5])
    def vec(x):
        z=np.exp(np.r_[0.,x])
        z=np.r_[z,z[::-1][D%2:]]
        return z/z.sum()
    def grad(x):
        a=vec(x)
        t=np.sqrt(a/average(a))
        return np.diff((1/t+average(t))[:m])/2
    i=np.arange(2,m+1)
    x=root(grad,4*np.log(i*(D+1-i)/D),tol=1e-12).x
    return vec(x)

def certify(a):
    # Lower bound via a rounded distribution. Upper bound via rational tangent weights.
    def shift(v):
        return [(l+r)/2 for l,r in zip([F(0)]+v[:-1],v[1:]+[F(0)])]
    def down(x):
        u=10**24
        r=F(isqrt(x.numerator*u*u//x.denominator),u)
        assert 0<r and r*r<=x
        return r
    z=[int(x*10**20) for x in a]
    p=[F(i,sum(z)) for i in z]
    assert min(p)>0 and sum(p)==1
    b=shift(p)
    t=[down(x/y) for x,y in zip(p,b)]
    lo=sum(down(x*y) for x,y in zip(p,b))
    hi=max((1/x+y)/2 for x,y in zip(t,shift(t)))
    assert lo<=hi<1 and hi-lo<F(1,10**11)
    return lo,hi

def state(x):
    return np.array([[1.,x],[x,1.]])/2
def sector(M,n,D=1):
    en=np.array([i.bit_count()+j for i in range(2**n) for j in range(D)])
    return M*(en[:,None]==en[None,:])
def pairtest(a,x,y):
    D=len(a)
    seed=np.sqrt(a)*np.exp(1j*np.arange(D)**2*.163)
    ref=np.outer(seed,seed.conj())
    def pair(u,v):
        return sector(np.kron(np.kron(state(u),state(v)),ref),2,D)
    base=pair(1,-1)-pair(-1,1)
    eig,U=np.linalg.eigh(base)
    sign=U@np.diag(np.sign(eig)*(abs(eig)>1e-12))@U.conj().T
    close(sign,sector(sign,2,D))
    G=np.sqrt(a*average(a)).sum()
    close(abs(eig).sum()/2,G)
    f,b=pair(x,y),pair(y,x)
    close(sum(abs(np.linalg.eigvalsh(f-b)))/2,abs(x-y)*G/2)
    close(np.trace(f@sign),G*(x-y)/2)
    close(np.trace(b@sign),-G*(x-y)/2)
    return G

def comparisons():
    def exchange(i,j):
        M=np.zeros((16,16))
        for k in range(16):
            l=k^(1<<i)^(1<<j)
            if k.bit_count()==l.bit_count():
                M[k,l]=1.
        return M
    def measure(x,y):
        S=np.kron(state(x),state(y))
        return sector(np.kron(S,S),4)
    for x,y in product(np.linspace(-.98,.98,13),repeat=2):
        R=measure(x,y)
        aa,bb,ab,cross=[np.trace(R@exchange(3-i,3-j)) for i,j in [(0,2),(1,3),(0,1),(0,3)]]
        close(cross,ab)
        close(2*(aa+bb-2*cross),(x-y)**2)
        close(2*(aa+bb-2*cross)/(1-2*ab)**2,((x-y)/(1-x*y))**2)
        if abs(x+y)<1e-9:
            close(R,measure(y,x))
    close(sector(np.kron(state(.8),state(.2)),2),sector(np.kron(state(.4),state(.4)),2))
    assert not np.allclose(measure(.8,.2),measure(.4,.4))
    print('169 two-visit magnitude tests passed. One-visit equilibrium mimic separated.')

def quartic():
    for n in range(2,257):
        z=[(i*(n-i))**4 for i in range(n+1)]
        Z=sum(z)
        assert Z*630==n**9+20*n**3-21*n>=n**9
        b=[i+j for i,j in zip([0]+z[:-1],z[1:]+[0])]
        assert b[0]+b[n]==2*(n-1)**4
        assert sum((2*z[i]-b[i])*i*(n-i) for i in range(n+1))==2*Z
        assert all(abs(2*x-y)<=16*n*n*isqrt(x) for x,y in zip(z[1:n],b[1:n]))
    print('255 integer checks of the fourth-power construction passed.')

if __name__=='__main__':
    marks()
    comparisons()
    quartic()
    print('D   one mark    joint gain    (D+1)^4 deficit')
    for D in (2,3,4,5,6,8,9,10,12,16,20,32,64):
        a=trial(D)
        lo,hi=certify(a)
        if D==9: assert hi<F(99,100)
        if D==10: assert lo>F(99,100)
        if D<=16:
            G=pairtest(a,.8,-.45)
            close(G,float(lo))
            pairtest(a,.9,.76)
        print('%2d  %.8f  %.8f   %.5f'%(D,cos(pi/(D+1)),float(lo),float(1-lo)*(D+1)**4))
    print('All joint gains bracketed to < 1e-11 in rational arithmetic before display rounding.')
