"""Certify the finite scores by rational interval arithmetic. No data files."""
from fractions import Fraction as F
from math import isqrt, comb
from itertools import product

def sqrt_bounds(x):
    den=10**17
    n=isqrt((x.numerator*den*den)//x.denominator)
    a,b=F(n,den),F(n+1,den)
    assert 0<=a and a*a<=x<=b*b
    return a,b

def atan_small(t):
    assert 0<=t<=F(1,2)
    low=sum((-1)**i*t**(2*i+1)/(2*i+1) for i in range(24))
    return low,low+t**49/49

a,b=atan_small(F(1,5))
c,d=atan_small(F(1,239))
PI=(16*a-4*d,16*b-4*c)

def circle(t):
    # Bounds for atan(t) / pi in the first octant.
    if t>F(1,2):
        a,b=circle((1-t)/(1+t))
        return F(1,4)-b,F(1,4)-a
    a,b=atan_small(t)
    return a/PI[1],b/PI[0]

def angle(a,b,c,I):
    u=a*a+b*b+2*I*a*b
    v=a*a+c*c+2*I*a*c
    D=a*a+I*(a*(b+c)-b*c)
    if D==0:return F(1,2),F(1,2)
    t2=(u*v-D*D)/(D*D)
    assert t2>0
    lo,hi=sqrt_bounds(min(t2,1/t2))
    x,y=circle(lo)[0],circle(hi)[1]
    if t2>1:x,y=F(1,2)-y,F(1,2)-x
    if D<0:x,y=1-y,1-x
    r=10**13
    return F((r*x)//1,r),-F((-r*y)//1,r)

def table(t,I):
    t,I=F(t),F(I)
    return [angle(a,b,F(1),I) for a,b in product([t,1/t],[t*t,1])]

def score(t,I):
    u,v,w,z=table(t,I)
    return ((2-u[1]-v[1]+w[0]+z[0])/4,(2-u[0]-v[0]+w[1]+z[1])/4)

def cumulative(n,p,items):
    a,b=p.numerator,p.denominator
    return F(sum(comb(n,i)*a**i*(b-a)**(n-i) for i in items),b**n)

for I in [0,F(1,2),F(51,100),F(3,4),F(9,10),F(19,20),F(99,100),1]:
    lo,hi=score(512,I)
    assert 0<=hi-lo<F(1,10**10)
    print('I',I,'average',format(float(lo),'.10f'),'bracket width < 1e-10')
for q in (1,2,4,8,16):
    print('q',q,'tangent mean',format(float(score(q**3,1)[0]),'.10f'))
for k,(a,b) in enumerate(table(512,1)):
    print('input',format(k,'02b'),'yes',format(float(a),'.10f'))
p0=(5+sqrt_bounds(F(5))[1])/8
p1=F(97569,100000)
assert score(512,1)[0]>p1
assert score(512,F(9,10))[1]<(5+sqrt_bounds(F(5))[0])/8
upper=cumulative(400,p0,range(380,401))
miss=cumulative(400,p1,range(380))
assert upper<F(578,10**6) and miss<F(973,10**6)
print('risk bounds',format(float(upper),'.10f'),format(float(miss),'.10f'))

for dimension in ('bit','qubit','trit','qutrit'):
    if dimension=='bit':
        low=high=F(3,4)
    elif dimension=='trit':
        low=high=F(7,8)
    elif dimension=='qubit':
        a,b=sqrt_bounds(F(2))
        low,high=F(1,2)+a/4,F(1,2)+b/4
    else:
        a,b=sqrt_bounds(F(5))
        low,high=(5+a)/8,(5+b)/8
    left,right=F(1,2),F(1)
    for _ in range(23):
        mid=(left+right)/2
        a,b=score(512,mid)
        if b<low:left=mid
        elif a>high:right=mid
        else:raise ValueError("interval too wide")
    assert score(512,left)[1]<low<=high<score(512,right)[0]
    print("crossing",format(float(low),'.7f'),"I lies in",
          ((10**6*left)//1)/10**6,-((-10**6*right)//1)/10**6)
for numbers in product(range(3,7),range(7),range(7),range(3,7)):
    u,v,w,z=[F(j,9) for j in numbers]
    d=abs(v-w)
    for p,r in [(u,u),(v,w),(w,v),(z,z)]:
        a=(p+r-d)/2
        b=(d+p-r)/2
        assert 0<=a<=1-d and 0<=b<=d
        assert (a+b,a+d-b)==(p,r)
print("exact message checks",4*4*7*7*4)

# Full three-label protocol. Rows refer to question A with columns N, O, C.
rewards=((7,0,6),(0,9,4),(4,0,5),(3,1,0))
swap=(0,2,1,3)
def cell(i,s):
    return rewards[i][s[0]]+rewards[swap[i]][s[1]]
def scores():
    for a,b in product(product(range(3),repeat=2),repeat=2):
        for bits in product((a,b),repeat=4):
            yield sum(cell(i,v) for i,v in enumerate(bits))
totals=list(scores())
assert len(totals)==1296 and max(totals)==38
print('one-bit full table strategies',len(totals),'maximum',max(totals))
universal=F(77,2)-F(2,32)-F(5,16)-F(35,512)
assert universal==38+F(29,512)
print('full score analytic floor at t >= 512',universal,float(universal))

def full(t,I):
    t=F(t)
    result=[]
    for a,b in product([t,1/t],[t*t,1]):
        c=F(1)
        row=[angle(a,b,c,I),angle(b,c,a,I),angle(c,a,b,I)]
        assert sum(x for x,y in row)<=1<=sum(y for x,y in row)
        result.append(row)
    return result

# Shared seed chooses a pair to merge. Each row in this dictionary
# gives the joint masses for that choice and answer, in twelfths.
pairs={(0,1):(0,0,3),(0,2):(2,0,1),(1,3):(0,2,1),(2,3):(2,0,1)}
assert all(sum(v)==3 for v in pairs.values())
assert {tuple(sorted(map(swap.__getitem__,p))) for p in pairs}==set(pairs)
reserve=[[sum(r[k] for ab,r in pairs.items() if i in ab) for k in range(3)]
         for i in range(4)]
assert reserve==[[2,0,4],[0,2,4],[4,0,2],[2,2,2]]
for I in (F(0),F(1,4),F(1,2),F(3,4),F(1)):
    data=full(512,I)
    a,b=[2*sum(r*w[i] for row,rs in zip(data,rewards)
               for w,r in zip(row,rs)) for i in (0,1)]
    assert b-a<F(1,10**10) and a>=universal
    if I<=F(1,2):
        for row,rs in zip(data,reserve):
            assert all(p>=F(r,12) for (p,_),r in zip(row,rs))
            assert sum(rs)==6
    print('I',I,'full witness',format(float(a),'.10f'),'width < 1e-10')
