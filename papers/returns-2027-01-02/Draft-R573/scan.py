"""R573. Matched pairs under discrete, mixed, distorted and drifting designs."""
import numpy as np
from scipy.special import expit
from paired import background
from math import log, sqrt, exp

H, J, n = 6., 8192, 700_000
alpha = .01
cases = [(3,1,0),(4,1,0),(5,1,0),(3,2/3,0),(3,1,1/3)]
rad = sqrt(2*log(4*len(cases)/alpha)/n)
# For |shift| <= 3, a signed difference of two g shifts:
bias = 2*exp(-2*(H-3))+2*H/J
def g(x):
    return expit(-2*x)

def run(d,meter,drift):
    rng = np.random.default_rng(573100+d+int(100*meter)+int(100*drift))
    def control():
        return -H+(rng.integers(0,J,n)+.5)*2*H/J
    k=2*(d-2)/(d*meter)
    # Mixed discrete and continuous scale pairs. Shape and scale correlated.
    sel=rng.random(n)<.6
    x=np.where(sel,-1.6,rng.uniform(-1.5,-.5,n))
    y=np.where(sel,1.25,rng.uniform(.8,1.7,n))
    swap=rng.random(n)<.5
    x,y=np.where(swap,y,x),np.where(swap,x,y)
    a=np.where(sel,background(d,True),background(d,False))
    c=np.log(a/50)
    h=control()
    u=control()
    def reads(z):
        trigger=(rng.random(n)<expit(2*z)).astype(int)
        target=(rng.random(n)<g(h+z)).astype(int)
        assert np.max(abs(c+(k+drift)*z))<=3 and np.max(abs(z))<=3
        # Physical model simulated with an exponential exposure jitter.
        phase=np.exp(u+c+(k+drift)*z)*rng.exponential(size=n)
        sign=np.where(rng.random(n)<(1+np.cos(phase))/2,1,-1)
        return trigger,target,sign
    b0,t0,v0=reads(x)
    b1,t1,v1=reads(y)
    A=2*H*np.mean((b1-b0)*(v0-v1))
    C=2*H*np.mean((b1-b0)*(t0-t1))
    uA=4*H*rad+bias
    uC=2*H*rad+bias
    assert C>uC and A>uA
    interval=((A-uA)/(C+uC),(A+uA)/(C-uC))
    assert interval[0]<=k+drift<=interval[1]
    if drift: assert k<interval[0]
    ideal=np.mean((expit(2*y)-expit(2*x))*(y-x))
    assert abs(C-ideal)<.03 and abs(A-(k+drift)*ideal)<.06
    print('d=%d meter=%.4f drift=%.4f A=%.5f C=%.5f ratio=%.5f band=[%.5f,%.5f]'%
          (d,meter,drift,A,C,A/C,*interval))

print('iid pairs per case',n,'log half-width',H,'grid',J)
print('bounds include truncation, midpoint error, simultaneous sampling at 99%, display rounded')
for case in cases:run(*case)
# Check integrated contrasts and the worst allowed endpoint shifts.
u=-H+(np.arange(J)+.5)*2*H/J
for a,b in [(-3.,3.),(-3.,2.),(-.7,.3),(0.,0.),(1.,-2.3)]:
    contrast=2*H*np.mean(g(u+a)-g(u+b))
    assert abs(contrast-(b-a))<=bias
    if a==b:assert contrast==0
print('Five deterministic finite-window contrasts within analytic bound %.7f'%bias)
print('Both the powered detector and within-pair action drift can imitate dimension four.')
