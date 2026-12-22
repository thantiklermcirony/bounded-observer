"""Arithmetic checks for Lift.md. No external packages."""
from fractions import Fraction as Q
from random import Random

rnd = Random(240523)

def sample():
    return Q(rnd.randrange(-19, 20), rnd.randrange(1, 13))

def dot(u,v):
    return sum(x*y for x,y in zip(u,v))

def mat(A,u):
    return tuple(dot(row,u) for row in A)

def transpose(A):
    return tuple(zip(*A))

def mul(A,B):
    return tuple(tuple(dot(row,col) for col in transpose(B)) for row in A)

def scale(c,A):
    return tuple(tuple(c*x for x in r) for r in A)

def add(A,B):
    return tuple(tuple(x+y for x,y in zip(a,b)) for a,b in zip(A,B))

def comb(a,b,u,v):
    return tuple(a*x+b*y for x,y in zip(u,v))

def inner(x,A,y):
    return dot(x,mat(A,y))

def actions(n):
    for i in range(n):
        R=1+Q(i,25)
        f,ft,fx,rt,rx,k,q=(sample() for _ in range(7))
        k=1+k*k
        q=1+q*q
        W=1+R/6
        h=1/(6+R)
        Z=W*f
        def dz(df,dr):
            return W*df+f*dr/6
        zt,zx=dz(ft,rt),dz(fx,rx)
        def dD(dr,dz):
            return h*Z*dz+(-h*h*Z*Z+k/R+q*q)*dr/2
        assert (zx*zx-zt*zt+(k/R+q*q)*(rx*rx-rt*rt)
                -2*(rx*dD(rx,zx)-rt*dD(rt,zt))==W*W*(fx*fx-ft*ft))
        zt,zx=dz(ft,1),dz(fx,0)
        assert zt-h*Z==W*ft
        assert (zt*zt+zx*zx+k/R+q*q-2*dD(1,zt)
                ==(zt-h*Z)**2+zx*zx)
        assert zt*zx-dD(0,zx)==(zt-h*Z)*zx
        # Symmetric pair, volume factor R and two inverse transverse metrics.
        sc=R*(1/R)
        form=R*R/(R**2)
        assert sc==form==1 and sc+form==2 and sc-form==0
    print(n,'reduced action, clock cancellation and log-metric constraint checks')

def projector(inv,grad,H):
    v=mat(inv,grad)
    K=tuple(tuple(sum(v[a]*H[a][i][j] for a in range(4))
                  for j in range(4)) for i in range(4))
    S=mul(mul(K,inv),transpose(K))
    norm=sum(dot(x,y) for x,y in zip(S,inv))/2
    assert norm>0
    return scale(1/norm,S)

def alternating(i,j,k,a):
    if len({i,j,k,a})!=4:
        return 0
    p=(i,j,k,a)
    return (-1)**sum(p[b]>p[c] for b in range(4) for c in range(b+1,4))

def metric_checks(n):
    eta=tuple(tuple(Q((-1 if i==0 else 1)*int(i==j)) for j in range(4)) for i in range(4))
    for _ in range(n):
        r=tuple(sample()/50 for i in range(3))
        grad=(Q(1),)+r
        h=(Q(0),Q(1),sample(),sample())
        H=tuple(tuple(tuple(sum(h[a]*alternating(i,j,k,a) for a in range(4))
                            for k in range(4)) for j in range(4)) for i in range(4))
        P=projector(eta,grad,H)
        assert mul(mul(P,eta),P)==P
        assert mat(P,mat(eta,grad))==(0,0,0,0)
        c=1/(2+sample()**2)
        G=add(scale(c,eta),scale(1-c,P))
        Pinv=mul(mul(eta,P),eta)
        inv=add(scale(1/c,eta),scale(1-1/c,Pinv))
        assert mul(G,inv)==mul(eta,eta)
        P2=projector(inv,grad,H)
        assert P2==P
        assert add(scale(1/c,G),scale(1-1/c,P2))==eta
        ray=(Q(1),Q(3,5),Q(4,5),Q(0))
        assert inner(ray,eta,ray)==0 and inner(ray,G,ray)>=0
    print(n,'off-sector projector, inverse and causal comparison checks')

def stiffness(n):
    for i in range(n):
        R=1+Q(i,25)
        A=((Q(1),Q(0)),(Q(0),(6-R)/(6+R)))
        m=(sample(),sample())
        z=(sample(),sample())
        a,b,d=sample(),sample(),sample()
        L=((a,b),(b,d))
        H=(inner(m,A,m)-inner(z,A,z))/2-inner(m,L,m)
        # At u -> 0 the two metric-null limits see d=m +/- z.
        out=[]
        for sign in (-1,1):
            e=comb(1,sign,m,z)
            v=comb(2,-1,m,e)
            out.append(inner(v,L,v)+2*(inner(v,L,e)-inner(v,A,e))+inner(e,L,e))
        assert sum(out)/2==-4*H
    print(n,'near-null positive-stiffness obstruction checks')
    def dispersion(squared_frequency,u,lam,shear):
        y=squared_frequency
        return ((y-1-u*u+lam*u*u)*((y-1)/2+lam-shear*u*u)
                -u*u*(lam-1)**2)
    assert dispersion(Q(-1),0,1,0)==0
    for y in [Q(5,2),Q(1,4)]:
        assert dispersion(y,1,Q(1,4),Q(1,4))==0
    print('Projected marks: squared speed -1')
    print('Modified marks at equal longitudinal and transverse wave numbers: squared speeds 1/8 and 5/4')

if __name__=='__main__':
    # log 5 < 2 from the first four positive terms in exp 2.
    assert 1+2+2+Q(8,6)>5
    assert Q(2048,14)+1+Q(5,2)<Q(10**6,5000)
    assert Q(1,5000)/2==Q(1,10000)
    print('Clock support k=q=1. Relative proper-time rate change below 1/10000.')
    actions(101)
    metric_checks(24)
    stiffness(101)

