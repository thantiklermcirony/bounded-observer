"""Six-state comparison experiment. Rational crossover and independent 3x3 replay."""
from fractions import Fraction as Q
import numpy as np


def levels(t,s):
    r=1-3*s
    same=2*s-3*s*s
    tilt=same+r*r*t/2
    D=2*s*(1-s)+r*r*t/2+r*s*(2-t)/2
    Z=2*s*(1-s)+r*r*t+r*s*t
    assert Z-D==r*(t-2*s)/2
    assert tilt-same-(1-3*same)*s==r*(Z-D)
    assert 2*D+Z==4*tilt
    d,z=D/(2*D+Z),Z/(2*D+Z)
    assert (2*d**3+z**3)-(2*d**2+z**2)+Q(2,9)==2*(z-d)**3/9
    return same,tilt,z


def cost(t,noise,K,target=.99):
    s=noise/3
    src=1.
    for _ in range(K):
        den=2-4*s+6*s*s
        src*=4/den
        s=(s+s*s)/den
    r=1-3*s
    p=2*s-3*s*s+r*r*t/2
    z=(2*s*(1-s)+r*r*t+r*s*t)/(4*p)
    first=z
    if t<=2*s:
        return first,None,None
    trials=2*src/p
    for j in range(200):
        if z>=target:
            return first,j,trials
        den=1+(1-z)**2/2+z*z
        z=(z+z*z)/den
        trials*=4/den
    raise AssertionError("unresolved near tie")


def source(v,s):
    return s*np.eye(3)+(1-3*s)*np.outer(v,v)/(v@v)


def branch(A,B,sign):
    M=(A+B+sign*(A@B+B@A))/4
    rate=M.trace()
    return (M/rate if rate>0 else None),rate


def run(a,e,j):
    x,y,z=np.eye(3)
    s=float(e)/3
    planes=[]
    for base in (x,y):
        P=source(base,s)
        for sign in [-1,1]:
            R=source(base+float(a)*sign*z,s)
            M,tilt=branch(P,R,-1)
            planes.append(M)
    _,same=branch(P,P,-1)
    est=(1-np.sqrt(1-3*same))/3
    assert abs(s-est)<1e-13
    W=sum(planes)/4
    s0,t0,z0=levels(a*a/(1+a*a),e/3)
    assert np.allclose([same,tilt,W[2,2]],[float(s0),float(t0),float(z0)])
    assert np.allclose(W,np.diag([(1-float(z0))/2]*2+[float(z0)]))
    for _ in range(j):
        W,_=branch(W,W,1)
    _,p=branch(W,W,1)
    return float(z0),W[2,2],p


a=Q(1,10)
t=a*a/(1+a*a)
tie=3*t/2
print("tilt fraction",t,"critical admixture",tie)
print(" noise      first Z      Z after 21   next plus")
for e in [Q(0),Q(1,200),Q(1,100),tie,Q(1,50),Q(1,20)]:
    z0,z,p=run(a,e,21)
    assert np.sign(z0-1/3)==np.sign(float(tie-e)) or e==tie
    if e==tie:
        assert abs(p-2/3)<1e-10
    print(f"{float(e):.6f}   {z0:.9f}   {z:.9f}   {p:.9f}")
print("noise 5%, independent pair preparation, stop at Z >= 0.99")
opts=[]
for k in range(13):
    z,n,c=cost(float(t),.05,k)
    print(f"pre {k:2} initial Z {z:.7f}   "+("cannot reach 0.99" if n is None else
          f"post {n:2}  mean total source copies {c:.6e}"))
    if n is not None:
        opts.append((c,k,n))
best=min(opts)
print("Best of these 13 schedules: pre",best[1],"post",best[2])
for k in [1,2]:
    _,j,_=cost(float(t),.05,k)
    assert (j is None)==(k==1)
print("One preliminary round fails at 5%. Two suffice to change the limiting state.")
