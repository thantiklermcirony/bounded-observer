"""A smaller readout gain, paid for by larger local coupling."""
import numpy as np
from math import cosh,sqrt,pi
from loadtest import calculate
from receiver import m,B
from credit import cost,volume,late,early,limits,rod
gain=96
radius=.45
G=.85
P=.5-4/16+16/384-64/18432
v=gain*m*m*P/(4*pi)
L=.73/m**2*(.75*(cosh(m/2)-1)+.125*(cosh(1.5*m)-cosh(m)))
print("massive tail factor %.9f, free lower %.9f, Lipschitz input %.9f"%(P,v,L))
den=v-L*G
print("map %.9f, contraction %.9f, energy fraction %.9f"%(.73/den,.73*L/den**2,G/(sqrt(2)*m)))
assert den>0 and .73/den<G and .73*L/den**2<.14 and G/(sqrt(2)*m)<.902
a=calculate(56,128,gain=gain,radius=radius)
b=calculate(84,192,gain=gain,radius=radius)
c=calculate(112,256,True,gain=gain,radius=radius)
print("final step changes",*[format(abs(x),'.4g') for x in c/b-1])
assert np.max(abs(c/b-1))<.04
print("peak pair fractions",[(round(x-1,3),round(y-1,3),round(.5*(late/t+rod/r),6))
                             for t,x,y,r in limits if .5*(late/t+rod/r)>1])
print("Collection only, tightened cone")
for lab,S in [('late',late),('split',.475*late),('early',early)]:
    print(lab,"min radius %.6f mm at 2.93 work"%(1e3*(2.93/(volume(1.75)*S/2))**.25))
for g,h in [(B,.25),(gain,.25),(gain,radius)]:
    writes=2*cost*(g/B)**2*(.25/h)**3
    print("gain %.5f radius %.2f two writes %.3f relative cost %.7f"%(g,h,writes,writes/(2*cost)))
    D=.475*late*.0023**4/2
    for half in (.25,1.25):
        # earliest t=0 r=1, final t=3+half r=h+half
        rep=(1+3+2*half+h)/2
        mid=rep-1
        local=h+2*half
        assert abs(rep-(3+half+h+half-mid))<1.e-12
        assert 1.5-mid+1<=rep and h+half+abs(3-half-mid)<=rep+1.e-12
        def needed(S):return 1e3*((writes+2.94)/(volume(rep)*S/2))**.25
        print("half %.2f  common %.4f  late/split/early minimum mm %.5f %.5f %.5f"%(
               half,rep,needed(late),needed(.475*late),needed(early)))
        cap=D*volume(rep)
        localcap=D*volume(local)
        print("  2.30 mm split cap %.5f  ratio %.5f  isolated write cap %.5f  prior wave need %.5f"%(
                cap,(writes+2.94)/cap,localcap,max(0,sqrt(writes)-sqrt(localcap))**2))
    need=( (writes/D/(4*pi/3))**(1/3)-h )/2
    print("  isolated write minimum half-span at 2.30 mm split %.5f"%need)
assert 0<need<1.25
