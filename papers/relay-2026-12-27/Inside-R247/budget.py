"""Test exact budget, bare shell vs convex filling and observations with finite resolution."""
import numpy as np
from math import sqrt, floor
from scipy.optimize import minimize_scalar
from fractions import Fraction as Q

def shell(M,R,d):
    if M*d <= -R:return 0.
    if M*d >= R:return 2*R*d
    return (R+M*d)**2/(2*M)

def filled(M,R,d):
    return shell(M,R,max(0,d))

# Independent check against maxima on two-dimensional sections.
rng=np.random.default_rng(247)
checks=0
for _ in range(80):
    M,R,c,v=rng.uniform(.1,2,4)
    beta=v-c
    def goal(z):
        y=R-z
        return beta*z+(R*R-y*y)/(2*M)
    best=-minimize_scalar(lambda z:-goal(z),bounds=(0,2*R),method="bounded").fun
    best=max(best,goal(0),goal(2*R))
    assert abs(best-shell(M,R,beta))<1e-9
    for fill in [False,True]:
        bound=(filled if fill else shell)(M,R,beta)
        d=beta if not fill else max(beta,0)
        end=max(-R,min(R,-M*d))
        x=np.array([[R,0],[end,0]]) if not fill or beta>=0 else np.zeros((2,2))
        h=(x*x).sum(1)/(2*M)
        if fill:h[0]=R**2/(2*M)
        exact=h[0]-h[1]+v*(x[0,0]-x[1,0])-c*np.linalg.norm(x[0]-x[1])
        assert abs(exact-bound)<1e-10
        X=rng.normal(size=(2,1000,2))
        X*=R*rng.uniform(size=(2,1000,1))**.5/np.linalg.norm(X,axis=2,keepdims=True)
        H=(X*X).sum(2)/(2*M)
        if fill:H+=rng.uniform(size=H.shape)*(R**2/(2*M)-H)
        work=H[0]-H[1]+v*(X[0,:,0]-X[1,:,0])-c*np.linalg.norm(X[0]-X[1],axis=1)
        assert work.max()<bound+1.e-10
        checks+=len(work)
print(checks,"random pairs plus 160 attaining pairs. Bare and filled windows passed.")
print("M=8 R=1 c=0.5. v, budget on shell, filled budget")
for v in (0,.375,.4375,.5,.5625,.625,.75):
    print(v,shell(8,1,v-.5),filled(8,1,v-.5))
# Collinear relativistic threshold. m=3, c=1/2, initial momentum 4.
m=3;c=.5;p=4
q=m*c/sqrt(1-c*c)
def usable(z):return sqrt(m*m+z*z)-c*z
B=usable(p)-usable(q)
assert abs(B-(3-1.5*sqrt(3)))<1e-13
assert floor(B/.375)==1
print("Mass 3, fast momentum 4, slow c=1/2. Max work %.9f. One 3/8 payment only."%B)

# For v−c=w=1/4 the maximizing segment has length L. Equal payout uses
# unevenly spaced momenta. Mean lab loss over the L steps is 3/4.
# The lab velocity is centered at 3/4, total mass L^3 and R=L/2.
for L in (4,10,100,1000):
    M=L**3
    R=Q(L,2)
    epsilon=R**2/(2*M)
    w=Q(1,4)
    delta=Q(1,L)
    d=Q(1,4)
    assert M*d>=R and w*w==8*M*epsilon*d*d*delta*delta
    print("capacity %d, mass %d, excess %.9g, minimum distance %.9g"%(L,M,epsilon,delta))

# Test the first-principles velocity reconstruction for a tilted anisotropic support.
# Radiation h(t)=b.t+sqrt(t^T A t). Exact exhaustion by comparison along each ray.
b=np.array([.125,-.025])
A=np.array([[1.,.25],[.25,.25]])
def h(t):return t@b + np.sqrt(((t@A)*t).sum(-1))
angles=np.linspace(0,2*np.pi,4096,endpoint=False)
directions=np.array([np.cos(angles),np.sin(angles)]).T
for n in [1.,.75,1.05,1.2]:
    u=np.array([1.,-1.]);v=b+n*A@u/sqrt(u@A@u)
    vec=directions@v-h(directions)
    if n<=1:assert vec.max()<1e-12
    else:assert vec.max()>0
print("Tilted anisotropic example. 4 velocity scans, 4096 directions each.")
