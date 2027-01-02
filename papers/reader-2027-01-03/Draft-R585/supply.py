"""R585. Charge, entropy and fresh-use simulation. Local arithmetic only."""
from math import log, pi, sqrt, sin, cos
import numpy as np

def H(x):
    return -sum(y*log(y) for y in (x,1-x) if y>0)
def entropy(probs):
    return -sum(v*log(v) for v in probs if v>0)
def argmax(f,lo=0,hi=1):
    t=(sqrt(5)-1)/2
    a=hi-(hi-lo)*t;b=lo+(hi-lo)*t
    for _ in range(80):
        if f(a)<f(b):
            lo=a;a=b;b=lo+(hi-lo)*t
        else:
            hi=b;b=a;a=hi-(hi-lo)*t
    return (lo+hi)/2

class Ladder:
    def __init__(self,r=.5,D=3,m=2,y=2.53270500,a=.41906256):
        M=np.zeros((2*D,2*D))
        for j in range(1,D):
            v=np.sqrt([a,1-a])
            ix=[D+j-1,j]
            M[np.ix_(ix,ix)]=(m*j-1)*np.eye(2)+np.outer(v,v)
        M[-1,-1]=m*D-1
        val,V=np.linalg.eigh(M)
        U=((V*np.exp(-1j*y*val))@V.T).reshape(2,D,2,D)
        sigma=r**np.arange(D);sigma/=sum(sigma)
        self.U,self.sigma=U,sigma
        self.p=p=np.sum(abs(U[0,:,1,:])**2*sigma)
        self.z=z=np.sum(abs(U[1,:,0,:])**2*sigma)
        self.c=c=abs(np.trace((U[0,:,0,:]*sigma)@U[1,:,1,:].conj().T))
        assert abs(z-p*r)<1e-12
        self.g=np.sqrt([(1-z),0])
        self.w=np.array([c/sqrt(1-z),sqrt(1-p-c*c/(1-z))])
        self.M0,self.M1=np.outer(self.g,self.g),np.outer(self.w,self.w)
    def law(self,u):
        p,z=self.p,self.z
        S=(1-u)*self.M0+u*self.M1
        return np.r_[u*p,(1-u)*z,np.linalg.eigvalsh(S)]
    def entropy(self,u):
        return entropy(self.law(u))
    def d(self,u):
        return self.p*u-self.z*(1-u)
    def score(self,b,a,u):
        q=(a+self.d(u))/b
        return b*H(q)-self.entropy(u) if 0<=q<=1 else -100

