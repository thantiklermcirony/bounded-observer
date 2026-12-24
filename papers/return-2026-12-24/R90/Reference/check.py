"""Rational enclosures and constructive detector checks. No optimizers."""
from fractions import Fraction as F
from math import isqrt,comb
from itertools import product
h=16
b=[F(comb(h,k),2**h) for k in range(h+1)]
one=(F(1),F(0))
def mul(a,b): return (a[0]*b[0]-a[1]*b[1],a[0]*b[1]+a[1]*b[0])
def dot(a,b): return a[0]*b[0]+a[1]*b[1]
def add(a,b): return (a[0]+b[0],a[1]+b[1])
def times(c,a): return (c*a[0],c*a[1])
def sq(a): return dot(a,a)
z=(F(63,65),F(16,65))
Z=[one]
for _ in range(h): Z.append(mul(Z[-1],z))
assert all(sq(a)==1 for a in Z)
P=F(16,17)**16
r=F(64,65)**16
eta=F(1,1000)
scale=10**28
def down(v):
    return F(isqrt(v.numerator*scale**2//v.denominator),scale)
def up(v): return down(v)+F(1,scale)
def goal(e):
    a=(1-e)*(P+e)
    d=e*(1-P-e)
    return down(a)+down(d),up(a)+up(d)
def classical(e):
    return (1-r)*(P+e)/(r*(1-P-2*e))
def sectors(rows):
    # a_Nk is the joint probability of energy k and total N.
    assert all(len(row)==len(b) and min(row)>=0 for row in rows)
    assert all(sum(row[k] for row in rows)==b[k] for k in range(h+1))
    for row in rows:
        w=sum(row)
        v=(F(0),F(0))
        for k,t in enumerate(row): v=add(v,times(t,Z[k]))
        yield w,v
def product_rows(q):
    assert min(q)>=0 and sum(q)==1
    return [[b[k]*q[n-k] if 0<=n-k<len(q) else F(0) for k in range(h+1)]
            for n in range(h+len(q))]
def channel(rows,announce=False):
    f0=f1=F(0)
    small=F(1)
    for w,v in sectors(rows):
        if w:
            f0+=down(sq(v));f1+=up(sq(v))
            small=min(small,down(sq(v))/w)
    if announce:
        assert small>goal(eta)[1]
        print('overlap %.12f, minimum sector overlap %.8f, acceptance %.12f exact, %.12f TV'%
              (float(f0),float(small),float((1-f1)/(1-goal(0)[0])),float((1-f1)/(1-goal(eta)[0]))))
    return f0,f1,small

def support(q):
    # ||v|| >= u.v for each normal u with length at most one.
    normals=[]
    for w,v in sectors(product_rows(q)):
        u=times(1/up(sq(v)),v)
        assert sq(u)<=1
        normals.append(u)
    g=[sum(b[k]*dot(normals[m+k],Z[k]) for k in range(h+1)) for m in range(len(q))]
    return min(g)
def rates(low,high,e):
    a,c=goal(e)
    return (1-high)/(1-a),(1-low)/(1-c)
def tol_bound():
    best=F(0)
    for d in range(1,17):
        lo,hi,fmin=channel(product_rows([F(1,2)]+[F(0)]*(d-1)+[F(1,2)]))
        t=rates(lo,hi,eta)
        if d==5:
            assert t[0]>F(15598,100000) and fmin>goal(eta)[1]
        else:
            assert t[1]<F(151,1000)
        best=max(best,t[1])
    assert best<F(156,1000)
    print('Any two independent reference energies, maximum TV acceptance %.12f at gap 5'%float(best))

def table():
    l=F(39260922739974,10**14)
    s=F(33560806105063,10**14)
    print('span, TV lower, TV upper, exact lower, exact upper')
    for d in range(7):
        if d==0: q=[F(1)]
        elif d<=4: q=[F(1,2)]+[F(0)]*(d-1)+[F(1,2)]
        elif d==5: q=[l,0,F(1,2)-l,F(1,2)-l,0,l]
        else: q=[s,0,0,1-2*s,0,0,s]
        dual=support(q)
        lo,hi,small=channel(product_rows(q))
        assert dual<=hi and hi-dual<F(1,10**12)
        assert small>goal(eta)[1]
        a,c=rates(dual,hi,eta)
        x,y=rates(dual,hi,F(0))
        if d<6:
            assert c<F(167,1000)<classical(0)
        else:
            assert a>F(1852,10000) and x>classical(eta)
        print('%2d %.10f %.10f %.10f %.10f'%(d,max(0.,float(a)),float(c),max(0.,float(x)),float(y)))
    print('A simple three-energy reference with equal weights')
    lo,hi,f=channel(product_rows([F(1,3),0,0,F(1,3),0,0,F(1,3)]),True)
    assert rates(lo,hi,0)[0]>classical(eta)
    for m in [16,17,18,19,20]:
        q=[F(comb(m,j),2**m) for j in range(m+1)]
        lo,hi,f=channel(product_rows(q))
        assert f>goal(eta)[1]
        if m==16: assert lo <= ((1+down(F(64,65)))/2)**16+F(1,10**24) and hi>=((1+down(F(64,65)))/2)**16
        for e,first in ((0,20),(eta,18)):
            a,c=rates(lo,hi,e)
            if m<first: assert c<classical(e)
            else: assert a>classical(e)
        print('m=%d independent two-level factors, exact %.10f, TV %.10f'%(m,float(rates(lo,hi,0)[0]),float(rates(lo,hi,eta)[0])))

if __name__=='__main__':
    print('ideal count ceilings exact %.12f and TV %.12f'%(float(classical(0)),float(classical(eta))))
    tol_bound()
    table()
