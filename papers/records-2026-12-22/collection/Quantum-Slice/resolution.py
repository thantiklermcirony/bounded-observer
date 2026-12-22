"""Reanalyse released radial BAO summaries for an explicit free-field instrument model."""
from pathlib import Path
import hashlib
from math import exp,sqrt,pi,sinh
from statistics import NormalDist
from itertools import combinations
import numpy as np
from scipy.integrate import quad
root=Path(__file__).resolve().parent.parent/'Clock-Sky'
for fname,h in [('mean','9ac154ab583ce759c0f7eef3c978c7c70a6ead2d18774caceadf1a350a640585'),
                ('cov','252a143274c8a07c78694c119617d36594f6d7965d00319ca611c6ffb886e509')]:
    assert hashlib.sha256((root/(fname+'.txt')).read_bytes().replace(b'\r\n',b'\n')).hexdigest()==h
rows=[x.split() for x in (root/'mean.txt').read_text().splitlines() if not x.startswith('#')]
z,d,kind=zip(*rows)
s=np.sqrt(np.diag(np.loadtxt(root/'cov.txt')))
D=[(float(z[i]),float(d[i]),s[i]) for i in range(len(z)) if kind[i]=='DH_over_rs']
assert len(D)==6 and D==sorted(D)
k=NormalDist().inv_cdf(1-.05/12)
print("Simultaneous radial interval factor %.9f"%k)
def cfun(t): return t*np.exp(-t*t/4)/(8*pi**1.5)
for t in [1.,sqrt(2),2.,5.,10.,15.]:
    q=quad(lambda x:x*exp(-x*x)*np.sin(x*t),0,12,epsabs=1.e-13)[0]/(2*pi**2)
    assert abs(cfun(t)-q)<1.e-13
# N samples in conformal time. Work on rescaled fields. Absolute curvature bound
# sqrt(sup|A''/A|) times the total observing interval is at most 0.01.
def noise(n,step):
    v=np.arange(n)*step
    c=cfun(v[None,:]-v[:,None])
    floor=sum(abs(np.linalg.eigvalsh(1j*c)))/(2*n)
    loss=np.sqrt(n)/2*v[-1]/(8*pi**1.5)*(sinh(.01)/.01-1)
    return floor,loss
print("time samples   step      flat floor     curvature allowance    conservative")
for n,step in [(2,sqrt(2)),(4,1.),(8,1.),(16,1.),(32,1.)]:
    low,loss=noise(n,step)
    print("%2d             %.4f    %.9f        %.9f         %.9f"%(n,step,low,loss,low-loss))
    assert low < 1/(8*pi**2)
assert abs(noise(2,sqrt(2))[0]-sqrt(2)*exp(-.5)/(16*pi**1.5))<1.e-14
# Validate independent upper bound from flat vacuum covariance.
n=16
floor,loss=noise(n,1.)
cmin=floor-loss
# Fixed illustrative scale. The summary measurements do not set this ruler in metres.
planck=1.616255e-35
rd=147*3.085677581491367e22
scale=sqrt(planck*rd)
def limits(etaT,etaX,k,nu):
    out=[]
    for (u,y,su),(v,w,sv) in combinations(D,2):
        assert min(y-k*su,w-k*sv)>0
        dy=(w-k*sv)**-2-(y+k*su)**-2
        assert dy>0
        dx6=(1+v)**6-(1+u)**6
        dx2=(1+v)**2-(1+u)**2
        factor=4*pi*nu/3*(dx6/etaT**2+3*dx2/etaX**2)/dy
        out.append((factor**.25,u,v,dy))
    return sorted(out,reverse=True)
print("16 times, Gaussian RMS width per axis, time and rod tolerance 1")
print("z1     z2     allowed change in (H rd)^2   floor / sqrt(lP rd)   example micrometres")
for f,u,v,dy in limits(1,1,k,cmin):
    print("%.3f  %.3f     %.9f                 %.6f                %.5f"%(u,v,dy,f,f*scale*1.e6))
print("strongest conditional examples for rd=147 Mpc, in micrometres")
for a,b in [(1,1),(.1,.1),(.01,.01),(.1,1),(1,.1),(1,float('inf')),(float('inf'),1)]:
    f,u,v,dy=limits(a,b,k,cmin)[0]
    print("time %.3g  rods %.3g   %.4f   pair %.3f to %.3f"%(a,b,f*scale*1.e6,u,v))
print("two samples, tolerance 1: %.4f micrometres"%(limits(1,1,k,.0096)[0][0]*scale*1.e6))
print("sixteen samples central-only comparison: %.4f micrometres"%(limits(1,1,0,cmin)[0][0]*scale*1.e6))

# Independent one-pair check. A real skew contraction witnesses a lower bound
# on the trace norm. Re-evaluate its rounded entries and the sky bound at
# 60 decimal digits. The witness need not be the maximizing matrix.
from decimal import Decimal as F, getcontext
getcontext().prec=60
pix=F("3.14159265358979323846264338327950288419716939937510582097494")
grid=np.arange(16)
c=cfun(grid[None,:]-grid[:,None])
U,S,V=np.linalg.svd(c)
w=[[F('%.12f'%v) for v in row] for row in U@V]
def dot(x,y):return sum(a*b for a,b in zip(x,y))
op=max(sum(abs(dot(a,b)) for b in w) for a in w).sqrt()
assert op>=1-F('1e-9')
base=8*pix*pix.sqrt()
cc=[[F(j-i)*(-F((j-i)**2)/4).exp()/base for j in range(16)] for i in range(16)]
flat=sum(dot(x,y) for x,y in zip(cc,w))/op/32
xx=F('.01')
nu=flat-30/base*((xx.exp()-(-xx).exp())/(2*xx)-1)
assert F('.0121617')<nu<F('.0121618')
# Use a slightly enlarged simultaneous factor and the individual source strings.
di=[i for i in range(len(z)) if kind[i]=='DH_over_rs']
raw=[q.split() for q in (root/'cov.txt').read_text().splitlines() if q.strip() and not q.startswith('#')]
assert NormalDist().cdf(2.63826)>1-.05/12
def direct(i,sign):
    return (F(d[i])+sign*F("2.63826")*F(raw[i][i]).sqrt())**-2
