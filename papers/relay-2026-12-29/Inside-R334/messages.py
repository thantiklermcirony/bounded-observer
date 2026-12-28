"""R334. Verify the sufficiency constructions using rational test tables."""
from fractions import Fraction as F
from itertools import product

def merge(u,v,w,z,o,r):
    a=z-v-F(1,2)
    b=1-z+v
    m=min(a,u)
    j=min(r,a-m)
    assert 2*a+2*b==1 and min(a,b)>=0
    stock={(0,1):(0,0,a),(0,2):(m,j,a-m-j),
           (1,3):(v,(1-z)/2,(1-z)/2),(2,3):(b,0,0)}
    tau=(0,2,1,3)
    for i,j in stock:
        assert min(stock[i,j])>=0
        assert sum(stock[i,j])==sum(stock[tuple(sorted((tau[i],tau[j])))])
    rows=[(u,o,1-u-o),(v,(1-v)/2,(1-v)/2),(w,r,1-w-r),(z,(1-z)/2,(1-z)/2)]
    for i,row in enumerate(rows):
        mass=sum(sum(q) for e,q in stock.items() if i in e)
        reserve=[sum(q[j] for e,q in stock.items() if i in e) for j in range(3)]
        rem=[x-y for x,y in zip(row,reserve)]
        assert min(rem)>=0 and sum(rem)==1-mass
        if mass<1:
            singleton=[x/(1-mass) for x in rem]
            assert sum(singleton)==1
            assert tuple(reserve[j]+(1-mass)*singleton[j] for j in range(3))==row

def binary(u,v,w,z):
    d=w-v
    if d<=2*u:
        for p,r in ((u,u),(v,w),(w,v),(z,z)):
            x,y=(p+r-d)/2,(d+p-r)/2
            assert 0<=x<=1-d and 0<=y<=d
            assert (x+y,x+d-y)==(p,r)
        return 0
    a=1-2*d+2*u
    h=d-2*u
    assert a>v and 2*u+2*h+a==1
    for p in (u,z):
        bias=(p-u)/(1-d)
        assert 0<=bias<=1
        assert u+(h+a)*bias==p
    assert (2*u+h+a*(v/a),a*(v/a))==(w,v)
    return 1

tot=[0,0,0,0,0]
for u,v,z in product([F(i,30) for i in range(11)],(F(0),F(1,1024),F(1,512)),[F(i,20) for i in range(12,21)]):
    if u+z>=1:continue
    for o,r in ((0,0),(v,0),(v,v/2),(v,v)):
        for w in set([F(i,10) for i in range(5,11)]+[1+u+v-z,F(3,2)+u+v-z]):
            if not (F(1,2)<=w<=1-r):continue
            s=(2-u-v+w+z)/4
            if s<=F(7,8):
                merge(u,v,w,z,o,r)
                tot[2]+=1
            if s<=F(3,4):
                tot[binary(u,v,w,z)]+=1
            tot[3]+=int(s==F(3,4))
            tot[4]+=int(s==F(7,8))
assert min(tot)>0
print('rational high-side test tables, including endpoints')
print('binary codes with two and four branches',*tot[:2])
print('three-message allocations',tot[2])
print('exact binary and trit ceiling cases',*tot[3:])
