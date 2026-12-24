"""Clock ratio, order and converse. Exact checks with small integer words."""
from fractions import Fraction as F
from itertools import product,accumulate
from math import log,exp,sqrt
def depth(y):
    left=list(accumulate(y,max))
    right=list(accumulate(y[::-1],max))[::-1]
    top=[min(l,r) for l,r in zip(left,right)]
    d=max(a-b for a,b in zip(top,y))
    return d,[a-F(d,2) for a in top]
def brute(y):
    return max(min(y[j],y[k])-y[i] for i in range(len(y))
               for j in range(i+1) for k in range(i,len(y)))
for y in product(range(4),repeat=6):
    d,z=depth(y)
    assert d==brute(y)
    assert max(abs(v-w) for v,w in zip(z,y))==F(d,2)
    m=y.index(max(y))
    b=[float(a)-.0001*abs(i-m) for i,a in enumerate(z)]
    t=[(-1 if i<m else 1)*sqrt(b[m]-a) for i,a in enumerate(b)]
    assert all(a<c for a,c in zip(t,t[1:]))
    assert max(abs(b[m]-s*s-a) for s,a in zip(t,b))<1e-12
print("4096 ordered records, exact depths and smooth witnesses passed")
def sec(x,y,z,r):
    return (x*r+z)/(1+r)-y
def threshold(x,y,z,e):
    l,h=sorted((x,z))
    a=y-l+2*e
    if a>0:return max(1,(h-y-2*e)/a)
    if a<0 or h>l:return float('inf')
    return 1
count=0
for x,y,z in product(range(-3,4),repeat=3):
    for k in [F(1),F(11,10),F(2),F(20)]:
        l,h=sorted((x,z))
        q=(k*l+h)/(1+k)-y
        assert q==min(sec(x,y,z,k),sec(x,y,z,1/k))
        assert q<=sec(x,y,z,(k+1/k)/2)
        for e in (F(0),F(1,2),F(2)):
            assert (q<=2*e)==(k>=threshold(x,y,z,e))
            count+=1
print(count,"sharp ratio and tolerance cases passed")
def rat(a,v=F(2)):
    return (1+(v-a)**2)**2*(1+(v+a)**2)/(1+a*a)**3
# Positive partial sum of log(x) using (x-1)/(x+1).
def log_low(x):
    u=(x-1)/(x+1)
    assert 0<u<1
    return 2*(u+u**3/3+u**5/5)
assert log_low(rat(F(5,4)))/18>F(28,1000)
assert log_low(F(221,181))/6>F(33,1000)
assert F(28,1000)-F(5,10000)>F(2,1000)
for w in (0,.9,1.25,1.5,3):
    x,y,z=[log(1+(w+2*i)**2)/6 for i in (-1,0,1)]
    e=log(1.001)
    k=threshold(x,y,z,e)
    print(f"w={w:4.2f}  least ratio {k:.6f}  min gaps {sec(x,y,z,1):+.6f} {sec(x,y,z,2):+.6f} {x-y:+.6f}")
    if w==1.5:assert 1<k<2
    if w==3:assert k==1
    if w<=1.25:assert k>2
    if w<=.9:assert k==float('inf')
print("PASS")