i,j=di[3],di[5]
x,y=1+F(z[i]),1+F(z[j])
coef=(4*pix/3*F(".0121617")*((y**6-x**6)+3*(y*y-x*x))/(direct(j,-1)-direct(i,1))).sqrt().sqrt()
floorum=coef*(F('1.616255e-35')*147*F('3.085677581491367e22')).sqrt()*10**6
assert floorum>F('76.65')
print("lower witness with rounded entries %.10f, dimensionless %.6f, floor %.5f micrometres"%(nu,coef,floorum))
print("one millimetre example common error floor %.6f micrometres"%(floorum**2/1000))

# Separate pre-drag continuation. Verify the integral bound for various windows.
print("Pre-drag extension, assumed xd=1000, rd=147 Mpc and speed bound 1")
for ratio,frac in [(float("inf"),1),(2,.5),(10,.1)]:
    width=1-1/ratio**2
    end=0 if ratio==float('inf') else 1/ratio
    assert abs(quad(lambda v:2*v,end,1)[0]-width)<1.e-14
    early=1000*(16*pi*cmin/3)**.25*sqrt(frac/width)*scale
    late=limits(1,1,k,cmin)[0][0]*scale
    print("xmax/xd %g  ruler fraction %g   minimum width %.6f mm   ratio to late %.5f"%
          (ratio,frac,early*1000,early/late))
# Fraction of the whole drag ruler possible if the direct clock is fixed at 1 mm tolerance 1.
print("1 mm direct clock, maximum early fraction using full interval: %.6f"%
      (1.e-3/(1000*(16*pi*cmin/3)**.25*scale))**2)

print("Pairwise relative tolerances, each error at most one width")
single=limits(1,1,k,cmin)[0][0]*scale
horizon=1000*(16*pi*cmin/3)**.25*scale
for n in (2,3,4,10,100):
    ratio=(2*n)**.25
    print("%3d copies   late %.4f um   pre-drag %.4f mm   1 mm late tolerance %.4f um"%
          (n,single*ratio*1e6,horizon*ratio*1e3,(single*ratio)**2*1e9))
rng=np.random.default_rng(581)
for n in (2,3,4,10,100):
    for case in range(48):
        t=np.ones(n) if case==0 else rng.uniform(.1,3,n)
        unit=t/np.linalg.norm(t)
        u=rng.normal(size=n)
        offset=rng.normal()
        diff=np.zeros(n)
        i,j=np.argsort(t)[:2]
        diff[i]=1/t[i]
        diff[j]=-1/t[j]
        assert abs(diff@unit)<1.e-13 and abs(diff@u-diff@(u+t*offset))<1.e-12
        cost=(diff@diff)*(t@t)
        assert cost>=2*n-1.e-10
        if case==0:assert abs(cost-2*n)<1.e-10
# Toy retiming of the reduced harmonic oscillator about a varying background.
# Positive P solves E-P^2/(2v)=0 and the reduced energy is -P.
for a0 in (.5,1,2.):
    for p0 in (.6,2.):
        v=a0**3
        L=.5/v+2*a0
        reduced=lambda e:-sqrt(p0*p0-2*v*e)
        slope=lambda lam:(reduced(lam**2*L)-reduced(0))/lam**2
        goal=L*v/p0
        assert abs(slope(1.e-4)-goal)<.02*abs(slope(1.e-3)-goal)+1.e-7
        assert abs(slope(1.e-4)/goal-1)<1.e-6
print("240 rotation and budget tests, 6 quadratic time conversions passed")

# Compact ball of radius R=sqrt(5) ell. Uniform time windows of length R/2.
from fractions import Fraction as Q
polynomial=1-Q(3,4)*(1+Q(1,24))+(1+Q(6,24)+Q(1,240))/16
assert polynomial==Q(1141,3840)
def overlap(t):
    return 1-3*t/4+t**3/16
area=quad(lambda e:4*(.5-abs(e))*(1+e)*overlap(1+e),-.5,.5,points=(0,))[0]
assert abs(area-float(polynomial))<1.e-13
# Fourier check, spatial ball transform and time box included.
def sinc(t):return np.sinc(t/pi)
def integrand(k):
    if k==0:return 0.
    ball=3*(np.sin(k)-k*np.cos(k))/k**3
    return k*np.sin(k)*ball**2*sinc(k/4)**2/(20*pi**2)
ind=sum(quad(integrand,i*pi,(i+1)*pi,epsabs=1.e-16)[0] for i in range(150))
flatBall=3*float(polynomial)/(40*pi)
assert abs(ind-flatBall)<1.e-12
lossBall=3/(40*pi)*1.5*(sinh(.01)/.01-1)
nuBall=flatBall-lossBall
print("compact average",polynomial,"nu %.10f flat and %.10f conservative"%(flatBall,nuBall))
for n in (1,2,4):
    boost=1 if n==1 else (2*n)**.25
    lower=limits(1,1,k,nuBall)[0][0]*scale*boost
    print("frames %d, ball rms width %.5f um, radius %.5f um, 1 mm tolerance %.5f um"%
          (n,lower*1.e6,lower*sqrt(5)*1.e6,(lower**2)*1.e9))
