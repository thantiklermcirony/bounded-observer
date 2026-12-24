from fractions import Fraction as Q
from math import sin,sqrt
# Exact longitudinal symbol and nonzero observed invariant
for v,u in [(Q(1),Q(3)),(Q(2,3),-Q(1,2))]:
    for sign in [-1,1]:
        w=u*sign
        assert v*v-Q(1,2)-sign*v*w/6==0
        assert (v*v/2-Q(4,9))*w-sign*v/6==0
        assert 1+sign*w/(3*v)==(2 if v==1 else Q(3,4))
        # derivative in the radial covector, needed for nonzero flux
        assert (Q(1,2)+Q(4,9)*w*w)/v+sign*w/6!=0
print('Both longitudinal eigenvectors verified. Slow slope signal 3/4 on both legs.')
# Transport using polar area and nonconstant conformal kinetic coefficient
a=lambda t: (1+t/10)**2
for D,F in [(1,0),(3,4),(0,7)]:
    B=lambda t:D*a(t)+4*F/3
    c0,c1=.2,.7
    ts=[0,3*(c1-c0)/2,3*(c1-c0)]
    channels=[]
    for i in range(3):
        mag=1/(sqrt(B(ts[i]))*sin(c1 if i==1 else c0))
        channels.append(mag)
    ratio=(channels[0]/channels[-1])**2
    assert abs(ratio-B(ts[-1])/B(ts[0]))<1.e-12
    if F==0:assert abs(ratio-a(ts[-1])/a(ts[0]))<1e-12
    if D==0:assert abs(ratio-1)<1e-12
    print('D=%d F=%d  metric redshift factor %.6f  squared jump ratio %.6f  frequency ratio 1'%(D,F,a(ts[-1])/a(0),ratio))
E,R=Q(900,1000),Q(750,1000)
delta=Q(1,1000)
lo,hi=((E-delta)/(R+delta))**2,((E+delta)/(R-delta))**2
assert Q('1.432')<lo<Q('1.44')<hi<Q('1.448')
print('Dust illustration: observed jumps 0.900, 0.750 with errors 0.001 imply 1.432 < 1+z < 1.448')
