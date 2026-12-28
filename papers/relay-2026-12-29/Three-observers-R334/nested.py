"""Tangency, local chronology and exact ball counts for nested four-cycles."""
from math import sqrt,pi,acos
from collections import Counter
from itertools import product

q=1+sqrt(2)-sqrt(2+2*sqrt(2))
assert 0<q<1 and abs(1+q*q-2*(1+sqrt(2))*q)<1e-14
OFF=((0,0),(1,0),(1,1),(0,1))
def local(n,d):
    signs,around,angles,radii={}, {},Counter(),{}
    def triangle(a,b,c,s,t,u):
        assert 1<=sum(x==0 for x in (s,t,u))<=2
        for x,y,z,mark in [(a,b,c,s),(b,c,a,t),(c,a,b,u)]:
            assert (x,y) not in signs
            signs[x,y]=mark
            row=around.setdefault(x,{})
            assert y not in row
            row[y]=z
            rx,ry,rz=[radii[p] for p in (x,y,z)]
            l,m,h=rx+ry,rx+rz,ry+rz
            angles[x]+=acos((l*l+m*m-h*h)/(2*l*m))
    for x,y in product(range(n),repeat=2):
        v=[((x+i)%n,(y+j)%n,0,0) for i,j in OFF]
        for p in v:radii[p]=1.0
        for k in range(1,d+1):
            w=[(x,y,k,i) for i in range(4)]
            for p in w:radii[p]=q**k
            H=(1,0,-1,0)
            for i in range(4):
                j=(i+1)%4
                triangle(v[i],v[j],w[i],H[i],H[j],-H[i])
                triangle(v[j],w[j],w[i],H[j],-H[i],-H[j])
            v=w
        c=(x,y,d+1,0)
        radii[c]=(sqrt(2)-1)*q**d
        H=(1,0,-1,0)
        for i in range(4):
            j=(i+1)%4
            triangle(v[i],v[j],c,H[i],H[j],-H[i])
    assert len(around)==n*n*(2+4*d)
    assert len(signs)==6*len(around)
    for (x,y),s in signs.items():
        assert signs[y,x]==-s
    for x,adj in around.items():
        start=y=next(iter(adj))
        marks=[]
        for i in range(len(adj)):
            assert i==0 or y!=start
            marks.append(signs[x,y])
            y=adj[y]
        assert y==start
        sectors=[a for a,b in zip(marks,marks[1:]+marks[:1]) if a!=b]
        assert sorted(sectors)==[-1,0,0,1] and all(a*b!=-1 for a,b in zip(sectors,sectors[1:]+sectors[:1]))
        assert abs(angles[x]-2*pi)<1e-12
    assert max(map(len,around.values()))<=12
    print('depth',d,'vertices',len(around),'max degree',max(map(len,around.values())),'all stars and mixed faces passed')

def adjacent(p,d):
    x,y,k,i=p
    if k==0:
        for h,j in ((1,0),(-1,0),(0,1),(0,-1)):
            yield (x+h,y+j,0,0)
        for a,(h,j) in enumerate(OFF):
            for m in (a,(a-1)%4):
                yield (x-h,y-j,1,m)
    elif k==d+1:
        for m in range(4):yield (x,y,d,m)
    else:
        for m in ((i+1)%4,(i-1)%4):yield (x,y,k,m)
        for m in (i,(i+1)%4):
            if k==1:
                h,j=OFF[m]
                yield (x+h,y+j,0,0)
            else:
                yield (x,y,k-1,m)
        if k==d:yield (x,y,d+1,0)
        else:
            for m in (i,(i-1)%4):yield (x,y,k+1,m)

def balls(p,d,n):
    seen=front={p}
    for j in range(n):
        front={y for x in front for y in adjacent(x,d)}-seen
        seen.update(front)
        yield len(seen)
def grid(r):
    return 1+2*r*(r+1)+16*r*(r+1)*(r+2)//6-12*r+4
print('inner/outer ratio',round(q,12))
for d in (1,2,3,8,24,80):local(4,d)
print('depth 80, unwrapped. Steps, grid root, ring 40, centre')
for r,(a,b,c) in enumerate(zip(*(balls((0,0,k,0),80,32) for k in [0,40,81])),1):
    assert a==grid(r) and c==4*r+1
    if r>=3:assert b==8*r+4
    if r<=4 or r in [8,10,16,20,30,32]:print(r,a,b,c)
print('all 32 radii agree with the stated counts')
