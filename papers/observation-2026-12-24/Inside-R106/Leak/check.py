"""Integer interval proof for two mutually exclusive profiles.
No data, numerical libraries, special floating point functions or downloads.
"""
S=10**24
class I:
    def __init__(self,a,b=None):
        self.a,self.b=a,a if b is None else b
        assert self.a<=self.b
    @classmethod
    def of(cls,x):
        if isinstance(x,I):return x
        assert isinstance(x,int)
        return cls(x*S)
    def __add__(l,r):
        r=I.of(r)
        return I(l.a+r.a,l.b+r.b)
    __radd__=__add__
    def __neg__(l):return I(-l.b,-l.a)
    def __sub__(l,r):return l+-I.of(r)
    def __rsub__(l,r):return -l+r
    def __mul__(l,r):
        r=I.of(r)
        q=(l.a*r.a,l.a*r.b,l.b*r.a,l.b*r.b)
        return I(min(q)//S,-(-max(q)//S))
    __rmul__=__mul__
    def inv(l):
        assert l.a>0
        return I(S*S//l.b,-(-S*S//l.a))
    def __truediv__(l,r):return l*I.of(r).inv()
    def __rtruediv__(l,r):return r*l.inv()
    def __repr__(v):
        def show(x):return ("-" if x<0 else "")+str(abs(x)//10**7)+"."+str(abs(x)%10**7).zfill(7)
        return "["+show(v.a//10**17)+","+show(-(-v.b//10**17))+"]"
def hull(a,b):return I(min(a.a,b.a),max(a.b,b.b))
def mag(a):return max(abs(a.a),abs(a.b))
def smaller(a):return max(0,a.a,-a.b)
Z=I.of(0); U=I.of(1)
def cubert(n,d):
    l,r=0,2*S
    assert 8*d>n>0
    while r-l>1:
        m=(l+r)//2
        if m**3*d<=n*S**3:l=m
        else:r=m
    return I(l,r)
def atan_small(x):
    assert mag(x)<=S//5+1
    t=v=x
    for j in range(1,20):
        t=-t*x*x
        v=v+t/(2*j+1)
    return v+I(-1,1) # alternating tail at 1/5 is below 10^-24
pi=16*atan_small(U/5)-4*atan_small(U/239)
assert pi.a>314*S//100 and pi.b<315*S//100

def exp(x):
    assert mag(x)<=S//10
    t=v=U
    for j in range(1,20):
        t=t*x/j
        v=v+t
    return v+I(-1,1)
def cos_sin(x):
    assert mag(x)<=2*S
    t=v=U
    u=y=x
    for j in range(1,18):
        t=-t*x*x/((2*j-1)*(2*j))
        u=-u*x*x/((2*j)*(2*j+1))
        v=v+t
        y=y+u
    return v+I(-1,1),y+I(-1,1)

def dot(L,R):
    a,b,c,d=L
    e,f,g,h=R
    return (a*e+b*g,a*f+b*h,c*e+d*g,c*f+d*h)
def rot(x):
    c,s=cos_sin(x)
    return c,s,-s,c
eye=(U,Z,Z,U)
r=cubert(4,1)
gain=2*pi/((r+1/r)*cubert(25,16)-2)
def times(N):
    # cos^4(pi t/(2w)) = sin^4(pi i/N) on the grid.
    assert N%2==0
    sc,ss=cos_sin(pi/N)
    c,s=U,Z
    a=exp(-U/30)/(2*r)
    da=exp(U/(15*N))
    nodes=[];speed=[]
    for i in range(N+1):
        speed.append(a);a=a*da
        if i<=N//2:
            if i==N//2:assert s.a<=S<=s.b
            nodes.append((80*U/3)*s*s*s*s)
            c,s=sc*c-ss*s,ss*c+sc*s
    return speed,nodes+nodes[-2::-1]
def step(b,d):
    # Integral enclosures b,d of the two nonnegative off-diagonal sizes.
    p=b*d
    assert b.a>=0 and d.a>=0 and 2*p.b<S
    # Bound all ordered terms starting at second (diagonal) or third
    # (off-diagonal) order by the absolute geometric tail.
    rad=p/(1-p)
    diag=U+I(-rad.b,rad.b)
    return diag,b*diag,-d*diag,diag

def calc(N,mult,delta,g0,g1):
    k=pi*mult/2*exp(-2*delta/3)
    speed,nodes=times(N)
    source=(r,2,1/r)
    periods=(1/r,U,r)
    maps=[eye,eye]
    alltimes=2*S*S
    scale=k/(10*N)
    for j in range(3):
        c=periods[j];j0=j%2
        gl,gr=g0[j],g1[j]
        strength=gain*source[j]*hull(exp(gl),exp(gr))
        f=eye
        for i in range(N):
            z=hull(nodes[i],nodes[i+1])
            q=U+strength*z
            t=scale*c*hull(speed[i],speed[i+1])
            gstep=step(t*q,t/q)
            prefix=dot(dot(tuple(hull(val,z) for val,z in zip(gstep,eye)), f),maps[j0])
            alltimes=max(alltimes,sum(mag(z)**2 for z in prefix))
            f=dot(gstep,f)
        maps[j0]=dot(f,maps[j0])
        maps[1-j0]=dot(rot(k*3*c*(speed[-1]-speed[0])/2),maps[1-j0])
        if j!=2:
            gap=k*3*(periods[j+1]*speed[0]-c*speed[-1])/2
            maps=[dot(rot(gap),m) for m in maps]
    a,b,c,d=maps[0];e,f,g,h=maps[1]
    for M in maps:
        i,j,k,l=M
        det=i*l-j*k
        assert det.a<=S<=det.b
    A,B,C,D=dot((h,-f,-g,e),maps[0])
    x,y=(A-D)/2,(B+C)/2
    print("relative beta real and imaginary intervals",x,y)
    lo=smaller(x)**2+smaller(y)**2
    hi=mag(x)**2+mag(y)**2
    nmax=max(sum(mag(z)**2 for z in M) for M in maps)
    print("relative number",I(lo//S,-(-hi//S)),"max Frobenius squared upper",(nmax//S**2)+1)
    print("Squared Frobenius norm throughout below",1+alltimes//S**2)
    assert max(nmax,alltimes)<132*S*S
    for jj,(i,j,k,l) in enumerate(maps):
        x,y=(i-l)/2,(j+k)/2
        z0=smaller(x)**2+smaller(y)**2
        z1=mag(x)**2+mag(y)**2
        print("arm number range",I(z0//S,-(-z1//S)))
        if mult.a==91*S//128:
            if jj==0:assert z1*25 < S**2
            else:assert z0>14*S**2
    return lo,hi
N=4096
clean=[Z]*3

g=18*U/1000
print("Aligned arms")
lo,hi=calc(N,U,Z,clean,clean)
assert lo>1000*S*S and hi<1050*S*S
print("All offsets and gains together")
lo,hi=calc(N,U,I(-6*S//1000,6*S//1000),[-g]*3,[g]*3)
assert lo>800*S*S and hi<1300*S*S
print("Long mode for q=2^36, k=6 pi")
lo,hi=calc(N,3*U/1024,Z,clean,clean)
print('precise power times 10^12',I(lo*10**12//S,-(-hi*10**12//S)))
assert lo*10**9>2*S*S and hi*10**9<9*S*S
print("Number test band")
lo,hi=calc(N,91*U/128,I(-6*S//1000,6*S//1000),[-g]*3,[g]*3)
assert lo>10*S*S
from fractions import Fraction as Q
miss=(20*Q(1,25)**3+15*Q(1,15)**4)/2
assert miss+Q(1,10**6)<Q(1,1000)
assert (1+Q(1,11**3))/2+Q(1,10**6)<Q(501,1000)
print("Six-pair count error upper",miss,"before finite corrections")
print("PASS")
