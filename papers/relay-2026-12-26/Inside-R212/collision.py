"""Solve the characteristic square by product trapezoid and Picard iteration."""
import numpy as np
from fractions import Fraction as Q
from scipy.integrate import cumulative_trapezoid
R=Q(9,8)
one=-Q(105,131072)
error=3*R**5/128**2
assert one+error < -Q(47,100000)
print('exact first step %.10f  absolute bound %.10f' %(one,error))
prev=None
for n in (32,64,128,256,512):
    f=np.sin(np.pi*np.arange(n+1)/n)**4
    f[-1]=0.
    x=np.broadcast_to(f[:,None],(n+1,n+1)).copy()
    y=x.T.copy()
    def integ(a):
        for axis in (0,1):a=cumulative_trapezoid(a,dx=1./n,axis=axis,initial=0.)
        return a
    for j in range(20):
        X=f[:,None]-integ(x*y*y)/128
        Y=f[None,:]-integ(y*x*x)/128
        delta=max(abs(X-x).max(),abs(Y-y).max())
        x,y=X,Y
        if j==0:assert abs(x[-1,-1]-float(one))<1e-12
        if delta<1.e-14:break
    assert delta<1.e-14 and abs(x-y.T).max()<1e-12
    q=x[-1,-1]
    assert abs(q-float(one))<float(error)
    print('grid %3d   iterations %2d    X(1,1) %.11f'%(n,j+1,q))
    if n==512:assert abs(prev-q)<1.e-9
    prev=q
print('free value 0. Grid values lie in the analytic interacting interval.')
