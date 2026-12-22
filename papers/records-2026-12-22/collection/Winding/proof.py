"""Certified scalar bounds for Switch.md and Finish.md. No time stepping, no optimization flags."""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent.parent/'Whole'))
from check import F,A,C,B,M,R,m,show

if not __debug__:
    raise RuntimeError('Enable assertions')
w=F('1e-7')
vmin,vmax=F('.05'),F('.2')
ymin,Ymin,Ymax=F('14.99'),F(60),F(100)
one=F(1)
end=F('4.001')
assert Ymin/end>ymin
half=one/2
d=F(2).log()
def D(y):
    return (A+C*y**3+R*y**4).sqrt()
assert m==10**11 and M>0
show('model A C B M R w',A,C,B,M,R,w)
assert w<F('.01')*B*ymin
assert (D(Ymax)**2+vmax**2/3).sqrt()<19
duration=2/(3*(F('.99')*B*ymin**3).sqrt())
assert duration<2
e0=6*M*Ymax**3
assert e0<1800
c=1/(1-3600/m**2).sqrt()
s=3*19*c/(2*m)
L=3*half*(19*c/m+end.log()*4*1800*c**3/(3*m**2))/(1-s)
el,eh=(-L).exp()/(1+s),L.exp()/(1-s)
ee=F('1e-9')
show('time upper, e upper, s, L, ratio errors',duration,e0,s,L,1-el,eh-1)
assert s<1 and el>1-ee and eh<1+ee
crude=F('.999')
assert 1-ee-w/(ymin*C)>crude**2
dp0=3*half*w*Ymax**2*end*duration
assert dp0<F('.012')<vmin
I=2*(1-end**(-3*half))/(3*crude*(C*Ymin**3).sqrt())
angle=F('.015')
show('crude dP, integral, distance',dp0,I,(vmax+dp0)*I)
assert vmax*F('.04')<angle and (vmax+dp0)*I<angle
retreat=(vmax+dp0)*2*(F('1.99')**(-3*half)-end**(-3*half))/(3*crude*(C*Ymin**3).sqrt())
assert retreat<F('.004') and 2*(-F('4e-10')).exp()>F('1.99')
def drift(b):
    return 3*w*angle*Ymax.sqrt()*2*(F(b)**(5*half)-1)/(5*crude*C.sqrt())
dp=drift(end)
r=F('.0001')
show('drift(2.001), drift(4.001), rel2, rel4',drift('2.001'),dp,drift('2.001')/vmin,dp/vmin)
assert drift('2.001')<r*vmin and dp<F('.00061')*vmin
lo,hi=F('.99999999'),F('1.0001')
l2=1-ee-w*angle**2/(ymin*C)
h2=1+ee+(vmax+dp)**2/(3*C*Ymin**3)
show('H/D enclosing limits from estimates',l2.sqrt(),h2.sqrt())
assert l2>lo**2 and h2<hi**2
# An internal volume label from the determinant energy and an independent phase.
slow=F('.4')
assert (F('.99')*B*ymin**3).sqrt()>slow
dx=F('4e-10')
assert -(1-ee).log()/3<dx and (1+ee).log()/3<dx
assert 4*dx.exp()<end and 2*dx.exp()<F('2.001')
dt=dx/slow
phase=(1-1/c)+3*19/(2*m)
assert phase<F('3e-10') and phase*2<F('1e-9')
jerr=F('9e-9')
terr=F('3e-9')
assert 8*(1+dp/vmin)*dt<jerr and 2*dt+phase*2<terr
show('max milestone time shift, relative phase speed error',dt,phase)
# Midpoint sums with certified quadrature errors for either reference integrand.
n=2048
step=d/n
rel=11*step**2*(3*step).exp()/24
show('per sum error relative to midpoint sum',rel)
grid=[(-step*(2*j+1)/2).exp() for j in range(n)]
def reference(Y):
    W=step*sum(8*g**3/D(Y*g) for g in grid)
    T=step*sum(1/D(Y*g/2) for g in grid)
    return W*(1-rel),W*(1+rel),T*(1-rel),T*(1+rel)
