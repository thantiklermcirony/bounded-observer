"""Energy budget for the switched receiver, including a spatially distributed phase write."""
from math import pi,exp,sqrt,sin,cos
from scipy.integrate import quad
from scipy.optimize import brentq
import numpy as np
from receiver import ball,B,m
from pathlib import Path
from statistics import NormalDist
from itertools import combinations
C=.075579680
def integral(fun,rmax=.25):return quad(fun,0,rmax,epsabs=1.e-14)[0]
norm=4*pi*integral(lambda r:r*r*float(ball(r)))
def h(r):return float(ball(r))/norm
h2=4*pi*integral(lambda r:r*r*h(r)**2)
# Yukawa dual norm via radial angular integral
K=(8*pi/m)*integral(lambda r:r*h(r)*exp(-m*r)*integral(
    lambda t:t*h(t)*np.sinh(m*t),r))
assert 0<K<h2/m**2
W=B**2*h2/C
x=brentq(lambda x:cos(x)-x*sin(x),0,pi/2)
cost=W*x*x/8
ans=(1-exp(-x*x/2)*sin(x))/2
print("Yukawa dual norm squared %.9f, H squared %.9f"%(K,h2))
print("pulse slope %.10f, one-bit error %.10f"%(x/2,ans))
print("phase write one bit %.5e, two bits %.5e"%(cost,2*cost))
test=quad(lambda y:exp(-(y-1)**2/2)*cos(pi/4+y*x/2)**2/sqrt(2*pi),-10,12)[0]
assert abs(ans-test)<2.e-12
from numpy.polynomial.legendre import leggauss
freq=np.array([m,1.,3.,8.,15.,30.])
def source_error(n):
    # polynomial smoother step with vanishing first and second endpoint derivatives
    u,w=leggauss(n)
    t=.25*u
    z=(u+1)/2
    dp=60*z**2*(1-z)**2
    ddp=240*z*(1-z)*(1-2*z)
    arg=freq[:,None]*t
    j=2*dp*np.cos(arg)+ddp*np.sin(arg)/freq[:,None]
    return np.max(abs((j*np.exp(1j*arg))@w/4-1))
assert source_error(48)<1.e-12 and source_error(72)<1.e-12
print("Six time-slice gains equal one to 1e-12 on two quadratures")
# Archived radial distance entries
root=Path(__file__).resolve().parent.parent/'Clock-Sky'
rows=[l.split() for l in (root/'mean.txt').read_text().splitlines() if not l.startswith('#')]
s=np.sqrt(np.diag(np.loadtxt(root/'cov.txt')))
idx=[(1+float(z),float(y),s[i]) for i,(z,y,flag) in enumerate(rows) if flag=='DH_over_rs']
k=NormalDist().inv_cdf(1-.05/12)
lp=1.616255e-35
rd=147*3.085677581491367e22
common=16*pi*(lp*rd)**2
limits=[]
for (a,v,si),(b,w,sj) in combinations(idx,2):
    d=1/(w-k*sj)**2-1/(v+k*si)**2
    limits.append((12*d/common/(b**6-a**6),a,b,4*d/common/(b*b-a*a)))
late,a,b,rod=min(limits)
early=3/(common*1000**4)
print("late S_T max %.7e at z %.3f-%.3f, early S_T max %.7e (m^-4)"%(late,a-1,b-1,early))
fmax=max(.5*(late/t+rod/r) for t,_,_,r in limits)
print("unmodified half split peak pair fraction %.6f, after 0.95 factor %.6f"%(fmax,.95*fmax))
assert fmax>1 and .95*fmax<1
volume=lambda r:4*pi/3*r**3
for name,V,work in [('readout',volume(2.5),2.93),('through two phase writes',volume(4.25),2*cost+2.93)]:
    print(name,"required minimum R in mm for prescribed net load")
    for title,T2 in [('late',late),('pre-drag example',early)]:
        credit=V*T2/2
        print("  %s %.6f, budget at R=2.30 mm %.6g hbar*c/R"%(title,1.e3*(work/credit)**.25,
              credit*.0023**4))
        if name=='readout':
            print("  amplitude cap with empty receiver and R=2.30 mm %.8g"%(B*sqrt(K*credit)*.0023**2))
