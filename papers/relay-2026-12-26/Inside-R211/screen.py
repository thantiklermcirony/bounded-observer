"""R211 real-time covariance integral and certified error, finite synthetic spectrum."""
import numpy as np
from math import pi,atan,ceil
from itertools import permutations
# Independent frequency pairs. Norm on translation labels is max, dual norm sum.
p=np.array([[1.,.4,0.,.1],[2.,0.,-.8,.4],[1.,-.8,.1,.1],
            [2.,.1,1.2,-.2],[.8,.3,.1,-.7]])
m=np.array([.4,1.,.1,1.6,2.])
labels=np.array([[1.,0.,0.,0.],[1.,.9,.2,0.],[1.,0.,-.1,1.]])
assert np.linalg.matrix_rank(p)==4 and (labels@p.T>0).all()
# Uniform box aperture for this finite-spectrum check. Smooth approximants
# give the same limit. Positive pulse supported in max-norm ball.
norms=abs(p).sum(axis=1)
delta=.002
md=m*np.prod(np.sinc(delta*p/pi)**2,axis=1)
assert (md<=m).all() and ((m-md)<=m*(delta*norms)**2).all()
def evaluate(i,j,h,L,width):
    x,y=p@labels[i],p@labels[j]
    assert (h*y<=x/2).all()
    truth=m@(y*np.exp(-x))
    def estimate(z):
        n=ceil(L/width)
        value=0.
        for start in range(0,n,32768):
            s=np.arange(start,min(start+32768,n)+1)*L/n
            # Only real covariances at the midpoints enter the estimator.
            C=np.cos(np.outer(.5*(s[1:]+s[:-1]),z))@md
            value+=2/pi*(L/n)*((1/(1+(.5*(s[1:]+s[:-1]))**2))@C)
        E=4/(pi*(1+L*L))*(md@(1/z)) + width**2/8*(md@(z*z+4/pi*z+2)) + 1.e-6
        assert abs(value-md@np.exp(-z))<=E+1e-12
        return value,E
    a,b=estimate(x-h*y)
    c,d=estimate(x+h*y)
    value=(a-c)/(2*h)
    err=(b+d)/(2*h)+h*h/6*(md@(y**3*np.exp(-x/2)))+delta**2*(m@(y*norms**2*np.exp(-x)))
    assert abs(value-truth)<=err
    return value,truth,err
store={}
for i,j in permutations(range(3),2):
    for h,L,width in [(.04,40,.02),(.03,120,.006),(.020,1200,.002)]:
        value,truth,err=evaluate(i,j,h,L,width)
    store[i,j]=(value-err,value+err)
    print('%d -> %d   actual %.7f   reconstructed %.7f   difference %.7f   bound %.7f' %
          (i,j,truth,value,abs(value-truth),err))
def interval(i,j,k):
    return np.prod([store[i,j],store[j,k],store[k,i]],axis=0)
fwd=interval(0,1,2)
rev=interval(0,2,1)
print('Forward %.6f to %.6f, reverse %.6f to %.6f' % (*fwd,*rev))
assert fwd[0]>rev[1]
print('18 real-record comparisons; disjoint triangle intervals with spectral bounds.')
