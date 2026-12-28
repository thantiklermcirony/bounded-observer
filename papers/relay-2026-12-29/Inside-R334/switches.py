"""R334. Exact checks of comparisons, padding and reversible counters."""
from fractions import Fraction as F
from itertools import product

def pad(c,n):
    w=n-sum(c)
    assert min(c)>=0 and w>=0 and w%3==0
    return tuple(i+w//3 for i in c)

def add(a,b):
    return tuple(x+y for x,y in zip(a,b))

def test(c,u,k,h):
    p=add(pad(c,2*k),pad(u,3*k))
    assert sum(p)==5*k
    i=p.index(max(p))
    assert all(j==i or p[i]-p[j]>=h for j in range(3))
    return i

def threshold(x,m,j,h):
    return 2*h*(((x>>(m-j))<<(m-j))+(1<<(m-1-j)))

nb=nt=0
h=3
for m in range(1,6):
    n=1<<m
    k=2*h*n
    for x,y in product(range(n),repeat=2):
        c=((2*x+1)*h,(2*y+1)*h,0)
        for j in range(m):
            for axis,i in enumerate((x,y)):
                z=threshold(i,m,j,h)
                u=(k,0,k+z) if axis==0 else (0,k,k+z)
                assert test(c,u,k,h)==(axis if (i>>(m-1-j))&1 else 2)
                nb+=1
    for word in product(range(3),repeat=m):
        x,y=[sum((w==i)<<(m-j-1) for j,w in enumerate(word)) for i in range(2)]
        c=((2*x+1)*h,(2*y+1)*h,0)
        for j,digit in enumerate(word):
            a,b=(threshold(i,m,j,h) for i in (x,y))
            assert test(c,(k-a,k-b,k),k,h)==digit
            nt+=1
print('binary and ternary padded comparisons',nb,nt)

q,s=16,15
assert s%3==0 and q**s>=10**16
k=8*s
grid=list(product(range(0,k+1,s),repeat=2))
bound=F(40,81)
assert 3*bound**2<1
totals=[]
for x,y in grid:
    column=F(0)
    for a,b in grid:
        p=add(pad((x,y,0),2*k),pad((k-a,k-b,k),3*k))
        u,v=x-a,y-b
        assert (p[0]-p[2],p[1]-p[2])==(u,v)
        assert u+v+abs(u)+abs(v)<=4*max(0,u,v)
        if u or v:
            column+=F(1,10)**((abs(u)+abs(v))//s)
        else:
            assert p[0]==p[1]==p[2]
    assert column<=bound
    totals.append(column)
print('rank grid pairs',len(grid)**2,'largest rational column envelope',max(totals))

def canonical(c):
    return tuple(x-min(c) for x in c)

steps=[(1,0,0),(0,1,0),(0,0,1)]
checked=0
for t in range(13):
    states={c for c in product(range(t+1),repeat=3) if min(c)==0 and sum(c)<=t}
    assert len(states)==1+3*t*(t+1)//2
    perms=[]
    for delta in steps:
        v={c:canonical(add(c,delta)) for c in states if sum(c)<t}
        assert len(set(v.values()))==len(v) and set(v.values())<=states
        v.update(zip(sorted(states-set(v)),sorted(states-set(v.values()))))
        assert set(v)==set(v.values())==states
        perms.append(v)
    if t<=8:
        for j in range(t+1):
            for word in product(range(3),repeat=j):
                c=(0,0,0)
                for i in word:
                    c=perms[i][c]
                assert c==canonical(tuple(word.count(i) for i in range(3)))
                checked+=1
print('permutations',13*3,'endpoint word checks',checked)