# Interval arithmetic with integer endpoints on a mesh 10^(-28).
from math import isqrt
from fractions import Fraction as Q
unit=10**28
class I:
    def __init__(self,lo,hi=None):
        self.l=lo;self.h=lo if hi is None else hi
        assert self.l<=self.h
    def __neg__(self):
        return I(-self.h,-self.l)
    def __add__(self,v):
        v=box(v)
        return I(self.l+v.l,self.h+v.h)
    __radd__=__add__
    def __sub__(self,v):
        return self+(-box(v))
    def __rsub__(self,v):
        return box(v)+(-self)
    def __mul__(self,v):
        v=box(v)
        p=[x*y for x in (self.l,self.h) for y in (v.l,v.h)]
        return I(min(p)//unit,-(-max(p)//unit))
    __rmul__=__mul__
    def __truediv__(self,v):
        v=box(v)
        assert v.l>0
        return self*I(unit*unit//v.h,-(-unit*unit//v.l))
    def __rtruediv__(self,v):
        return box(v)/self
    def sqrt(self):
        return I(isqrt(self.l*unit),1+isqrt(self.h*unit))
    def inside(self,a,b):
        assert self.l>box(a).h and self.h<box(b).l,(self.l/unit,self.h/unit,a,b)

def box(x):
    if isinstance(x,I):return x
    q=Q(x)
    return I((unit*q.numerator)//q.denominator,-((-unit*q.numerator)//q.denominator))

def odd_series(z):
    # 2 * atanh(z), |z| <= 1/3. Remainder after 34 terms < 10^-30.
    assert 3*max(abs(z.l),abs(z.h))<=unit+3
    val=box(0);p=z
    for i in range(34):
        val+=2*p/(2*i+1);p=p*z*z
    return val+I(-1,1)
LN2=odd_series(box(1)/3)

def lnpt(t):
    assert 0<t<=unit
    j=0
    while t*2<unit:
        t*=2;j+=1
    return -odd_series((1-I(t))/(1+I(t)))-j*LN2

def ln(x):
    return I(lnpt(x.l).l,lnpt(x.h).h)

def sinecos(y):
    assert y.l>0 and y.h<3*unit
    t=box(1);sn=box(0);cs=box(1)
    for i in range(1,43):
        t=t*y/i
        if i%2:sn+=(-1)**(i//2)*t
        else:cs+=(-1)**(i//2)*t
    # Remainders bounded by 3^43/43! < 10^-31.
    return sn+I(-1,1),cs+I(-1,1)

def ladder_box():
    dK=box(9)/7
    yl=box("2.5327049966");yr=box("2.5327049967")
    def tilt(y):
        U=1+y
        return U.sqrt()/(U.sqrt()+(U+dK*y).sqrt())
    def derivative(y):
        sn,cs=sinecos(y)
        k=1+dK*tilt(y)
        return k*(1-cs)-(1+k*y)*sn
    assert derivative(yl).h<0<derivative(yr).l
    y=I(yl.l,yr.h);a=tilt(y)
    def fi(k):
        if k==0:return (box(1),box(0))
        sn,cs=sinecos(y)
        u,v=fi(k-1)
        return (u*cs+v*sn,v*cs-u*sn)
    def g(k,a):
        a0,b0=fi(k);a1,b1=fi(k+1)
        return ((1-a)*a0+a*a1,(1-a)*b0+a*b1)
    x=w=box(0)
    for i,W in enumerate([4,2,1]):
        l,h=fi(0) if not i else g(2*i-1,1-a)
        v,b=fi(5) if i==2 else g(2*i+1,a)
        x+=W*(l*v+h*b)/7
        w+=W*(h*v-l*b)/7
    p=12*a*(1-a)*(1-sinecos(y)[1])/7
    c=(x*x+w*w).sqrt()
    return p,c

def bracket():
    p,c=ladder_box();z=p/2
    p.inside(".759",".760");c.inside(".263",".266")
    D=(1-p)*(1-z)-c*c
    def s(u):
        w=1-u
        t=1-z*w-p*u
        dt=z-p
        gap=(t*t-4*D*u*w).sqrt()
        dg=(t*dt-2*D*(1-2*u))/gap
        lam=(p*u,z*w,(t+gap)/2,(t-gap)/2)
        dlam=(p,-z,(dt+dg)/2,(dt-dg)/2)
        return -sum(x*ln(x) for x in lam),-sum(v*ln(x) for x,v in zip(lam,dlam))
    u0=box(".4588218");u1=box(".4588221")
    assert s(u0)[1].l>0>s(u1)[1].h
    u=I(u0.l,u1.h)
    b=s(u)[0]/LN2; a=b/2-p*u+z*(1-u)
    b.inside("1.7428","1.7430");a.inside(".7283",".7286")
    # Fisher comparison on 100 rational subintervals.
    p0,z0=Q(759,1000),Q(759,2000)
    P,Z,C=Q(760,1000),Q(380,1000),Q(266,1000)
    gaps=[]
    for i in range(100):
        l=Q(i,100);h=l+Q(1,100)
        t=1-p0*l-z0*(1-l)
        cost=p0/h+z0/(1-l)+((2-P-Z)**2-4*C*C)/t
        j=Q(1,2)-max(abs(h-Q(45,100)),abs(l-Q(47,100)))*(P+Z)/Q(174,100)
        assert j>0
        gaps.append(cost-(P+Z)**2/(Q(174,100)*j*(1-j)))
    assert min(gaps)>Q(14,100)
    print("Rational interval enclosure 1.7428<B<1.7430 and .7283<A<.7286")
    print("Curvature certificate, 100 intervals, smallest gap",f"{float(min(gaps)):.7f}")

def break_even():
    lo,hi=2.,3.
    for _ in range(64):
        y=(lo+hi)/2
        a=sqrt(1+y)/(sqrt(1+y)+sqrt(1+16*y/7))
        k=1+9*a/7
        if k*(1-cos(y))<(1+k*y)*sin(y):lo=y
        else:hi=y
    L=Ladder(y=y,a=a)
    return L,y,a

def collision(L):
    # Exact charge-conserving two-qubit dilation. Initial pair = 01.
    charge=np.array([x.bit_count() for x in range(8)])
    v=np.zeros((8,2),complex)
    gamma=np.trace((L.U[0,:,0,:]*L.sigma)@L.U[1,:,1,:].conj().T)
    v[4,0]=sqrt(L.z)
    v[1:3,0]=L.g
    v[3,1]=sqrt(L.p)
    v[5:7,1]=[gamma.conjugate()/sqrt(1-L.z),L.w[1]]
    U=np.zeros((8,8),complex)
    for j in range(4):
        sector=np.where(charge==j)[0]
        x=[i for i in [1,5] if i in sector]
        if not x:
            U[sector[0],sector[0]]=1
            continue
        V=v[sector,(j-1)].reshape(-1,1)
        W=np.linalg.qr(V,mode="complete")[0][:,1:]
        U[np.ix_(sector,x)]=V
        U[np.ix_(sector,[i for i in sector if i not in x])]=W
    assert np.linalg.norm(U@U.conj().T-np.eye(8))<1e-12
    assert np.linalg.norm(U*(charge[None,:]-charge[:,None]))<1e-12
    # A repeated collision followed by the same cyclic permutation.
    n=3;dim=4**n
    perm=[(x%4)*(dim//4)+x//4 for x in range(dim)]
    step=np.kron(U,np.eye(dim//4)).reshape(2,dim,2*dim)[:,perm,:].reshape(2*dim,2*dim)
    counter=np.array([x.bit_count() for x in range(2*dim)])
    assert np.linalg.norm(step*(counter[None,:]-counter[:,None]))<1e-12
    rng=np.random.default_rng(58507)
    basis=step.reshape(2,dim,2,dim)
    for _ in range(30):
        # Test feedback with a qubit memory, retaining arbitrary entanglement.
        vec=rng.normal(size=4)+1j*rng.normal(size=4);vec/=np.linalg.norm(vec)
        state=np.zeros((2,2,dim),complex)
        state[:,:,sum(4**i for i in range(n))]=vec.reshape(2,2)
        ref=np.outer(vec,vec.conj()).reshape(2,2,2,2)
        for i in range(n):
            state=np.einsum("abij,ikj->akb",basis,state)
            ref=np.einsum("ajit,t,iklm,bjlt->akbm",L.U,L.sigma,ref,L.U.conj())
            assert np.linalg.norm(ref-np.einsum("aki,bmi->akbm",state,state.conj()))<1e-12
            feed=np.linalg.qr(rng.normal(size=(4,4))+1j*rng.normal(size=(4,4)))[0]
            ref=(feed@ref.reshape(4,4)@feed.conj().T).reshape(2,2,2,2)
            state=(feed@state.reshape(4,dim)).reshape(2,2,dim)
    print("Exact pair dilation and cyclic supply, 30 coherent controls, 90 calls")

def slopes(L):
    # Verify pressure affine majorants and actual finite sector counts
    # for several noncommuting choices of the neutral eigenbasis.
    m0,m1=L.M0,L.M1
    assert np.linalg.norm(m0@m1-m1@m0)>1e-4
    S=0
    for beta in np.linspace(-1.5,1.5,31):
        u=argmax(lambda x:L.entropy(x)-beta*L.d(x))
        W=(1-u)*m0+u*m1
        eig,P=np.linalg.eigh(W)
        eig=np.r_[u*L.p,(1-u)*L.z,eig]
        cost=-np.log(eig)-beta*np.array([1,-1,0,0])
        G=L.entropy(u)-beta*L.d(u)
        for x in np.linspace(0,1,51):
            probs=np.r_[x*L.p,(1-x)*L.z,np.diag(P.T@((1-x)*m0+x*m1)@P)]
            assert probs@cost<G+2e-6
            S+=1
        for j in range(1,8):
            z=np.arange(4**j)
            strings=(z[:,None]//4**np.arange(j))%4
            keep=cost[strings].sum(axis=1)<=j*G+.5
            q=np.array([1,-1,0,0])[strings].sum(axis=1)
            for k in range(-j,j+1):
                count=np.count_nonzero(keep&(q==k))
                if count:assert log(count)<=j*G+.5+beta*k+1e-9
    print("Conditional cost inequalities",S,"and sector counts",31*63)

def main():
    L,y,a=break_even()
    u=argmax(L.entropy)
    b=L.entropy(u)/log(2)
    A=b/2-L.d(u)
    print("Efficiency point y, a, p, z, |gamma|")
    print(*(f"{x:.8f}" for x in [y,a,L.p,L.z,L.c]))
    print("u*, s(u*) in nats, B and A per use")
    print(*(f"{x:.6f}" for x in [u,L.entropy(u),b,A]))
    assert min(L.score(b,A,x) for x in np.linspace(0,1,2049))>=-1e-10
    bracket()
    collision(L)
    slopes(L)
    M=Ladder(.99,8,2,pi,.5)
    assert M.p+M.z>1.70 and 1+H(.85)/log(2)<1.61
    print("Charge span exceeds entropy ceiling",f"{M.p+M.z:.5f}",f"{1+H(.85)/log(2):.5f}")
    print("PASS")

if __name__=="__main__":main()
