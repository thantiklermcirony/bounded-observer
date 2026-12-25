"""Frequency-blind travel and exact algebraic controls for R169."""
import numpy as np
from fractions import Fraction as F
from itertools import combinations
from math import sqrt,pi
rng=np.random.default_rng(169)
I=np.eye(2,dtype=complex)
X=np.array([[0,1],[1,0]],complex)
Y=np.array([[0,-1j],[1j,0]],complex)
Z=np.diag([1.,-1.]).astype(complex)
K=np.kron
ga=np.array([K(X,X),K(X,Y),K(X,Z),K(Z,I)])
def tr(a):return np.trace(a).real/len(a)
def cen(a):return a-tr(a)*np.eye(len(a))
def ip(a,b):return tr(a@b)
def jordan(a,b):return (a@b+b@a)*.5
def herm(d):
    a=rng.normal(size=(d,d))+1j*rng.normal(size=(d,d))
    return (a+a.T.conjugate())/(2*d)**.5
def avg(h,j,t):
    e,v=np.linalg.eigh(h)
    a=(e[:,None]-e[None,:])*t/2
    m=(v.T.conj()@j@v)*np.exp(1j*a)*np.sinc(a/pi)
    return v@m@v.T.conj()
def close(a,b,tol=1e-8):
    assert abs(a-b)<tol*(1+abs(a)+abs(b)),(a,b)
def probe(b,axes):
    y=[*axes,*[u+v for u,v in combinations(axes,2)]]
    e=[0.,0.]
    f=[0.,0.]
    d2=c2=x=0.
    s=cen(b@b)
    for a in y:
        t=cen(jordan(a,b))
        d=cen(a@a)
        d2+=ip(d,d)
        c2+=ip(t,t)
        x+=ip(s,d)
        for i,r in enumerate([1.,2.]):
            for sign in [-1,1]:
                h=b+sign*r*a
                j=jordan(h,a)
                z=cen(h@h)
                duration=10**rng.uniform(-2,3)
                g=avg(h,j,duration)
                close(tr(g),tr(j))
                close(ip(z,g),ip(z,j))
                e[i]+=sign*ip(z,g)
                f[i]+=ip(z,z)-ip(s,s)
    close(e[1]-2*e[0],12*d2)
    close(f[1]-4*f[0],24*d2)
    close(e[0],4*c2+2*x+2*d2)
    close(f[0],8*c2+4*x+2*d2)
    return d2,c2,e,f

def run():
    for d in [2,3,4,6]:
        for _ in range(12):probe(herm(d),[herm(d) for _ in range(3)])
    print('48 random Hermitian pencils. 1152 independently timed covariance and static checks.')
    # Two masses, shared oblique form, shifted momentum origin.
    mix=np.array([[1,2,0],[0,2,1],[0,0,3]],float)
    a=np.einsum("ij,jab->iab",mix,ga[:3])
    axes=np.array([K(I,M) for M in a])
    b=K(np.diag([1.,4.]),ga[3])+.3*axes[0]-.7*axes[2]
    ans=probe(b,axes)
    assert max(abs(x) for x in [*ans[:2],*ans[2],*ans[3]])<1e-8
    G=np.array([[ip(x,y) for y in axes] for x in axes])
    assert np.allclose(G,mix@mix.T)
    offset=-np.linalg.solve(G,[ip(b,x) for x in axes])
    for _ in range(100):
        p=rng.normal(size=3)
        h=b+np.einsum('i,ijk->jk',offset+p,axes)
        m=b+np.einsum('i,ijk->jk',offset,axes)
        assert np.allclose(h@h,m@m+(p@G@p)*np.eye(8))
    print('Oblique Gram',G.astype(int).tolist(),'offset',np.round(offset,3).tolist())
    # Rotation multiplet in Hybrid. Along any axis the eigenvalues are -6,-2,2,6.
    one=probe(np.zeros((4,4)),[np.diag([-6.,-2.,2.,6.])])
    assert one[0]==256 and one[1]==0
    print('Hybrid single direction. Slope-square variance 256 and normalized spread 0.64.')
    # A missing oblique line. Each coordinate square is scalar.
    ax=[K(I,X),K(Z,X),K(I,Y)]
    assert all(probe(np.zeros((4,4)),[a])[0]==0 for a in ax)
    assert probe(np.zeros((4,4)),ax)[0]==4
    print('Three coordinate tests pass, one mixed direction has defect 4.')
    # A second test sees a linear term even when d2 vanishes.
    cc=probe(np.diag([1.,-1.,-1.,1.]),[K(I,Z)])
    assert cc[0]==0 and cc[1]==1
    print('Slope test alone misses the displaced mass shells.')
    for r in [-1,0,1,2]:
        k=F(r*(r*r-1),4)
        assert (k==0)==(r!=2)
    print('Three zeros of the current covariance at -1,0,1 with k(2)=3/2.')
    # Sharp quarter power. Equal and opposite velocity offsets.
    for d in [1/4,1/16,1/64,1/256]:
        v=np.sqrt([1+d,1-d])
        t=sqrt(d/2)
        B=K(np.diag([t,-t]/v),X)+K(np.diag(np.sqrt([1.,3.]-(t/v)**2)),Z)
        D,C,r,_=probe(B,[K(np.diag(v),X)])
        close(D,d*d);close(C,d/2);close(r[0],2*d*d);close(r[1],16*d*d)
    print('Four sharpness checks. Linear coefficient norm scales as error^(1/4).')
    # Single-duration alias of the entire averaged current at two settings.
    z=(3+sqrt(13))/2
    c=sqrt(z)
    b0=2*(c+1/(2*c))
    tau=pi/sqrt(1+1/(4*z))
    for r in [-c,-1/(2*c)]:
        h=(r+b0)*I+X+r*Z
        j=jordan(h,I+Z)
        assert ip(cen(j),cen(j))>1
        assert np.linalg.norm(cen(avg(h,j,tau)))<1e-12
        assert np.linalg.norm(cen(avg(h,j,tau*sqrt(2))))>.01
    print('Two scalar averaged currents at one duration conceal a non-scalar slope square.')
    print('PASS. Synthetic matrix comparisons and controls.')
if __name__=='__main__':run()
