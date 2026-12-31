"""Compare the two controlled words at fixed and random times."""
from math import exp,ceil,log,pi
import numpy as np
from scipy.stats import binom
from scipy.linalg import expm
from scipy.integrate import quad

I=np.eye(4)
S=I[:,[1,0,2,3]]
P=I[:,[2,3,0,1]]
assert np.trace(P.T@S@P@S)==0
times=np.linspace(0,4*pi,129)
for sign in (1,-1):
    for x in (.5,.8,1,1.7,2):
        for t in times:
            U=expm(-.5j*sign*x*t*S)
            arm1=U@(1j*S@P)
            arm2=P@U
            mean=np.linalg.norm(arm1+arm2)**2/8-1
            assert abs(mean-sign*.5*np.sin(x*t))<1e-12
        value=quad(lambda t:.5*sign*exp(-t)*np.sin(x*t),0,np.inf,epsabs=1e-12)[0]
        assert abs(value-sign*x/(2*(1+x*x)))<1e-9
        assert sign*value>=.2-1e-9
print('1290 phase comparisons and 10 integrals matched')
m=256
bound=exp(-m*.19**2/2)
assert bound<.00985
print('worst guaranteed margin after bias 0.19, Hoeffding %.9f'%bound)
for margin in (.19,.2,.25):
    print('margin %.2f iid miss including tie %.8f'%(margin,
           binom.cdf(m//2,m,(1+margin)/2)))
print('smallest n using this one-sided bound',ceil(2*log(100)/.19**2))
assert np.sin(1.5*pi)<-.99
print('a fixed wait of 1.5 pi at unit gap reverses the sign')
