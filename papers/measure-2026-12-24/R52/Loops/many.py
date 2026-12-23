"""Local readout after a product launch of many gravitating squares."""
from math import comb, pi, sqrt
from fractions import Fraction as F
import numpy as np

omega=10**6
Y=10*pi*sqrt(5)/omega
if not __debug__:raise RuntimeError('Enable assertions')
assert 4*F('1.9997')**3>31 and 1+(1-F('.000071'))**3>F('1.9997')
assert 10*F(22,7)*F('2.237')<71 and F('2.237')**2>5
assert F(71,31)*(14143+2)/10**8<F('.000325')
assert F('.001625')**2<F('.000003')
assert F('.0068')**2<F('.00005') and (F('.972')-F('.0055'))**2>F('.93')
assert F('.972')**2<F('.945')
def prob(n,N):
    x=np.exp(-(np.arange(N)+.5)*Y/N)
    e=2*np.arange(2*n-1,dtype=float)[:,None]
    weight=np.array([comb(2*n-2,int(r))/4**(n-1) for r in range(2*n-1)])
    def h(v): return np.sqrt((1+x**3)**2+x**4*(e+v)/(2*n))
    u,v,w=h(0),h(2),h(4)
    # Rationalized generator gaps avoid near-cancellation at large n.
    a=4*omega*Y*(x/(v+u)).mean(axis=1)
    b=4*omega*Y*(x/(w+v)).mean(axis=1)
    return weight@(np.abs(np.exp(1j*a)+np.exp(-1j*b)-2)**2/16)
for n in [1,2,4,8,16,32,64,128,256,512,1024]:
    p,q=prob(n,64),prob(n,256)
    assert abs(q-p)<1e-8
    assert sqrt(q) <= .0013+omega*Y*(sqrt(2*(n-1))+2)/(31*n)
    print(f"{n:4} squares, probability {q:.10f}")
print("Timing and large-n bounds passed.")
