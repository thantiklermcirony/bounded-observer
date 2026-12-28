"""All two-site occupations for Strings.md, using outward integer intervals.
Usage: python -B strings.py with assertions enabled.
"""
from math import isqrt
from fractions import Fraction as F

if not __debug__:
    raise RuntimeError("Assertions required")
S=10**25


def ceildiv(a,b):
    return -((-a)//b)


def point(q):
    q=F(q)
    return q.numerator*S//q.denominator,ceildiv(q.numerator*S,q.denominator)


def add(x,y):
    return x[0]+y[0],x[1]+y[1]


def neg(x):
    return -x[1],-x[0]


def times(x,y):
    t=[a*b for a in x for b in y]
    return min(t)//S,ceildiv(max(t),S)


def scale(x,q):
    q=F(q)
    t=[a*q.numerator for a in x]
    return min(t)//q.denominator,ceildiv(max(t),q.denominator)


def divide(x,y):
    assert x[0]>=0 and y[0]>0
    return x[0]*S//y[1],ceildiv(x[1]*S,y[0])


def root(x):
    assert x[0]>=0
    return isqrt(S*x[0]),isqrt(S*x[1])+1


def total(it):
    z=(0,0)
    for t in it:z=add(z,t)
    return z


def show(x):
    def one(t):
        a,b=divmod(abs(t),10**10)
        return ("-" if t<0 else "")+str(a)+"."+str(b).zfill(10)
    p=S//10**10
    return "["+one(x[0]//p)+", "+one(ceildiv(x[1],p))+"]"


terms=[(1,1,3,-6204620,1704797),(2,2,14,-5928668,2032663),
       (58,4,2**60-2,-2470368,-4242370),(60,0,2**60-1,145215322,30792316)]
assert len({x for _,l,h,_,_ in terms for x in (l,h)})==8
r=[]
v=[]
bits=range(60)
for j,l,h,a,b in terms:
    assert h.bit_count()-l.bit_count()==j
    assert all(t>>4 in (0,2**56-1) for t in (l,h))
    r.append(root(point(F(a*a+b*b,10**18))))
    v.append([((h>>i)&1)-((l>>i)&1) for i in bits])
assert [[i for i,a in enumerate(t) if a] for t in v]==[
    [1],[2,3],[1,*range(3,60)],list(bits)]
assert all(a in (0,1) for t in v for a in t)
R=total(r)
w=add(point(1),scale(R,-4))
W=scale(w,F(1,2))
d=point(F(188280799,10**9))
accept=divide(add(d,neg(R)),w)
assert 0<accept[0]<=accept[1]<S
c,e,b,a=[root(divide(q,W)) for q in r]
print("Marker mass",show(w),"and yes probability on marker pairs",show(accept))
for name,x in zip("abce",(a,b,c,e)):
    print(name,show(x))

# The Z values are symbolic multiples of their parent scales.
delta=F(3,25)
high=1/(1+delta**2)
Z=[(high,delta),(1-high,-1/delta)]
assert sum(p*z for p,z in Z)==0 and sum(p*z**2 for p,z in Z)==1
factor=root(point(1+delta**2))
atoms=[(1-high,point(-1/delta),point(0),point(0))]
atoms += [(high*p*q,point(delta),scale(factor,s),scale(factor,t))
          for p,s in Z for q,t in Z]
assert sum(t[0] for t in atoms)==1 and all(t[0]>0 for t in atoms)
for i in range(4):
    for j in range(4):
        dot=total(scale(times(z[i],z[j]),p) for p,*cols in atoms for z in [[point(1)]+cols])
        assert dot[0]<=int(i==j)*S<=dot[1] and dot[1]-dot[0]<1000

means=[]
for index,(p,z0,z1,z2) in enumerate(atoms):
    m=[total([a,scale(times(b,z0),v[2][i]),scale(times(c,z1),v[0][i]),
              scale(times(e,z2),v[1][i])]) for i in bits]
    assert all(point("-0.683")[0]<t[0]<=t[1]<point("0.985")[1] for t in m)
    assert len(set(m[4:]))==1
    count=scale(add(point(1),neg(m[4])),28)
    assert S<count[0]<=count[1]<55*S
    if index<2:
        print("Ordinary mean",show(m[4]),"and expected unoccupied count",show(count))
    means.append((p,m))
print("All conditional signs and rounded ordinary counts feasible.")

def active(i,j,k,l):
    # Difference I minus II on one specified two-site event.
    # k,l are 0 for empty and 1 for occupied. The active blocks have
    # four distinct joint corners before either site is selected.
    deltas=[]
    for rr,(_,lo,hi,_,_) in zip(r,terms):
        dn=0
        for s,t,f in [(lo,lo,1),(hi,hi,1),(lo,hi,-1),(hi,lo,-1)]:
            if (s>>i)&1==k and (t>>j)&1==l:dn+=f
        deltas.append(scale(rr,dn))
    return total(deltas)

width=0
for i in bits:
    for j in bits:
        moment=total(scale(times(m[i],m[j]),p) for p,m in means)
        for k in (0,1):
            for l in (0,1):
                other=scale(times(W,moment),-1 if k==l else 1)
                diff=add(active(i,j,k,l),other)
                assert diff[0]<=0<=diff[1]
                width=max(width,diff[1]-diff[0])
assert width*10**21<S
print("3600 cross-bank pairs, 14400 events. Every difference encloses zero, width below 1e-21.")
print("Within-bank equality follows from equality of whole-bank marginals.")
print("The proof of exact cancellation is symbolic. These are checks of its entries.")

