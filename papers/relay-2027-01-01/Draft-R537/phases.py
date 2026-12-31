"""Independent construction of the common-time test and the wrong-age probability."""
from math import sqrt, comb
from fractions import Fraction as F
from itertools import combinations
import numpy as np

def conv(a,b):
    c={}
    for i,u in a.items():
        for j,v in b.items():c[i+j]=c.get(i+j,0)+u*v
    return c

def distance(a):
    return sum(F((a.get(j,0)-a.get(j-1,0))**2,a.get(j,0)+a.get(j-1,0))
               for j in set(a)|{i+1 for i in a})/sum(a.values())

def panel(a,cyclic=False):
    n=len(a)
    modes=np.array(list(a))
    e=(modes[:,None]+np.array([0,1])).reshape(-1)
    if cyclic:e%=3
    h=np.sqrt(np.array(list(a.values()),float)/sum(a.values()))
    t=np.kron(h,np.ones(2)/sqrt(2))
    u=t*np.exp(2j*np.pi*np.tile([0,1],n)/3)
    P=np.zeros((2*n,2*n))
    for k in set(e):
        x=t*(e==k)
        P+=np.outer(x,x)/(x@x)
    assert np.max(abs(P@P-P))<2e-12
    check=np.linalg.norm(P@t)
    assert abs(check-1)<1e-12
    w=np.linalg.norm(P@u)**2
    return w
a={0:1}
last=F(1)
for k in range(1,81):
    a=conv(a,{0:7,1:1,2:1})
    exact=F(1,4)+F(3,8)*distance(a)
    floor=F(1,4)+F(3,4)/(1+F(16*k,9))
    upper=F(1,4)+F(3,4)*(1-F(7,9)**(k+1))/(F(2,9)*(k+1))
    assert floor<=exact<=upper and exact<last
    last=exact
    for x in [1,4]:
        b={x*i:v for i,v in a.items()}
        assert abs(panel(b)-float(exact if x==1 else 1))<1e-11
    m=(1-F(2,3)**k)/3
    z=1-2*m
    cyc=1-3*(z*m/(z+m)+m/4)
    assert abs(panel(a,True)-float(cyc))<1e-11
    if k in (1,2,3,8,32,80):
        print(f"k={k:2d} same three ticks. Cyclic {float(cyc):.8f}, ordinary {float(exact):.8f}, widened 1.00000000")
    if k==3:
        assert exact==F(213448949,412234920)
        assert cyc==F(125,372)
for n in range(81):
    assert distance({j:comb(n,j) for j in range(n+1)})==F(2,n+1)
print("80 exact brackets. All 81 fair binomials attain the variance bound.")
# Scan lifts of the same three-age representation, all weights positive.
first={}
for j in range(1,24,3):
    for h in range(2,25,3):
        a={0:1}
        for k in range(1,25):
            a=conv(a,{0:1,j:1,h:1})
            if any(i+1 in a for i in a):break
        pred=min((max(0,u)+max(0,v)+max(0,-u-v)
                  for u in range(-24,25) for v in range(-24,25) if u*j+v*h==1),default=25)
        assert (k if any(i+1 in a for i in a) else 25)==pred
        first[j,h]=pred
assert first[4,8]==25 and first[1,2]==1
print("64 labelled lifts checked through k=24. First adjacent mode for energies (0,10,23) at k=%d."%first[10,23])
# Sharp return versus an inaccessible record in a two-branch pure launch.
for p in [F(1945993,2086080),.9737664967033722,.5,.25]:
    p=float(p)
    for c in np.linspace(0,1,251):
        env=np.array([[1,0],[c,sqrt(1-c*c)]])
        psi=np.diag(np.sqrt([p,1-p]))@env
        R=np.linalg.eigvalsh(psi@psi.T)[-1]
        G=(1+sum(abs(np.linalg.eigvalsh(env.T@np.diag([p,p-1])@env))))/2
        assert abs((2*G-1)**2+(2*R-1)**2-1-(2*p-1)**2)<3e-12
print("1004 pure notebook overlaps satisfy the optimal return and guessing identity.")
