"""Held-out contrast identities. No experimental data."""
from math import log,sqrt,exp,ceil,cos,pi
from scipy.integrate import quad

def four(x):return (9*x-x**9)/8
def six(x):return (150*x-25*x**9+3*x**25)/128
def separate(x):return (3*x-x**3)/2
def angular(v,fn):
    s=sqrt(-2*log(v))
    return quad(lambda z:fn(cos(s*z))*exp(-z*z/2)*sqrt(2/pi),0,12,epsabs=1.e-12)[0]
print('qubit_p  spin4_p  spin6_p  separate_p  spin4_err/separate_err')
for v in [.6,.8,.9,.98,.998,.9998]:
    assert abs(angular(v,separate)-four(v))<1.e-10
    assert abs(angular(v,lambda z:(15*z-10*z**3+3*z**5)/8)-six(v))<1.e-10
    assert four(v)<separate(v)
    print('%.5f %.9f %.9f %.9f %.6f'%((1+v)/2,(1+four(v))/2,(1+six(v))/2,(1+separate(v))/2,
                                                 (1-four(v))/(1-separate(v))))
m=ceil(log(6/.01)/(2*.005**2))
print('Simultaneous 99 percent score bands of halfwidth .005 for three independent-trial proportions:',m,'uses per setting.')
lo,hi=.8-.01,.8+.01
assert (1+four(hi))/2+.005<(1+separate(lo))/2-.005
print('If observed qubit success .9, common four-state band [%.7f,%.7f], independent band [%.7f,%.7f]'%(
    (1+four(lo))/2-.005,(1+four(hi))/2+.005,(1+separate(lo))/2-.005,(1+separate(hi))/2+.005))
