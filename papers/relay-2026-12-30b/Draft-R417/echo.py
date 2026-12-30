"""R417. Exact gap collisions, reflected signatures, finite recovery and a scalar test."""
from collections import Counter,defaultdict
from fractions import Fraction as F
from itertools import combinations, product
from math import comb,cos,pi,sqrt
import numpy as np

def gaps(x):
    return tuple(sorted(b-a for a,b in combinations(x,2)))

def echo(x):
    # Amplitude numerator at denominator m^2.
    c=Counter()
    for i in x:
        c[2*i]+=len(x)
        for j in x:
            c[i+j]-=2
    y=Counter()
    for i,a in c.items():
        for j,b in c.items():
            y[abs(i-j)]+=a*b
    return tuple(sorted((k,v) for k,v in y.items() if v))

def radical(x):
    # cos(3*pi*k/5) in basis (1, sqrt(5)) multiplied by four
    table=[(4,0),(1,1),(-1,1),(1,-1),(-1,-1),(-4,0)]
    a=b=0
    for k,v in echo(x):
        i=(3*k)%10
        r,s=table[min(i,10-i)]
        a+=r*v
        b+=s*v
    return F(a,4*len(x)**4),F(b,4*len(x)**4)

def measure(x,t):
    psi=np.ones(len(x))/np.sqrt(len(x))
    D=np.diag(np.exp(-1j*t*np.array(x)))
    R=np.eye(len(x))-2*np.outer(psi,psi)
    return abs(psi@D@D@psi)**2,abs(psi@D@R@D@psi)**2

def canon(x):
    return min(x,tuple(x[-1]-t for t in x[::-1]))

x,y=(0,1,4,10,12,17),(0,1,8,11,13,17)
assert gaps(x)==gaps(y) and canon(x)!=canon(y)
print('Same gaps',gaps(x))
for u in (x,y):
    a,b=radical(u)
    ordinary,changed=measure(u,3*pi/5)
    assert abs(changed-float(a)-sqrt(5)*float(b))<1e-13
    print(u,'ordinary %.9f  echo %.9f = %s + (%s)*sqrt(5)'%(ordinary,changed,a,b))
assert abs(measure(x,3*pi/5)[1]-measure(y,3*pi/5)[1])>.53
# All six-element subsets of the integer interval with minimum zero, width <= 17.
cases=defaultdict(set)
for tail in combinations(range(1,18),5):
    u=(0,)+tail
    cases[gaps(u)].add(canon(u))
assert cases[gaps(x)]=={canon(x),canon(y)}
count=sum(map(len,cases.values()))
n=0
for bucket in cases.values():
    if len(bucket)>1:
        n+=1
        assert len({echo(u) for u in bucket})==len(bucket)
print(count,'spectra up to translation/reflection,',len(cases),'ordinary curves,',n,'ambiguous classes')
print('No collisions after the full reflected curve on this grid.')
# Exact Newton identity: infer gap cosines as multiset roots, given n readings.
def recover(u):
    # Rational cos(h)=3/5. Generate all needed cos(k*h) exactly.
    n=comb(len(u),2)
    t=[F(1),F(3,5)]
    while len(t)<=n*max(u):
        t.append(2*t[1]*t[-1]-t[-2])
    C=[sum(t[k*g] for g in gaps(u)) for k in range(n+1)]
    # cos^r(x) = 2^-r sum comb(r,j) cos((r-2j)*x)
    p=[sum(comb(r,j)*C[abs(r-2*j)] for j in range(r+1))/2**r for r in range(n+1)]
    e=[F(1)]
    for k in range(1,n+1):
        e.append(sum((-1)**(i-1)*e[k-i]*p[i] for i in range(1,k+1))/k)
    poly=[(-1)**k*w for k,w in enumerate(e)]
    for g in gaps(u):
        root=t[g]
        for j in range(1,len(poly)):
            poly[j]+=poly[j-1]*root
        assert poly.pop()==0
    assert poly==[1]
    return e

assert recover(x)==recover(y)
for tail in combinations(range(1,9),4):
    recover((0,)+tail)
print('72 exact polynomial reconstructions, including repeated gaps')

# Conservative rational continuations. Exact rational intervals bracket sqrt(5).
root=F(2236067977499,10**12)
assert root**2<5<(root+F(1,10**12))**2
p=F(1,54)+(root+F(1,10**12))/162
q=F(7,18)+13*root/162
def tail(n,k,p):
    return sum(comb(n,i)*p**i*(1-p)**(n-i) for i in range(k,n+1))

print("max systematic probability error | trials | threshold | two error bounds")
for hundredths,n,k in [(0,12,3),(1,14,4),(2,15,4),(5,21,6),(10,38,11)]:
    delta=F(hundredths,100)
    lo=tail(n,k,p+delta)
    hi=1-tail(n,k,q-delta)
    assert max(lo,hi)<F(1,100)
    print('%4.2f %2d %2d %.8f %.8f'%(float(delta),n,k,float(lo),float(hi)))
# Two drifting reference actions and one intervention. Exact assumption test.
def fit(points,x):
    y=F(0)
    for i,a in points:
        w=F(1)
        for j,_ in points:
            if j!=i:
                w*=F(x-j,i-j)
        y+=a*w
    return y
for r in range(7):
    for sign in (1,-1):
        def meter(t,a):
            return (2*t+3)**r+sign*(1+(t-2)**(2*(r//2)))*a
        pilots=[[(t,meter(t,v)) for t in range(j,2*r+2,2)] for j,v in enumerate([F(1),F(1,4)])]
        t=2*r+2
        c,d=(fit(pt,t) for pt in pilots)
        for v in (p,q):
            assert 1+(meter(t,v)-c)*F(-3,4)/(d-c)==v
print('Shared affine response | degrees 0 to 6 | exact pilot check passed')
