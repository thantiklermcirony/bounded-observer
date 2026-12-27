"""R249. Integer enclosure of a finite autonomous receiver over a time interval.
Actual evolution is never rounded. We enclose the error of a rounded surrogate.
"""
from fractions import Fraction as Q
from math import factorial,isqrt
import numpy as np
n=256
W=321
L=n+W
M=4*L
D=M+1
S=2**47
step=Q(1,2)
a=Q(4,25)
b=Q(2,5)
order=17
start=336
end=577
assert end==L
def above_sqrt(x,d=10**12):
    return Q(isqrt(x.numerator*d*d//x.denominator)+1,d)
def up(x,d):return -((-x*d)//1)
def decimal(x,upper):
    d=10**9
    v=up(x,d) if upper else x*d//1
    return f"{v//d}.{v%d:09d}"
def advance(v):
    # exp(B/2), B real skew, lower diagonal (4/25,2/5,1,1,...).
    # All numerator operations signed int64. Explicit bounds before computing.
    z=v.copy()
    y=v.copy()
    for k in range(1,order+1):
        assert -5*S<int(z.min()) and int(z.max())<5*S
        assert -5*S<int(y.min()) and int(y.max())<5*S
        part=z[:-1]*25
        part[0]=4*z[0];part[1]=10*z[1]
        q=np.empty_like(z)
        q[0]=-4*z[1]
        q[1:]=part
        q[1]-=10*z[2]
        q[2:-1]-=25*z[3:]
        z=q//(50*k)
        y+=z
    return y
assert 250*S<2**63
v=np.zeros(D,dtype=np.int64);v[0]=S
# Rounding in each computed term is below sqrt(D)/S in norm. Earlier
# errors have summed propagation factor at most e<3. Operator norm ||B/2||<=1.
# Each start has norm <=2 by induction from the total error bound.
roundoff=3*order*above_sqrt(Q(D))/S
remainder=Q(6,factorial(order+1))
eps=2*end*(roundoff+remainder)
assert eps<Q(1,1000000)
worst=0
rows=[]
for k in range(1,2*end+1):
    v=advance(v)
    if k>=2*start:
        z=sum(int(x)**2 for x in v[:L])
        if z>worst:
            worst=z
            peak=k
    if k%2==0:
        z=sum(int(x)**2 for x in v[:L])
        rows.append(z)
# The second derivative norm is constant by unitarity and equals ||B^2 |0>||.
accel=a*above_sqrt(a*a+b*b)
gap=step*step*accel/8
ampl=above_sqrt(Q(worst,S*S))+eps+gap
clock=1-ampl**2
# Sine input, matched output. 1-n sin^2(pi/2(W+1)), pi<355/113.
signal=1-Q(n)*Q(355,226*(W+1))**2
ok=clock*signal
assert ok>Q(99,100)
print("Sites per instrument",W,"flight steps",n,"write at",L,"last layer",M)
print("Single inspection anywhere from",start,"to",end,"inclusive.")
print("Largest grid estimate of late amplitude at time",str(Q(peak,2)))
print("Rounded evolution error <=",decimal(eps,True))
print("Between-grid amplitude allowance <=",decimal(gap,True))
print("Clock beyond write, probability >=",decimal(clock,False))
print("Conditional signal at the output >=",decimal(signal,False))
print("Local intact label, probability >=",decimal(ok,False))
print("Mean input energy 2, standard deviation 4/25, in units of the bulk hopping.")
if __name__=="__main__":
    import sys,json
    if '--points' in sys.argv:
        print(json.dumps([round(1-z/S**2,10) for z in rows],separators=(',',':')))
