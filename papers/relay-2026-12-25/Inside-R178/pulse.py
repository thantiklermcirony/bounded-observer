"""R178. Vacuum pulse, inverse-response certificates, finite dwell bounds."""
from fractions import Fraction as F
from math import cos, sin, sqrt, log1p, exp, prod, pi
from random import Random

rng=Random(178)
assert __debug__

def vector(s,h,b,k,t,u):
    x,y=1+b*s,1+b*h
    n=((h-s)*b)**2/(4*x*y)*sin(k*t/sqrt(y))**2
    return n, log1p(4*n*(1+n)*sin(k*u/sqrt(x))**2)

def covariance(s,h,b,k,t,u,ramps=0):
    """Real 2 by 2 matrices acting in the initial ground-state coordinates."""
    def mul(P,Q):
        return tuple(sum(P[2*i+l]*Q[2*l+j] for l in (0,1)) for i in (0,1) for j in (0,1))
    def rotation(m,d):
        a=k*d/sqrt(1+b*m)
        r=sqrt((1+b*s)/(1+b*m))
        return (cos(a),r*sin(a),-sin(a)/r,cos(a))
    def cov(P):
        return mul(P,(P[0],P[2],P[1],P[3]))
    H=rotation(h,t)
    if ramps:
        # Two identical ramp schedules, shifted in time on the two paths.
        count=200
        for j in reversed(range(count)):
            m=s+(h-s)*(j+.5)/count
            R=rotation(m,ramps/count)
            H=mul(R,mul(H,R))
    I=rotation(s,u)
    C,D=cov(mul(H,I)),cov(mul(I,H))
    a,c,d,f=[(l+r)/2 for l,r in zip(C,D)]
    # V^-4 = det(cov1 + cov2) for pure one-mode Gaussian covariances
    # in which the initial vacuum is I/2.
    return (a*f-c*d)**(-.25)

def G(s,B,h=F(1)):
    return sum(b*b/((1+b*s)*(1+b*h)**2) for b in B)

def V(s,h,B,k,t,u):
    return exp(-sum(vector(s,h,b,k,t,u)[1] for b in B)/4)

for _ in range(1200):
    s,h,b,k,t,u=[.01+8*rng.random() for i in range(6)]
    v=V(s,h,[b],k,t,u)
    assert abs(v-covariance(s,h,b,k,t,u))<5e-12
    assert abs(V(s,h,[0],k,t,u)-1)<1e-13
    assert abs(V(s,h,[b],k,t,0)-1)<1e-13
print("1200 independent covariance comparisons. Zero-coupling and zero-delay controls passed.")

def response(xs,ws,s):
    return sum(w/(s+x) for x,w in zip(xs,ws,strict=True))
def test(polyroots, zs, xs, ws):
    c=[prod((s+a)**2 for a in polyroots)/prod(v-s for v in zs if v!=s) for s in zs]
    lhs=sum(d*response(xs,ws,s) for s,d in zip(zs,c))
    rhs=sum(w*prod((x-a)**2 for a in polyroots)/prod(x+s for s in zs) for x,w in zip(xs,ws))
    assert lhs==rhs and (lhs==0)==(set(xs)<=set(polyroots))
for r in range(1,10):
    zs=[F(2*n+3,11) for n in range(2*r+1)]
    loc=[F(n+1,7) for n in range(r)]
    test(loc,zs,loc,[F(1)]*r)
    test(loc,zs,loc+[F(13,8)],[F(1)]*r+[F(1,23)])
    xs=[F(i+1) for i in range(2*r+1)]
    ds=[prod(-x-s for s in zs[:-1])/prod(y-x for y in xs if x!=y) for x in xs]
    assert len([d for d in ds if d<0])==r
    assert all(not response(xs,ds,s) for s in zs[:-1]) and response(xs,ds,zs[-1])!=0
print("Exact certificates and one-fewer-setting ambiguities at r = 1 through 9.")
B1,B2=[F(3)],[F(9),F(3,7)]
for s in [F(1,3),F(7,9),F(1,36)]:
    P,Q=G(s,B1),G(s,B2)
    assert (P==Q)==(s!=F(1,36))
    print("s =",s,"G_1 =",P,"G_2 =",Q)
s,h,t,u=1/36,1,2*pi,pi*sqrt(5)/4
for B in (B1,B2):
    v=V(s,h,B,1,t,u)
    assert (abs(v-1)<1e-10 if B==B1 else v<.63)
    values=[prod(covariance(s,h,b,1,t,u,r) for b in B) for r in (0,.01,.05,.1)]
    assert abs(values[0]-v)<1e-12
    print("Field count",len(B),"V at ramp lengths 0, .01, .05, .1:"," ".join("%.9f"%x for x in values))
assert 4*exp(-900*.1**2/2)<.045 and sqrt(2)*.1+.03<.18
print("Threshold 0.81, 900 samples per quadrature. Statistical failure bound %.8f."%(4*exp(-4.5)))
# Arbitrary finite modes, known positive frequency floor.
for i in range(24):
    B=[rng.uniform(.05,10) for _ in range(3)]
    ks=[.5,1.25,2.]
    s,h=.1+i/8,1.0
    L,J,t=80,1536,.04
    y=sum(vector(s,h,b,k,t,(j+.5)*L/J)[1] for b in B for k in ks for j in range(J))
    g=2*y/(J*(s-h)**2*t*t*sum(k*k for k in ks))
    actual=G(s,B)
    d=(s-h)**2*max(ks)**2*t*t/(4*h*h)
    delta=sqrt(1+s*max(B))/(2*min(ks)*L)+max(ks)*L/(2*J)
    eta=(t*max(ks))**2/3
    assert delta<1 and eta<1
    assert (1-delta)*(1-eta)/(1+2*d)**2 <= g/actual <= (1+delta)*(1+d)
print("24 finite-duration bounds, 1536 midpoint dwell times and nine modes each.")
print("PASS. Model calculations only.")
