"""Exact sample inversion and a separate finite-level convergence check. Standard Python."""
from fractions import Fraction as Q
from math import pi, sqrt, sin, exp, cos
from cmath import exp as cexp
from itertools import combinations_with_replacement

def add(f,g):
    p = [Q(0)]*max(len(f),len(g))
    for a in [f,g]:
        for j,x in enumerate(a): p[j]+=x
    while len(p)>1 and not p[-1]: p.pop()
    return p

def scale(f,c): return [v*c for v in f]

def mul(f,g):
    out=[Q(0)]*(len(f)+len(g)-1)
    for i,a in enumerate(f):
        for j,b in enumerate(g): out[i+j]+=a*b
    return out

def divexact(f,g):
    out = [Q(0)]*(len(f)-len(g)+1)
    for j in reversed(range(len(out))):
        a=f[-1]/g[-1] if len(f)==len(g)+j else 0
        out[j]=a
        f=add(f,[Q(0)]*j+scale(g,-a))
    return out if f==[0] else None

def factor(k,b):
    # x=cos(2t). 1 + eta/2*(1-T_k(x)).
    r=b*k/(1+b*k)
    eta=4*r*r/(1-r*r)**2
    a,c=[Q(1)],[Q(0),Q(1)]
    for _ in range(1,k):
        a,c=c,add([Q(0)]+scale(c,2),scale(a,-1))
    return add([1+eta/2],scale(c,-eta/2))

def at(p,x):
    a=Q(0)
    for c in p[::-1]: a=a*x+c
    return a

def interpolate(p):
    # Distinct rational cosine nodes. Use the degree for this integer-grid replay.
    xs=[Q(j,len(p)) for j in range(len(p))]
    ys=[at(p,x) for x in xs]
    poly=[Q(0)]
    for j,x in enumerate(xs):
        t=[ys[j]]
        for i,v in enumerate(xs):
            if i!=j: t=mul(t,[-v/(x-v),1/(x-v)])
        poly=add(poly,t)
    return poly

grid=[(k,Q(g,k)) for k in (1,2,3,4) for g in (1,3)]
# Include a lower frequency whose zeros are contained in a higher one's.
grid.append((2,Q(1,6)))  # r=1/4 at k=2 has the same height as r=1/2 at k=1.
pool={key:factor(*key) for key in grid}
n=0
for modes in combinations_with_replacement(grid,3):
    orig=[Q(1)]
    for key in modes: orig=mul(orig,pool[key])
    a=interpolate(orig)
    assert a==orig
    got=[]
    for key in sorted(grid,reverse=True):
        while len(a)>=len(pool[key]):
            quotient=divexact(a,pool[key])
            if quotient is None:break
            a=quotient
            got.append(key)
    assert a==[1] and sorted(got)==sorted(modes)
    n+=1
print(n,"exact rational reconstructions, including repetitions and shared complex zeros.")
f,g=factor(1,Q(1)),factor(2,Q(3,2))
assert at(f,0)==Q(17,9) and at(g,0)==Q(625,49)
assert at(g,-1)==1
print("Filtered V at pi/4:", *[f"{float(at(a,0))**(-.25):.8f}" for a in (f,mul(f,g))])
assert all(abs(sin(.8*j/3)**2-sin((.8+3*pi)*j/3)**2)<2e-12 for j in range(120))
print("Aliasing control at delta=1/3 passed at 120 points.")

d=Q(3,5)
eps=Q(3,100000)
assert (Q(11,7)+d)*(1+Q(1,100000))*Q(1,100000)<eps
assert Q(1414,1000)**2 < 2
bound=(d-d**3/6)*Q(1414,1000)/29-d**2/32-eps
assert bound>Q(1,64)
assert 20480*eps**2<Q(19,10**6) and 20480//64**2==5
# Lower Taylor bound for exp(5).
s=term=Q(1)
for j in range(1,13):
    term*=Q(5,j)
    s+=term
assert s>Q(1000,7)
print("Certified slow amplitude >",f"{float(bound):.8f}", "and fast amplitude < 0.00003.")
print("20480 trials. Error caps 0.007 and 0.000019 under the stated hypotheses.")

def fiber(k,b,N):
    # Even Hermite basis. Midpoint integration in x=P/sqrt(k).
    D=[[0.0]*N for _ in range(N)]
    dx=13/1152
    for j in range(1152):
        x=(j+.5)*dx
        y=b*k*x*x
        lo,hi=0.,1.
        for _ in range(56):
            v=(lo+hi)/2
            if v*(1+y/(1+b*v*v)**2)>1: hi=v
            else: lo=v
        energy=v-.5*v*v-.5*y*v*v/(1+b*v*v)
        h=[1.,sqrt(2)*x]
        for i in range(1,2*N-1):
            h.append((sqrt(2)*x*h[i]-sqrt(i)*h[i-1])/sqrt(i+1))
        h=h[::2]
        weight=energy*2*dx*exp(-x*x)/sqrt(pi)
        for i,u in enumerate(h):
            for l in range(i+1):
                D[i][l]+=weight*u*h[l]
    for i in range(N):
        for j in range(i):D[j][i]=D[i][j]
        D[i][i]+=2*k*i
    v=[1+0j]+[0j]*(N-1)
    dt=float(d)/64
    for _ in range(64):
        z=v[:]
        for i in range(1,20):
            z=[(-1j*dt/i)*sum(x*y for x,y in zip(row,z)) for row in D]
            v=[x+y for x,y in zip(v,z)]
    assert abs(sum(abs(c)**2 for c in v)-1)<2e-12
    ptr=sum(abs(c*(cexp(-1j*pi*k*i)-1)/2)**2 for i,c in enumerate(v))
    return D[1][0],ptr

for k,b in [(1,1),(2,.5)]:
    prev=None
    for N in [8,16,32]:
        a,pr=fiber(k,b,N)
        print(f"k={k}, levels={N:2d}  D20={a:.8f}  minus={pr:.9f}")
        if k==1:assert pr>float(bound)**2 and abs(a)>sqrt(2)/29
        else:assert pr<1e-25
        if N==32:assert abs(pr-prev)<1e-6
        prev=pr
print("PASS. Last rows are numerical illustrations at central momentum, not error bounds.")
