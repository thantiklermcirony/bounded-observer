"""Outgoing pulse and massive detector array. Python 3.12 standard library."""
from decimal import Decimal as D, getcontext
from fractions import Fraction as Q
from math import isqrt, log
from random import Random
getcontext().prec=68
def same(a,b,eps='1e-53'):
    assert abs(a-b)<D(eps),(a,b)
def send(r,R,y,F,G):
    x=(1-r/R+r/R*y*y).sqrt()
    z=y+G*F/r
    t=(1-r/R+r/R*z*z).sqrt()
    return R*(t-x)/G
def fit(p,c=None):
    # A-B*v-C*F*v^2=-F. Fit C as well if no radius ratio is supplied.
    u=[(f,x/f,x*x/f) for f,x in p]
    f,v,w=u[0]
    def row(i):
        h,t,l=u[i]
        return t-v,l-w,h-f
    a,b,d=row(1)
    if c is None:
        e,g,h=row(2)
        c=(h*a-d*e)/(a*g-b*e)
    B=(d-b*c)/a
    A=B*v+c*w-f
    for f,x in p:
        same(f*f+A*f,B*x+c*x*x,'1e-42')
    return A,B,c
def recover(r,abc):
    A,B,c=abc
    G=2*r*((1-c)/(B*B-c*A*A)).sqrt()
    return G,r/c,G*A/(2*r),G*B/(2*r)
rand=Random(122)
for _ in range(250):
    r=D(rand.randrange(3,30))
    R=r+D(rand.randrange(1,25))
    y=D(rand.randrange(45,81))/100
    G=D(rand.randrange(10,140))/100
    F=r*(1-y)*D(rand.randrange(20,91))/(100*G)
    pts=[(f,send(r,R,y,f,G)) for f in (F/4,F/2,3*F/4,F)]
    for abc in [fit(pts[:2],r/R),fit(pts)]:
        g,z,Y,X=recover(r,abc)
        for a,b in [(g,G),(z,R),(Y,y),(X,(1-r/R+r/R*y*y).sqrt())]:
            same(a,b,'1e-42')
    assert pts[0][1]/pts[0][0]<pts[1][1]/pts[1][0]<pts[2][1]/pts[2][0]
print('250 direct maps, 500 inverse fits and 250 strict convexity checks')
r,R,S=D(8),D(12),D(18)
G,y,k,P,T=D(1),D('.75'),D('.9'),D('1.50'),D(50)
x=(1-r/R+r/R*y*y).sqrt()
b=k*x
t=(1-R/S+R/S*b*b).sqrt()
w=t-D(2)/S
def stages(F):
    X=send(r,R,y,F,G)
    Z=send(R,S,b,k*X,G)
    return X,Z
def m(R,y):return R*(1-y*y)/2
def shell(r,x,y,i,o):
    # In G=c=1. Compare the static-radius Israel pressure with the flux expression.
    d=x-y
    def accel(z,L):return (1-z*z)/(2*r*z)+L/(r*z)
    p8=accel(y,o)-accel(x,i)-d/r
    same(p8*r,d*(1/(x*y)-1)/2+o/y-i/x)
    assert 0<y<x<=1 and abs(p8*r)<2*d
    return p8*r/(2*d)
print('P       local X      stored 1     stored 2     total outer mass')
for F in [D(0),P/4,P/2,3*P/4,P]:
    X,Z=stages(F)
    a=y+F/r
    d=x+X/R
    e=b+k*X/R
    g=t+Z/S
    same(m(r,a),m(R,d))
    same(m(R,e),m(S,g))
    same(e,k*d)
    same(R*(d-e),R*(x-b)+(1-k)*X)
    same(S*(g-w),2+Z)
    same(m(S,w),m(r,a)+R*(d*d-e*e)/2+S*(g*g-w*w)/2)
    print('%5.3f   %10.8f   %10.8f   %10.8f    %10.8f'%(F,X,(1-k)*X,Z,m(S,w)))
    if F in (P/4,3*P/4):assert ((1-k)*X<D('.05') and Z<D('.45')) if F==P/4 else ((1-k)*X>D('.09') and Z>D('.85'))
