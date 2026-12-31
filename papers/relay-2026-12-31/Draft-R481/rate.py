"""Exact certificates for uniform 26-age recovery with a two-level clock."""
from fractions import Fraction as F
from math import isqrt
from pathlib import Path
import os
import sys

sys.dont_write_bytecode = True
for name in ("OPENBLAS_NUM_THREADS","MKL_NUM_THREADS","OMP_NUM_THREADS"):
    os.environ[name] = "1"
import numpy as np

root=Path(__file__).resolve().parent.parent
sys.path.insert(0,str(next(root/name for name in ('Draft-R480','R480-probe')
                           if (root/name/'best.py').is_file())))
from best import coordinates
from turn import block,channel,eye,pairmul,solve,zeros

# Fixed candidate primal and dual matrices. Every inequality is checked below.
cases=[
 (1,0,(15,14),[10506924362,10503578614,-2016174628,1899568670,
    7119342638,4999378866,10668789635,5976816816,2422693847,4894644777,
    5814266767,-2430545627,3153756568,2384776369,-1526656175,2147793251,
    -2835857954,5300512221,39920909,-3994031237]),
 (0,1,(15,54),[12977956358,8216388890,-6709215792,2138573488,
    2254033971,1989319587,5999390743,9870845337,-811860020,-756259264,
    4195082030,-2593978733,-2046847081,-1552848161,1766282287,-3200853175,
    189259684,2242695271,-3770650536,7456464038]),
 (1,1,(14,15),[3768413943,12896048470,-6960881611,379178141,
    336137487,10014420491,5368535330,4807915105,-1576986290,-1098135390,
    109705899,2993391652,3018564927,-3273736384,-937729376,773734219,
    -1266524820,-6693457749,6247939606,3885114180])]

def history(s,t):
    (a,b),d,_,_,J,_=channel(3,4)
    assert d==24
    W=(a,b)
    v=s*J[:,:2],-t*J[:,2:]
    mats=[]
    x,y=1,0
    for tick in range(26):
        r,i=v
        u=13**tick
        mats.append((np.vstack([u*r,x*r-y*i]),np.vstack([u*i,y*r+x*i])))
        v=pairmul(W,v)
        x,y=5*x-12*y,5*y+12*x
    return tuple(np.hstack(cols) for cols in zip(*mats))


def rules(T):
    u,v=T[:,::2],T[:,1::2]
    z0=np.zeros_like(u)
    C=np.block([[v,z0,u],[z0,u,-v]])
    return C.reshape((80,3,26)).transpose(2,1,0).reshape(78,80)


# Trial common denominators by the Euclidean algorithm.
def recover(a,m):
    u,v=0,1
    r,s=m,a
    while s*s>m:
        q,w=divmod(r,s)
        r,s=s,w
        u,v=v,u-q*v
    return abs(v)

