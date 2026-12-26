"""Test R192's finite acquisition error bounds on noncommuting two-state generators."""
from math import cos,sin,sqrt
from random import Random
rng=Random(9281)
def moments(a,t):
    w=sqrt(sum(y*y for y in a[1:]))
    eig=(a[0]-w,a[0]+w)
    # Return written in terms of the mean frequency and splitting.
    q=2*(1-cos(a[0]*t)*cos(w*t))/(t*t)
    m=sum(x*x for x in a)/1
    assert abs(m-sum(v*v for v in eig)/2)<1e-10
    M=sum(v**4 for v in eig)/2
    assert -1e-8<=m-q<=t*t*M/12+1e-8
    return q,m,M,2*w*w
def run(X,D,s,t):
    plus,zero,minus=[moments(tuple(x+c*d for x,d in zip(X,D)),t) for c in (s,0,-s)]
    profile=s*s*sum(x*x for x in D)
    assert abs(.5*(plus[1]+minus[1])-zero[1]-profile)<1e-10
    assert abs(.5*(plus[3]+minus[3])-zero[3]-2*(profile-s*s*D[0]**2))<1e-10
    e=.00003
    readings=[y[0]+rng.uniform(-e,e) for y in (plus,zero,minus)]
    point=.5*(readings[0]+readings[2])-readings[1]
    lo=point-2*e-t*t*zero[2]/12
    hi=point+2*e+t*t*(plus[2]+minus[2])/24
    assert lo<=profile+1e-8 and hi>=profile-1e-8
    return lo,hi
for _ in range(10000):
    run([rng.uniform(-4,4) for _ in range(4)],[rng.uniform(-2,2) for _ in range(4)],
        rng.uniform(.2,2),rng.uniform(.002,.7))
print("10000 two-state compensated moment cases passed, with bounded additive errors.")
for d in (0,1):
    lo,hi=run([0,1,0,0],[0,0,0,d],1,.125)
    print(f"X=sigma_x, D={d} sigma_z. Inferred source mean square in [{lo:.7f},{hi:.7f}] before positivity.")
    if d:assert lo>.99
    else:assert hi<.01
