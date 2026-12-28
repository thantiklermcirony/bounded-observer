"""Exact moment certificate and numerical controls for the three-base-time criterion."""
import numpy as np
from fractions import Fraction as frac
from itertools import combinations_with_replacement
def moment(z):
    u=sum(z)/len(z)
    return sum(v*(v-2*u)**2 for v in z)/len(z)
def circle(angles):
    # integer multiples of pi/2 for an exact check
    z=[frac([0,1,2,1][(a-b)%4]) for a in angles for b in angles]
    u=sum(z)/len(z)
    p=1-u
    r=1-4*u+2*sum(v**2 for v in z)/len(z)
    w=1-9*u+12*sum(v**2 for v in z)/len(z)-4*sum(v**3 for v in z)/len(z)
    ok=r==(2*p-1)**2 and w==p*(4*p-3)**2
    assert ok==(moment(z)==0 and sum(v*v for v in z)/len(z)==2*u*u)
    assert ok==(len(set(angles))==1 or (len(set(angles))==2 and angles.count(angles[0])*2==len(angles)))
    return 1
print(sum(circle(angles) for d in range(1,11) for angles in combinations_with_replacement(range(4),d)),
      "exact quarter-turn multisets checked, including multiplicities.")
# Equilateral phase case with weights 2/3,1/6,1/6 must be allowed at one time.
tri=[0,0,0,0,1,2]
z=[frac(0) if a==b else frac(3,2) for a in tri for b in tri]
assert moment(z)==0 and sum(z)/len(z)==frac(3,4)
def P(E,t):
    return abs(np.exp(1j*t*np.asarray(E)).mean())**2
def test(E,t):
    p=P(E,t)
    return max(abs(P(E,2*t)-(2*p-1)**2),abs(P(E,3*t)-p*(4*p-3)**2))
times=1/np.sqrt([1,2,3])
assert test(np.array(tri)*2*np.pi/3,1)<1.e-13
print('Unequal three-phase triangle with weights 4,1,1 passes one base time.')
s,t,_=times
E=np.array([a*np.pi/s+b*np.pi/t for a in (-1,1) for b in (-1,1)])
assert len(set(E))==4
for n in range(1,101):
    assert abs(P(E,n*s)-np.cos(np.pi*n*s/t)**2)<1.e-12
    assert abs(P(E,n*t)-np.cos(np.pi*n*t/s)**2)<1.e-12
    for base in (s,t):assert abs(P(E,n*base)-np.cos(n*base*(np.pi/s+np.pi/t))**2)<1.e-12
gaps=[test(E,v) for v in times]
assert max(gaps[:2])<1e-12 and gaps[-1]>.01
print('Four energies. 100 multiples per first and second base time imitate balanced pairs.')
print('Maximum identity errors %.8f %.8f %.8f'%tuple(gaps))
for a in [0,.5,2,18,100.25]:
    assert max(test([1-a,1+a]*4,v) for v in times)<1.e-12
print('Scalar and balanced controls passed.')