def basis(T,pair):
    C=block(tuple(rules(x) for x in T))
    free=list(pair)+[i+80 for i in pair]
    co=[i for i in range(160) if i not in free]
    M=C[:,co]
    b=-C[:,free[:2]]
    n=len(M)
    # Find a modular inverse, then lift two right sides 500 digits.
    p=100000007
    assert n*p*p<2**63
    L=np.hstack([M%p,eye(n)]).astype(np.int64)
    for i in range(n):
        j=next(j for j in range(i,n) if L[j,i])
        L[[i,j]]=L[[j,i]]
        L[i]=L[i]*pow(int(L[i,i]),-1,p)%p
        factors=L[:,i:i+1].copy()
        factors[i]=0
        L=(L-factors*L[i])%p
    inv=L[:,n:]
    assert (M@inv.astype(object)%p==eye(n)).all()
    digits=np.zeros_like(b)
    m=1
    for j in range(500):
        a=(inv@(b%p).astype(np.int64)%p).astype(object)
        b=(b-M@a)//p
        digits+=m*a
        m*=p
    d=1
    for u in digits.flat:
        r=u*d%m
        if min(r,m-r).bit_length()>m.bit_length()//2:
            d*=recover(r,m)
    K=zeros(160,2)
    K[co]=(digits*d+m//2)%m-m//2
    K[free[:2]]=eye(2)*d
    assert d>0 and (C@K==0).all()
    assert (K[free]==np.vstack((eye(2)*d,zeros(2,2)))).all()
    return (K[:80].T.reshape(4,40),K[80:].T.reshape(4,40)),d

def unpack(values):
    n=isqrt(len(values))
    a=np.diag(np.array(values[:n],object))
    b=zeros(n,n)
    i,j=np.triu_indices(n,1)
    h=(n*n+n)//2
    a[i,j]=a[j,i]=values[n:h]
    b[i,j]=values[h:]
    b[j,i]=-b[i,j]
    return block((a,b))

def positive(A):
    # Fraction-free symmetric elimination with strictly positive pivots.
    assert (A.T==A).all()
    d=1
    while len(A):
        v=A[0,0]
        assert v>0
        W=v*A[1:,1:]-A[1:,0:1]@A[0:1,1:]
        assert (W%d==0).all()
        A=W//d
        d=v

def interval(a,b=None):
    if b is None:
        b=a
    assert 0<a<=b<=1
    return (int(a*10**12),int(-(-b*10**12//1)))

def check(s,t,pair,values):
    T=history(s,t)
    K,d=basis(T,pair)
    H,w=coordinates()
    assert w==120**2
    inv,h=solve(H,eye(20))
    L=block(K)
    G=10*L@np.kron(eye(4),inv)@L.T
    gd=d*d*h
    # Bracket the normalized Gram matrix using symmetric integer rounding.
    u=10**18
    R=(u*G+gd//2)//gd
    assert (abs(R*gd-u*G)*2<=gd).all()
    lo=R-4*eye(8)
    hi=R+4*eye(8)
    positive(lo)
    Alo,dl=solve(hi,u*eye(8))
    Ahi,dh=solve(lo,u*eye(8))
    q=10**10
    X=(q-100)*unpack(values[:4])+3*q*eye(4)
    xd=q*q
    Y=unpack(values[4:])+100*eye(8)
    positive(X)
    positive(Y)
    positive(Alo*xd-dl*np.kron(X,eye(2)))
    # Restore time denominators. The two arrays carry the clock components.
    scales=np.array([1560**(25-j//2) for j in range(52)],object)
    a,b=[pairmul(tuple(v[:,j:j+20] for v in K),tuple(v[j:j+20]*scales for v in T))
         for j in (0,20)]
    norm=16*(s*s+5*t*t)*(d*1560**25)**2
    total=[r+v for r,v in zip(a,b)]
    for r in total:
        assert (r[::2,::2]==r[1::2,1::2]).all()
        assert not r[1::2,::2].any() and not r[::2,1::2].any()
    g=block(tuple(r[::2,::2] for r in total))
    B=10000*g@g.T
    bd=26*norm
    Ytr=Y[::2,::2]+Y[1::2,1::2]
    positive(Ytr*bd-B*q)
    low=F(int(np.trace(X@B)),2*xd*bd*1000)
    high=F(int(np.trace(Y@Ahi)),2*q*dh*1000)
    assert 0<=high-low<F(2,10**9)
    print("spin",s,t,"free",pair,"optimum",interval(low,high))
    # Aggregate Bell flag probability and unnormalized overlap.
    def bell(r,i,f):
        M=block(tuple(v.reshape(2,2,26,2).transpose(0,2,1,3).reshape(2,104)
                      for v in (r,i)))
        tr=M[:,::4]+M[:,3::4]
        den=xd*26*norm*f**2
        return (F(10*int(np.trace(X@M@M.T)),4*den),
                F(10*int(np.trace(X@tr@tr.T)),8*den))
    assert bell(*total,1)==(low,low)
    flip=bell(*(v-r for v,r in zip(a,b)),1)
    dirty=tuple((999*low+v)/1000 for v in flip)
    assert 3999999**2+4000**2==4000001**2
    x,y=1,0
    phase=[]
    for j in range(26):
        phase.extend([(x*4000001**(25-j),y*4000001**(25-j))]*2)
        x,y=3999999*x-4000*y,4000*x+3999999*y
    x,y=np.array(phase,object).T
    f=4000001**25
    offset=bell(f*a[0]+x*b[0]-y*b[1],f*a[1]+y*b[0]+x*b[1],f)
    for label,(p,o) in [('flip mixture',dirty),('phase drift',offset)]:
        print(label,"flag",interval(p),"conditional Bell fidelity",interval(o/p))

if __name__=='__main__':
    if not __debug__:
        raise RuntimeError('Enable assertions')
    print('Outward integer bounds in units of 10^-12')
    for case in cases:
        check(*case)

