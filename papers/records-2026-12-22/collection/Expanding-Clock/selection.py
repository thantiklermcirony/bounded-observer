"""Pressureless three-level test and signed-current certificates for Selection.md."""
from fractions import Fraction as F
from math import isqrt

S=10**22

def ceil(p,q):
    return -(-p//q)

def root(p,q):
    n=isqrt(p*S*S//q)
    return n,n+1

def law(x,y):
    # x/y = E/(b v) in (0,2]. All values in units of 1/S.
    assert 0<x<=2*y
    r=root(x,y)
    # Bounded density G/b = p^2/(1+p^2/4).
    sat=root(4*x,4*y-x)
    # Higher gradient G/b = p^2+p^4.
    a,b=root(y+4*x,y)
    quartic=root(2*x*S,y*(S+b))[0],root(2*x*S,y*(S+a))[1]
    # Nearest-neighbour G/b = 4 sin^2(p/2). Series for 2 asin(sqrt(x/y)/2).
    lo,hi=0,0
    u,v=r
    for j in range(44):
        lo+=u
        hi+=v
        p,q=(2*j+1)**2*x,(2*j+2)*(2*j+3)*4*y
        u,v=u*p//q,ceil(v*p,q)
    # Every term ratio <= 1/2. v is an upper bound for the next term.
    return r,sat,quartic,(lo,hi+2*v)

def show(q):
    a,b=q
    return a*10**6//S,ceil(b*10**6,S)

def phase(mult,n):
    lo,hi=[0]*4,[0]*4
    for i in range(n+1):
        # v = 1+3i/n, E/b = mult/8.
        row=law(mult*n,8*(n+3*i))
        for j,(u,v) in enumerate(row):
            if i>0:lo[j]+=u  # decreasing in v, right endpoint
            if i<n:hi[j]+=v
    return [(3*u//n,ceil(3*v,n)) for u,v in zip(lo,hi,strict=True)]

def balance(a,b,c):
    return (2*a[0]-3*b[1]+c[0],2*a[1]-3*b[0]+c[1])

def triangle(G,d,p,q):
    # Exact determinant of columns 1, J(.,p), J(.,-p) at p,-p,q.
    w=G(q)-G(p)
    A,B=w/(q-p),w/(q+p)
    det=d*(A-B-d)  # sign checked by direct expansion
    assert (q*q-p*p)*(A-B)==2*p*w
    return det

def certificates():
    p,q=F(1),F(2)
    assert triangle(lambda z:z*z,2*p,p,q)==0
    assert triangle(lambda z:z*z+z**4,2*p+4*p**3,p,q)==36
    assert triangle(lambda z:4*z*z/(4+z*z),32*p/(4+p*p)**2,p,q)==-F(384,625)
    # Two amplitudes (1,-2/3) in modes k=1 and 2.
    u,v=F(1),-F(2,3)
    current=2*(u+v)*(p*u+q*v)
    assert current==-F(2,9)
    print("current determinant 0, 36, -384/625; two-mode flux -2/9 (b=1)")
    # Local lattice current at a cut, R=2, coefficient t2 nonzero.
    # Rows 0,-1 on the left, columns 1,2 on the right.
    t1,t2=5,-1
    assert t1*0-t2*t2==-1
    # The quartic family G_h = u_h + u_h^2, eta=1.
    for j in [1,2,4,8,16,32,64]:
        h=F(1,j)
        t1,t2=j*j+4*j**4,-j**4
        assert t1*h*h+4*t2*h*h==1
        assert abs(t1)*h*h+4*abs(t2)*h*h==1+8*j*j
        # Identity using r=sin^2(hp/2), sin^2(hp)=4r(1-r).
        for i in range(21):
            r=F(i,20)
            u=4*r*j*j
            assert 4*t1*r+16*t2*r*(1-r)==u+u*u
    print("quartic stencil calibration = 1, absolute sum = 1+8/h^2, checked at seven widths")

def meter():
    # With pi>3+1/16, sin(x) >= sin(1/16) on [1/16,3].
    x=F(1,16)
    lower=(x-x**3/6)**2
    assert lower>F(3,1000)
    err=F(1,10**6)
    ratio=4*err/(F(2,1000)-2*err)
    assert 18*ratio**2<F(9,1000)**2
    total=F(3,200)+F(9,1000)
    d=F(94612,10**6)
    assert d-d**3/24>F(9,100)>2*total
    assert all(v<S for u,v in law(3,4))
    print("readout efficiency >0.003, ramp plus sampling chord error <0.024 under stated tolerance")

if __name__=="__main__":
    meter()
    certificates()
    n=4096
    # Positive-link lower bound at t_1=b, h=eta=1, E=b/8, volumes 1..4.
    pi_hi=F(22,7)
    sqrt_hi=F(1415,1000)
    lower=14*(1-pi_hi**2/16)/(16*sqrt_hi*pi_hi**3)
    assert lower>F(76,10000)
    print("positive-link lower bound for cosine example exceeds 0.0076 radians")
    print("1,4,16 phases and closure residual in millionths of one radian")
    terms=list(zip(*(phase(mult,n) for mult in (1,4,16)),strict=True))
    for i,(name,(a,b,c)) in enumerate(zip(["quadratic","saturating","quartic","cosine"],terms,strict=True)):
        R=balance(a,b,c)
        print(name,show(a),show(b),show(c),show(R))
        if i==0:assert R[0]<=0<=R[1]
        if i==2:assert R[1]<0
        if i in (1,3):assert R[0]>0
        if i==3:assert R[0]>lower*S
        assert max(map(abs,R))<S