def ratio(Y):
    a,b,c,e=reference(F(Y))
    return c/b,e/a
for y in ('27.05','27.10','60','100'):
    show('reference T/M from Y='+y,*ratio(y))
assert ratio('27.05')[1]<1<ratio('27.10')[0]
# By the monotonicity argument, the endpoints cover every launch density.
fmin=ratio(60)[0]*lo/(hi*(1+r))
fmax=ratio(100)[1]*hi/(lo*(1-r))
show('uniform T/J lower, upper, T/rate-readout lower, upper',fmin,fmax,fmin*(1-r),fmax*(1+r))
assert fmin*(1-r)>F('1.003') and fmax*(1+r)<F('1.007')
assert reference(F(100))[0]*(1-r)/hi>F('.18')
imin=(fmin-terr/F('.18'))/(1+jerr/F('.18'))
imax=(fmax+terr/F('.18'))/(1-jerr/F('.18'))
show('internally marked T/J lower, upper, T/rate-readout lower, upper',imin,imax,imin*(1-r)/(1+ee),imax*(1+r)/(1-ee))
assert imin*(1-r)/(1+ee)>F('1.003') and imax*(1+r)/(1-ee)<F('1.007')
# Enclosures at first doubling apply even if the velocity is reversed just afterwards.
def bounds(y):
    a,b,c,e=reference(F(y))
    return a*(1-r)/hi-jerr,b*(1+r)/lo+jerr,c/hi-terr,e/lo+terr
def outward(x,upper):
    t=x*10**6
    z=int((t.ceil() if upper else t.floor()).unique_fmpz())
    return F(z)/10**6
def row(y):
    raw=bounds(y)
    vals=[outward(x,i%2) for i,x in enumerate(raw)]
    assert vals[0]<raw[0] and vals[1]>raw[1] and vals[2]<raw[2] and vals[3]>raw[3]
    print('case',y,*[x.str(6,radius=False) for x in vals])
    return vals
t=F('.28')
assert abs(8*F('.004375')/F('.125')-t)<F('1e-25')
for y in (60,75,76,77,100):
    a,b,c,e=row(y)
    assert (a>t if y<=75 else b<t) and (c>t if y<=76 else e<t)
    if y==76:
        assert b*(1+ee)/(1-r)<t<c
assert bounds(60)[0]>F('.32') and bounds(100)[3]<F('.24')
# Entire continuous band of wrong decisions, by monotonic bounds.
assert bounds('76.00')[1]<F('.279869')<t<F('.280569')<bounds('76.10')[2]
show('failure band J upper, T lower', bounds(76)[1],bounds('76.10')[2])
# Inverse solution in Finish.md. x=t/t_* and alpha increases by F(x).
def excursion(x):
    z=F(x)
    return (F(2)/3).sqrt()*(z.acosh()-(1-1/z**2).sqrt())
a,b=F('1.1'),F('8.8')
alpha_span=excursion(b)-excursion(a)
show('inverse solution span, phase left, initial kinetic fraction',alpha_span,F.pi()/2-alpha_span,1/(2*a**2))
assert F('1.5057')<alpha_span<F('1.5058')<F.pi()/2
assert F('.4132')<1/(2*a**2)<F('.4133')
q=(F(2)/3).sqrt()
center=a*F(8).sqrt()
q0,q1=-q/a,-q/center
rate=q/center**2
assert abs((q1-q0)/rate-(b-center))<F('1e-30')
show('elapsed from hand, exact remaining, q span',(q1-q0)/rate,b-center,q/a-q/b)
lower,upper=F('9.27914881'),F('9.27914883')
assert excursion(lower)<F.pi()/2<excursion(upper)
Nlo,Nhi=(2*x.log()/(3*d) for x in (lower,upper))
assert F('2.14266164')<Nlo<Nhi<F('2.14266166')
show('limiting time factors',lower,upper)
show('limiting number of scale doublings',Nlo,Nhi)
print('All enclosures passed.')
