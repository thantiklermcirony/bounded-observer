"""Reference arrays for the offline page. No measured observations."""
import numpy as np
from math import cos,sin,pi,sqrt
from local import fixed_local
from witness import fixed,T,L,det,score,t
from steer import conditional
from twice import least,counts
def samples():
    paths=[]
    for j in range(91):
        th=pi*j/180
        a=cos(th)
        b=-1j*sin(th)/sqrt(2)
        m=np.array([a,b,b,0])
        angle=least(counts(m,1.,1.))
        paths.append([abs(a)**2,abs(b)**2,conditional(m),angle*180/pi])
    probe=[]
    for j in range(91):
        x=np.array([0.,cos(pi*j/180),0.,sin(pi*j/180)])
        X=np.linalg.norm(L@x)**2
        r=np.linalg.norm(T@x)**2
        K=abs(det(T@x))
        probe.append([K,sqrt(max(0.,X*(1-X-r))),X,r])
    return {'paths':paths,'probe':probe,
            'bounds':[[fixed_local(n,n//4,0,m) for m in range(21)] for n in [20000,30000,100000,300000]]}
