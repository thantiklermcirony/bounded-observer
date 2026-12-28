"""Order-only checks for three sites and two settings per site."""
from collections import Counter
from fractions import Fraction as F
from itertools import permutations,product
from math import comb

def count(old,new):
    return sum(min(old[i-1],old[i-2])<new[i]<max(old[i-1],old[i-2]) for i in range(3))
def pair(a):
    return (count(a[:3],a[3:]),count(a[3:],a[:3]))
strict=Counter(pair(p) for p in permutations(range(6)))
assert sum(strict.values())==720 and max(s-t for s,t in strict)==2
print('strict counts and multiplicities',sorted(strict.items()))
weak=Counter(pair(p) for p in product(range(6),repeat=6))
assert max(s-t for s,t in weak)==2
print('ties included, labelled assignments',sum(weak.values()))
# Inputs 0,1,2 correspond to the named site. Setting j determines the
# selection of a row of scores, then only their strict rank is observed.
def distributions(vec):
    out=Counter()
    for order in permutations(range(3)):
        for sign in [-1,1]:
            for settings in product(range(2),repeat=3):
                scores=[sign*vec[order[i]+3*settings[i]] for i in range(3)]
                out[settings,tuple(sorted(range(3),key=scores.__getitem__))]+=F(1,12)
    return out
basis={(0,0):(5,4,3,2,1,0),(1,1):(5,4,2,3,1,0),
       (2,0):(5,4,1,3,2,0),(3,1):(5,3,0,2,1,4)}
assert all(pair(v)==k for k,v in basis.items())
tables={k:distributions(v) for k,v in basis.items()}
def recover(z,v):
    # Minimal arbitrary replacement fraction.
    f=max(F(0),3*(z-v)-2)
    if f==1:return
    h=3*(z-v-f)/(2*(1-f))
    r=3*v/(1-f)
    assert 0<=r<=1 and 0<=h<=1
    mixture={(0,0):(1-r)*(1-h),(1,1):r*(1-h),(2,0):(1-r)*h,(3,1):r*h}
    assert sum(mixture.values())==1
    for p in product(range(2),repeat=3):
        m=sum(p)
        for order in permutations(range(3)):
            local=sum(w*tables[k][p,order] for k,w in mixture.items())
            if m in [0,3]:
                assert local==F(1,6)
                continue
            single=p[order[1]]==(1 if m==1 else 0)
            prob=z if m==1 else v
            target=prob/2 if single else (1-prob)/4
            alt=F(1 if m==1 else 0)
            replacement=alt/2 if single else (1-alt)/4
            assert target==(1-f)*local+f*replacement
for j in range(5):
    for k in range(j,13):recover(F(k,12),F(j,12))
print('all 8 settings and all 6 strict orders checked for the exact mixtures')

from angles import table,cumulative
for t in (8,10,16,27,64,512):
    boundary=F((t+1)**2,2*(t*t-4*t+1))
    u,v,w,z=table(t,1)
    low,high=z[0]-v[1],z[1]-v[0]
    assert (low>F(2,3))==(boundary<1)
    assert (high<F(2,3))==(boundary>1)
    print('t',t,'threshold',boundary,'gain',format(float(low),'.9f'),
          'trial win',format(float((1+low)/2),'.9f'),
          'minimum replacement',format(float(max(0,3*low-2)),'.9f'))
p=F(5,6)
q=F(9795,10000)
assert (1+low)/2>q
false=cumulative(120,p,range(113,121))
miss=cumulative(120,q,range(113))
print('120 trials, 113 wins, null tail upper and ideal miss upper',
      format(float(false),'.10f'),format(float(miss),'.10f'))
for j,t in product(range(97),(8,10,16,27,512)):
    I=F(j,96)
    d=1+t*t+2*I*t
    x2=(1+I)/(2*d)
    assert (x2*(1+t+t*t)>F(3,4))==(I>F(1,2))
    assert (x2*(1-t+t*t)>F(3,4))==((2*I-1)*(1+t*t)>(2+8*I)*t)
print('485 sign tests passed')