# Duration quadrature with powers measured in each local clock.
times=[D(0),D(0)]
N=2000
max_p=[D(0)]*3
for i in range(N+1):
    s=D(i)/N
    F=P*s*s*(3-2*s)
    j=6*P*s*(1-s)/T
    X,Z=stages(F)
    a=y+F/r
    d=x+X/R
    e=k*d
    g=t+Z/S
    j1=j*(a/d)**2
    j2=k*j1*(e/g)**2
    press=[shell(r,D(1),a,0,j),shell(R,d,e,j1,k*j1),shell(S,g,w,j2,0)]
    max_p=[max(z,abs(h)) for z,h in zip(max_p,press)]
    for h,z in enumerate([d/a,d*g/(a*e)]):
        times[h]+=T*z*(1 if i in (0,N) else 4 if i%2 else 2)/(3*N)
    same(press[1],(1/(d*e)-1)/4)
print('2001 samples per shell. Peak sampled |pressure|/density %.7f %.7f %.7f'%tuple(max_p))
print('Proper durations %.7f %.7f %.7f'%(T,*times))
def first(r,R,A,Y):
    return float(Y)*(float(R-r)+2*float(A)*log(float((R-2*A)/(r-2*A))))
gap1=first(r,R,m(r,y),x)
gap2=first(R,S,m(R,b),t)
print('Leading edge, initially synchronized clocks %.7f %.7f'%(gap1,gap1*float(t/b)+gap2))
print('Emitter duration infimum %.7f'%(float(r)/2*log(float((1-y)/(1-y-P/r)))+float(r)/10*log(float((5*(y+P/r)-1)/(5*y-1)))))
# A direct two-point reconstruction from a segment and the full pulse.
p=[(f,stages(f)[0]) for f in (P/4,P)]
A,B,c=fit(p,r/R)
print('Direct local recovery G %.9f, outer radius %.7f, lapses %.8f %.8f'%recover(r,(A,B,c)))
print('Final X exceeds frozen-redshift estimate by %.8f'%(stages(P)[0]-P*y/x))
# Hidden massive relay between endpoints. Two points fit a false direct model.
q=[(f,stages(f)[1]) for f in (P/4,P/2,P)]
A,B,c=fit(q)
same(c,r/(S*k*k))
fake=fit([q[0],q[2]],r/S)
g,z,Y,U=recover(r,fake)
print('Hidden relay coefficient %.9f vs direct %.9f, fitted k %.9f'%(c,r/S,(r/S/c).sqrt()))
print('False two-point fit G %.8f, third fluence residual %.9f'%(g,stages(P/2)[1]-send(r,S,Y,P/2,g)))
assert abs(g-1)>D('.1') and 0<Y<1 and Y+g*P/r<1
assert abs(stages(P/2)[1]-send(r,S,Y,P/2,g))>D('1e-5')
# Enclose the two species deposits with rational endpoints.
def root(x):
    n=10**15
    i=isqrt(x.numerator*n*n//x.denominator)
    return Q(i,n),Q(i+1,n)
def initial(F):
    x2=Q(1,3)+Q(2,3)*(Q(3,4)+F/8)**2
    return root(x2),root(Q(1,3)+Q(2,3)*Q(81,100)*x2)
baseline=initial(Q(0))
for F in (Q(3,8),Q(9,8)):
    for j,fac in enumerate((Q(6,5),Q(18))):
        lower,upper=initial(F)[j]
        c,d=baseline[j]
        lo,hi=fac*(lower-d),fac*(upper-c)
        threshold=(Q('.07'),Q('.65'))[j]
        noise=(Q('.02'),Q('.20'))[j]
        if F<Q(1,2):assert hi+noise<threshold
        else:assert lo-noise>threshold
        print('Tag 1 at %.3f, reader %d deposit %.10f, certified error tolerance %.2f'%(F,j+1,lo,noise))
# Strict stress margins and failure of the tenfold faster pulse at the midpoint.
assert Q(9,200)<Q(1,16)*Q(11,4)/2
assert Q(9,200)<Q(1,9)*Q(17,5)/2
assert Q(9,20)>(1-Q(27,32))*(5*Q(27,32)-1)/2
print('Finite tolerance checks passed. Tenfold speedup violates source stress bound.')
# Weighted record sum and local inversion. Observers have no gain labels.
h1=fit([(f,(1-k)*stages(f)[0]) for f in (P/4,P/2,3*P/4,P)])
h2=fit([(f,stages(f)[1]) for f in (P/4,P/2,3*P/4,P)])
d1=(r/(R*h1[2])).sqrt()
d2=(r/(S*h2[2])).sqrt()
same(d1+d2,D(1))
same(d1,1-k)
print('Weights recovered from deposits alone %.9f %.9f'%(d1,d2))
# Arbitrary previous matched loss before a monitored adjacent pair.
for _ in range(150):
    H=D(rand.randrange(9,12))
    a=D(rand.randrange(89,98))/100
    j=D(rand.randrange(78,94))/100
    b0=a*(1-r/H+r/H*y*y).sqrt()
    b1=j*(1-H/R+H/R*b0*b0).sqrt()
    zs=[[],[]]
    for f in (P/4,P/2,3*P/4,P):
        q0=send(r,H,y,f,G)
        q1=send(H,R,b0,a*q0,G)
        q2=send(R,S,b1,j*q1,G)
        zs[0].append((f,(1-j)*q1))
        zs[1].append((f,q2))
    c0=fit(zs[0])[2]
    c1=fit(zs[1])[2]
    d0=(r/(R*c0)).sqrt()
    d1=(r/(S*c1)).sqrt()
    jr=d1/(d0+d1)
    same(d0+d1,a)
    same(jr,j)
    adj=[(jr*v/(1-jr),w) for (_,v),(_,w) in zip(*zs)]
    gh=recover(R,fit(adj,R/S))[0]
    same(gh,G,'1e-40')
print('150 hidden relays, terminal gain and adjacent gravity recovery passed')

# Unknown local gain from the last two records alone. Exact rational intervals.
class Box:
    def __init__(self,l,u=None):
        self.l=Q(l)
        self.u=Q(l if u is None else u)
        assert self.l<=self.u
    def __add__(self,o):
        o=wrap(o)
        return Box(self.l+o.l,self.u+o.u)
    __radd__=__add__
    def __neg__(self):return Box(-self.u,-self.l)
    def __sub__(self,o):return self+(-wrap(o))
    def __rsub__(self,o):return wrap(o)+(-self)
    def __mul__(self,o):
        o=wrap(o)
        p=[i*j for i in (self.l,self.u) for j in (o.l,o.u)]
        return Box(min(p),max(p))
    __rmul__=__mul__
    def __truediv__(self,o):
        o=wrap(o)
        assert o.l*o.u>0
        return self*Box(1/o.u,1/o.l)
    def __rtruediv__(self,o):return wrap(o)/self
    def sqrt(self):return Box(root(self.l)[0],root(self.u)[1])
def wrap(x):return x if isinstance(x,Box) else Box(x)
def records(F,noise):
    z=initial(F)
    return tuple(fac*(Box(*z[j])-Box(*baseline[j]))+Box(-noise,noise)
                 for j,fac in enumerate((Q(6,5),Q(18))))
def local_fit(p):
    rows=[(f,x/f,x*x/f) for f,x in p]
    f,v,w=rows[0]
    a,b,d=rows[1][1]-v,rows[1][2]-w,rows[1][0]-f
    e,g,h=rows[2][1]-v,rows[2][2]-w,rows[2][0]-f
    c=(h*a-d*e)/(a*g-b*e)
    B=(d-b*c)/a
    A=B*v+c*w-f
    ratio=Q(2,3)
    eta=(ratio/c).sqrt()
    A0=A*eta
    B0=B*eta*eta
    G0=24*((1-ratio)/(B0*B0-ratio*A0*A0)).sqrt()
    return eta/(1+eta),G0
for F in (Q(3,8),Q(9,8)):
    End=Q(3,2)
    pairs=[records(f,Q(1,10**10)) for f in (F,(F+End)/2,End)]
    kval,gval=local_fit(pairs)
    print('Only two record lists, first boundary %.3f, worst gain error < %.3g, gravity error < %.3g'%(
        F,1.001*max(abs(kval.l-Q('.9')),abs(kval.u-Q('.9'))),
        1.001*max(abs(gval.l-1),abs(gval.u-1))))
    assert kval.l>Q('.89987') and kval.u<Q('.90013')
    assert gval.l>Q('.9989') and gval.u<Q('1.0011')
    fvals=[D(F.numerator)/F.denominator]
    fvals+= [(fvals[0]+P)/2,(fvals[0]+3*P)/4,P]
    data=[((1-k)*v,z) for v,z in map(stages,fvals)]
    U,V,W=fit([data[0],data[1],data[3],data[2]])
    eta=(R/S/W).sqrt()
    same(eta,k/(1-k))
    same(recover(R,(U*eta,V*eta*eta,R/S))[0],G)
print('Two withheld fourth-point equalities and exact error intervals passed')

# Entire two-reader curve spoofed by an unlisted matched layer.
H,j=D(15),D('.95')
z=j*(1-R/H+R/H*b*b).sqrt()
v=(1-H/S+H/S*z*z).sqrt()
a=R/S
B=1-a-(H-R)*(1-j*j)/S
gain=((1-a)/B).sqrt()
df=j*k/(1-k)
kf=df/(1+df)
yf=j*gain*b
xf=gain*v
same(xf*xf,1-a+a*yf*yf)
for i in range(251):
    F=P*i/250
    incident=send(r,R,y,F,G)
    U=(1-k)*incident
    Xh=send(R,H,b,k*incident,G)
    Xend=send(H,S,z,j*Xh,G)
    Xdirect=send(R,S,yf,df*U,gain)
    same(Xend,Xdirect)
    near=b+k*incident/R
    remote=v+Xend/S
    fake_near=yf+gain*df*U/R
    fake_remote=xf+gain*Xdirect/S
    same(remote/(j*near),fake_remote/fake_near)
    assert fake_near<kf and fake_remote<1 and fake_near*fake_near/kf>D('.2')
print('251 hidden-layer comparisons. Equal records and clock ratios, direct inferred G %.8f and k %.8f'%(gain,kf))

# Static terminal support resolves the full-curve ambiguity.
assert v* (v-2/S)>D('.2')
same(R*yf/(gain*df),R*b*(1-k)/k)
support=1/(v*(v-2/S))
fake_support=1/(xf*(xf-2*gain/S))
same(support,fake_support*gain*gain)
for _ in range(80):
    layers=rand.randrange(5)
    test_G=D(rand.randrange(60,121))/100
    last=R
    lapse=b
    ratios=[]
    for i in range(1,layers+1):
        rho=R+(S-R)*i/(layers+1)
        trans=D(rand.randrange(94,100))/100
        ratios.append((last,rho,lapse,trans))
        lapse=trans*(1-last/rho+last/rho*lapse*lapse).sqrt()
        last=rho
    terminal=(1-last/S+last/S*lapse*lapse).sqrt()
    assert terminal*(terminal-2*test_G/S)>D('.2')
    data=[]
    for F in (P/4,P/2,3*P/4,P):
        I0=send(r,R,y,F,test_G)
        incoming=k*I0
        for ri,ro,Yi,ki in ratios:
            incoming=ki*send(ri,ro,Yi,incoming,test_G)
        data.append(((1-k)*I0,send(last,S,lapse,incoming,test_G)))
    _,coef,quad=fit(data)
    h=coef/(2*S*quad)
    pressure=(1/(terminal*(terminal-2*test_G/S))-1)/4
    recovered=1/((1+4*pressure)*h*(h-2/S)).sqrt()
    same(recovered,test_G,'1e-42')
print('80 static-support inversions with 0 to 4 hidden matched shells passed')

