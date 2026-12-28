"""Exact arithmetic for the stationary four-site clock. See Clock.md."""
from fractions import Fraction as F
if not __debug__: raise RuntimeError("Assertions required.")
a=[0,F(1,4),1,F(1,4)]
b=[1,F(1,4),F(1,4)]
p0=[0,F(1,2),1,F(1,2)]
p1=b
def report(i,j):
    weights=[a[n%4]**i*b[n%3]**j for n in range(12)]
    Z=sum(weights)
    u,v=F(1,4**i),F(1,4**j)
    assert Z==(1+2*u)*(1+2*v) and weights[6]==1
    e0=1-sum(w*p0[n%4] for n,w in enumerate(weights))/Z
    e1=1-sum(w*p1[n%3] for n,w in enumerate(weights))/Z
    assert e0==u/(1+2*u) and e1==F(3,2)*v/(1+2*v)
    return Z/12,1-1/Z,e0,e1
for i in (1,2,4,7,8):
    print(i,"squares of each type. Accept, wrong tick, errors 0 and 1",
          " ".join("%.9f"%x for x in report(i,i)))
for k in range(2,45):
    l,r=k//2,(k+1)//2
    assert report(l,r)[1]==min(report(i,k-i)[1] for i in range(1,k))
assert report(7,8)[1]>F(1,10000)>report(8,8)[1]
print("16 reference squares meet the 0.0001 wrong-tick budget. 15 do not for this rule.")
# Clocks measured on non-overlapping sites. Unambiguous product:
# target on a period-4 square is site 2. Second projection is (0+2)/sqrt(2).
# period-3 states have all off-diagonal inner products 1/2.
e=[F(1,2),0,F(1,2),0]
G=[[F(1) if i==j else F(1,2) for i in range(3)] for j in range(3)]
x=[F(1),-F(1,3),-F(1,3)]
v=[sum(u*z for u,z in zip(row,x)) for row in G]
norm=sum(u*z for u,z in zip(x,v))
assert v==[F(2,3),0,0] and norm==F(2,3)
accept=[a[n%4]*e[n%4]*v[n%3]**2/norm for n in range(12)]
assert accept[6]==F(1,3) and sum(accept)==F(1,3)
print("Three projectors. No wrong tick. Mean acceptance 1/36.")
# A lower acceptance rate buys certainty with this extra readout.
assert F(1,36)<report(8,8)[0]

# A periodic marker made of two disjoint paths, with double contacts.
from math import lcm
def step(x,n):
    for start in (0,1):
        for a in range(start,n-1,2):
            if x in (a,a+1): x=2*a+1-x
    return x
def moves(n):
    out=[0]
    for _ in range(12):out.append(step(out[-1],n))
    return out
x,y=moves(3),moves(4)
assert sorted(x[:3])==list(range(3)) and sorted(y[:4])==list(range(4))
assert [i for i in range(12) if (x[i],y[i])==(x[6],y[6])]==[6]
def partitions(n,m=1):
    if n==0:yield ()
    for i in range(m,n+1):
        for z in partitions(n-i,i):yield (i,)+z
assert [(i,q) for i in range(1,8) for q in partitions(i) if lcm(*q)%12==0]==[(7,(3,4))]
print("Paths 3 and 4 positions at tick 6:",x[6],y[6],". Minimal 7 sites for permutation routing.")
