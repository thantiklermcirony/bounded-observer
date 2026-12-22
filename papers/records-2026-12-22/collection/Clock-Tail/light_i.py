"""Lower bound for the time integral of energy at m=1/2. Rational arithmetic."""
from fractions import Fraction as Q
from math import factorial

if not __debug__:
    raise RuntimeError("Run with assertions enabled.")

def q(x): return Q(str(x))
p = q('3.14159')
P = q('3.14160')
S=10**11
def bot(x): return Q((x*S)//1,S)
def top(x): return -bot(-x)

assert sum(Q(28**k,factorial(k)) for k in range(109)) > S
C=10**30
assert 108*3**28+C*Q(28**109,factorial(109))/(1-Q(28,110)) < 10**17

def taper(j,n):
    if j==0: return Q(0),Q(0)
    if j*2<n:
        a,b=taper(n-j,n)
        return 1-b,1-a
    if j==n: return Q(1),Q(1)
    z=Q(n*(2*j-n),j*(n-j))
    if z>=28: return 1-Q(1,S), Q(1)
    # 1/(1+exp(-z)); floor each term of the positive exponential series.
    a=C
    y=C
    for k in range(1,109):
        a=(a*z.numerator)//(z.denominator*k)
        y+=a
    return bot(Q(y,y+C)),top(Q(y+10**17,y+10**17+C))

n=1000
step=[taper(i,n) for i in range(n+1)]
def moment(k,j):
    d=3+j
    low=high=q(.9)**d
    for i in range(n):
        h=(1-Q(i,10*n))**d-(1-Q(i+1,10*n))**d
        low+=h*step[i][0]**k
        high+=h*step[i+1][1]**k
    return 4*p*low/d,4*P*high/d
a,b=moment(1,0)
A,B=moment(2,0)
print("Spatial moments",*(float(e) for e in [a,b,A,B,A/b**2,B/a**2]))
assert B/a**2 < q(.528)**2 and 1/a/q(.45)<q(.625)
for k in (1,2):
    low,up=moment(k,0)
    rmin,rmax=moment(k,2)
    print("r2",k,float(rmin/up),float(rmax/low),float(moment(k,4)[1]/low))
    assert (q(.542) if k==1 else q(.531)) < rmin/up and rmax/low < q(.544)
    assert moment(k,4)[1]/low < q(.36)
F=q(.625)
G=q(.135)
def series(z):
    return 1-z/8+z**2/192-z**3/9216
def lower(t):
    return Q(27,4)*series((3-t)**2/Q(4))
def upper(t,r):
    s=(3-t)**2
    y=(s-r-q(.0375))/4
    zz=(s*s-2*s*r+q(.36)+Q(4,3)*q(.0375))/16
    return Q(27,4)*(1-y/8+zz/192-y**3/9216+Q(9,4)**4/737280)
R=q(.04)
print("v min",float(lower(0)),float(lower(1)))
spill=G*(q(.134)+4*F/2)
assert spill/(lower(0)-spill)<R
assert lower(0)-G*(q(.134)+4*q(.5475))>4
for i in (0,1):
    G0=F/(lower(i)-G*(1+R)*(q(.134)+4*F/8))
    z0=[Q(1,8),Q(3,4)][i]
    H=1/(1-z0*(4+q(1.23)*z0)*G**2)
    M=q(1.23)*z0*G*H
    U=[q(1.001),q(1.014)][i]
    assert H<2 and 1+z0*G*M < U
    J=G0*((1+R)*M+4*G0*U*(1+R**2)) if i==0 else G0*(M+4*G0*U)
    assert J < [q(.069),q(.062)][i]
    print("own g, target force",float(G0),float(J))
V=Q(4,3)*P
d=Q(5,4)
phi=4*P*d**3*8/105
r2=(q(.542),q(.531))
t=Q(0)
square=mixed=project=Q(0)
cross=Q(0)
area=[Q(0)]*2
time=[Q(0)]*2
for j in (0,1):
    val=Q(0)
    for l in range(n):
        t0=j+Q(l,2*n)
        t1=t0+Q(1,2*n)
        delay=t1-j
        dt=t1-t0
        i=min(l,n-1-l)
        fl=step[min(n,10*i)][0]/q(.45)
        fu=step[min(n,10*(i+1))][1]/q(.45)
        v=lower(t0)
        own=1-Q(118,100)*F*G*(Q(1,2)-(t0-j))**4/(24*q(4))
        def over(t): return t*t/2-t**3/4+t**5/80
        def loss(vol):
            own=(q(.062) if j else q(.069))*delay**2/2
            far=q(.069)*V/vol*(over(t0)-over(t0-Q(1,2))+dt/2) if j else 0
            return own+far
        z=bot(own*(1/upper(t1,r2[1])-loss(A)/v))
        assert z>0
        square += bot(2*A/b**2*dt*(fl*z)**2)
        tau=max(abs(t1-j-Q(1,4)),abs(t0-j-Q(1,4)))
        pa=1-q(.544)/d**2-(3/d**2+Q(1,8))*tau**2
        pp=bot(dt*fl*own*(pa/upper(t1,r2[0])-loss(a)/v))
        assert pp>=0
        project+=bot(dt*max(0,val-(q(1.37)*cross if j else 0))**2/(2*phi))
        val+=pp
        hi=top(dt*fu*q(.528)*(q(1.014) if j else q(1.001))/(v-G*(1+R)*(q(.134)+4*F/8)))
        for k in (0,1):
            h=hi if k==j else R*hi if k==1 else 0
            area[k]+=h
            time[k]+=h*t0
            mixed+=top(h*(t1*area[k]-time[k]))
        if not j: cross+=R*hi
    if not j: project+=bot(val**2/(2*phi))
    print(j,*(float(x) for x in [square,mixed,project,val,cross]))
result=square-mixed+project
assert square>q(.069659) and mixed<q(.001733) and project>q(.004485)
assert result>q(.07241)
print('Integral lower estimate, rounded for display',float(result))
print('Certified I > 0.07241')
