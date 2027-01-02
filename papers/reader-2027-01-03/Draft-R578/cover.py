"""Integer interval search. Values of scores use units of 10^10 GeV."""
import csv
from pathlib import Path
from fractions import Fraction as F
from functools import lru_cache
from math import factorial
S=10**16
one=(S,S)
zero=(0,0)
def neg(a):return -a[1],-a[0]
def add(a,b):return a[0]+b[0],a[1]+b[1]
def mul(a,b):
    p=[x*y for x in a for y in b]
    return min(p)//S,-(-max(p)//S)
def div(a,n):return a[0]//n,-(-a[1]//n)
def turn(c,s,x,y):
    return add(mul(c,x),neg(mul(s,y))),add(mul(s,x),mul(c,y))
def fp(x):return int(F(x)*S)
def atan_inv(d):
    a=sum(F((-1)**j,(2*j+1)*d**(2*j+1)) for j in range(18))
    return (fp(a),fp(a+F(1,37*d**37))+1)
pi=add(mul((16*S,)*2,atan_inv(5)),mul((-4*S,)*2,atan_inv(239)))
@lru_cache(None)
def trig(t):
    # Taylor through degree 35 and 34. Bounds via Lagrange at |t|<=4.
    assert abs(t)<=4*S and 4**35*S < factorial(35)
    p=(t,t)
    q=neg(mul(p,p))
    c,s=one,p
    fc,fs=c,s
    for j in range(2,35,2):
        fc=div(mul(fc,q),(j-1)*j)
        fs=div(mul(fs,q),j*(j+1))
        c,s=add(c,fc),add(s,fs)
    return add(c,(-1,1)),add(s,(-1,1))
@lru_cache(None)
def trigI(lo,hi):
    t=(lo+hi)//2
    return tuple(add(x,(t-hi,hi-t)) for x in trig(t))
def rad(v):
    w=F(v)
    if w>180:w-=360
    return trigI(*div(mul((fp(w),)*2,pi),180))
rows=list(csv.reader(Path(__file__).with_name('sky.csv').open(encoding='utf8')))[1:]
L=[int(F(r[5])*100) for r in rows]
assert L==[33,640,49,47]
def position(r):
    a,b=rad(r[1])
    c,d=rad(r[2])
    return mul(c,a),mul(c,b),d
def dot(x,y):
    a,b,c=[mul(i,j) for i,j in zip(x,y)]
    return add(add(a,b),c)
a,b=rad(rows[1][1])
c,d=rad(rows[1][2])
base=[(neg(b),a,zero),(neg(mul(a,d)),neg(mul(b,d)),c),position(rows[1])]
rays=[tuple(dot(x,position(r)) for x in base) for r in rows]
rays[1]=zero,zero,one
def low(a):return max(a[0],-a[1],0)**2
def high(a):return max(-a[0],a[1])**2
def score(a,b,c):
    x,y,z=map(low,(a,b,c))
    return max([x*y+y*z+z*x]+[n*(S*S-n)+j*k for n,m,j,k in [(x,a,y,z),(y,b,x,z),(z,c,x,y)] if high(m)*2<=S*S])
def rejected(box,target):
    (cx,sx),(cy,sy),(cz,sz)=map(lambda r:trigI(*r),box)
    for i in (1,3,2,0):
        x,y,z=rays[i]
        y,z=turn(cx,sx,y,z)
        z,x=turn(cy,sy,z,x)
        x,y=turn(cz,sz,x,y)
        if 4*L[i]**2*score(x,y,z)>3*(target*100*S)**2:return True
    return False
def prove(target):
    # If the score were below .269, the strongest ray would be within .04 rad
    # of an axis. Send that axis to +z and use R_z R_y R_x on the base frame.
    # First angle acts first. Reduce yaw by a multiple of pi/2.
    assert target<fp('.269')
    stack=[[(-v,v) for v in map(fp,['.04','.04','.786'])]]
    count=0
    while stack:
        b=stack.pop()
        count+=1
        if rejected(b,target):continue
        j=max(range(3),key=lambda i:b[i][1]-b[i][0])
        l,h=b[j]
        assert h-l>=2,(b,count)
        mid=(l+h)//2
        for iv in ((l,mid),(mid,h)):
            child=b.copy()
            child[j]=iv
            stack.append(child)
    print("All",count,"boxes resolved, lower bound",target*10**10//S,"GeV")
if __name__=="__main__":
    a,b,c=map(fp,['-.03635530190264','.00046634927040','-.35930504164288'])
    for i,(x,y,z) in enumerate(rays):
        y,z=turn(*trig(a),y,z)
        z,x=turn(*trig(b),z,x)
        x,y=turn(*trig(c),x,y)
        u,v,w=map(high,(x,y,z))
        assert 4*L[i]**2*(u*v+u*w+v*w)<3*(fp('.268475')*100*S)**2
    print("Trial rotation, upper bound 2684750000 GeV")
    prove(fp('.26847'))
