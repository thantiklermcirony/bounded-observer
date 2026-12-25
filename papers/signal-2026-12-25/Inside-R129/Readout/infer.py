"""Robust inference from four lamps. Events are encoded with bit i in position i-1.
Run python -B infer.py counts.json --error 0.00000004 --iid . See README.
"""
from fractions import Fraction as F
from itertools import combinations
from math import isqrt

class Inconclusive(Exception): pass
class Rejected(Exception): pass

class I:
    def __init__(self,l,h=None):
        self.l,self.h=F(l),F(l if h is None else h)
        if self.l>self.h:raise Rejected('disjoint constraints')
    def __add__(self,o):
        o=box(o)
        return I(self.l+o.l,self.h+o.h)
    __radd__=__add__
    def __neg__(self):return I(-self.h,-self.l)
    def __sub__(self,o):return self+-box(o)
    def __rsub__(self,o):return -self+o
    def __mul__(self,o):
        o=box(o)
        parts=[a*b for a in (self.l,self.h) for b in (o.l,o.h)]
        return I(min(parts),max(parts))
    __rmul__=__mul__
    def __truediv__(self,o):
        o=box(o)
        if o.l<=0<=o.h:raise Inconclusive('denominator can vanish')
        return self*I(1/o.h,1/o.l)
    def __rtruediv__(self,o):return box(o)/self
    def __repr__(self):
        S=10**6
        return ('[%.6f,%.6f]'%((self.l*S//1)/S,-((-self.h)*S//1)/S))
    def cut(self,o):
        return I(max(self.l,o.l),min(self.h,o.h))
    def has(self,v):return self.l<=v<=self.h
    def sqrt(self):
        if self.l<0:raise Inconclusive('sqrt crosses zero')
        S=10**16
        return I(F(isqrt(self.l*S*S//1),S),F(isqrt(self.h*S*S//1)+1,S))

def box(x):return x if isinstance(x,I) else I(x)

def infer(row,eps,dark=None):
    if len(row)!=16 or min(row)<0 or sum(row)!=1 or eps<0:
        raise ValueError('expected 16 nonnegative probabilities summing to one and nonnegative error')
    unit=I(0,1)
    m={}
    for j in range(1,16):
        val=sum(row[i] for i in range(16) if i&j==j)
        m[j]=I(val-eps,val+eps).cut(unit)
    cov={}
    for a,b in combinations((1,2,4,8),2):
        q=m[a+b]-m[a]*m[b]
        q=q if a+b in (3,12) else -q
        if q.h<0:raise Rejected('opposite covariance sign')
        if q.l<=0:raise Inconclusive('weak contrast or insufficient sample')
        cov[a+b]=q
    def triple(a,b,c):
        t=m[a+b+c]-m[a+b]*m[c]-m[a+c]*m[b]-m[b+c]*m[a]+2*m[a]*m[b]*m[c]
        prod=cov[a+b]*cov[a+c]*cov[b+c]
        def point(v,p):
            return (1+v/I(v*v+4*p).sqrt())/2
        lo=point(t.l,prod.l if t.l<0 else prod.h)
        hi=point(t.h,prod.h if t.h<0 else prod.l)
        return I(lo.l,hi.h).cut(unit)
    if dark is None:
        x=triple(1,2,4).cut(triple(1,2,8))
        y=triple(4,8,1).cut(triple(4,8,2))
    else:
        def pair(a,b):
            gain=(m[a]-dark[a]).cut(unit)*(m[b]-dark[b]).cut(unit)
            return gain/(gain+cov[a+b])
        x=pair(1,2)
        y=pair(4,8)
    if x.l+y.l>1:raise Rejected('regions not exclusive')
    # Reconstruct ordinary and elevated probabilities. Check all 15 raw moments.
    ordinary={}
    bright={}
    for a,b,c,p in [(1,2,4,x),(2,1,4,x),(4,8,1,y),(8,4,1,y)]:
        shift=(cov[a+b]*p/(1-p)*cov[a+c]/cov[b+c]).sqrt()
        ordinary[a]=(m[a]-shift).cut(unit)
        if dark is not None:ordinary[a]=ordinary[a].cut(dark[a])
        bright[a]=(m[a]+shift*(1-p)/p).cut(unit)
    for j in range(1,16):
        def prob(active):
            result=I(1)
            for bit in (1,2,4,8):
                if j&bit:result*=bright[bit] if active&bit else ordinary[bit]
            return result
        m[j].cut(x*prob(3)+y*prob(12)+(1-x-y).cut(unit)*prob(0))
    return x,y,x/y

def law(ratios):
    one,a,b,ab=ratios
    x,y,z=one/a,one/b,one/ab
    return x,y,z,z-y-x+1,z*z-y*y-x*x+1

def blank(row,eps):
    if len(row)!=16 or min(row)<0 or sum(row)!=1 or eps<0:
        raise ValueError('expected blank probabilities')
    d={}
    for a in (1,2,4,8):
        p=sum(row[i] for i in range(16) if i&a)
        d[a]=I(p-eps,p+eps).cut(I(0,1))
    for mask in range(1,16):
        pred=I(1)
        for a in d:
            if a&mask:pred=pred*d[a]
        q=sum(row[i] for i in range(16) if (mask&i)==mask)
        pred.cut(I(q-eps,q+eps))
    return d

def counts(table,systematic,calibrated=False):
    if set(table)!={'0','A','B','AB'} or not 0<=systematic<1:
        raise ValueError('expected keys 0, A, B, AB and systematic error in [0,1)')
    ratios=[]
    for s in ['0','A','B','AB']:
        data=table[s]['on'] if calibrated else table[s]
        if (not isinstance(data,list) or len(data)!=16 or
                any(type(x)!=int or x<0 for x in data) or sum(data)<1):
            raise ValueError('expected 16 integer counts with positive total')
        n=sum(data)
        # log(2*15*4/.05) < 8. With 4 extra blank rows log(4800) < 9.
        dark=None
        if calibrated:
            z=table[s]['off']
            if (not isinstance(z,list) or len(z)!=16 or
                any(type(o)!=int or o<0 for o in z) or sum(z)<1):
                raise ValueError('invalid blank counts')
            dark=blank([F(o,sum(z)) for o in z],systematic+I(F(9,2*sum(z))).sqrt().h)
        eps=systematic+I(F(9 if calibrated else 8,2*n)).sqrt().h
        x,y,r=infer([F(z,n) for z in data],eps,dark)
        print(s,'n',n,'x',x,'y',y,'x/y',r)
        ratios.append(r)
    x,y,z,d1,d2=law(ratios)
    print('Normalized reciprocals',x,y,z)
    for label,res in [('logarithm',d1),('square root',d2)]:
        print(label,res,'not excluded' if res.has(0) else 'excluded')

if __name__=='__main__':
    from argparse import ArgumentParser
    import json
    p=ArgumentParser(description=__doc__)
    p.add_argument('input')
    p.add_argument('--error',required=True,type=F,help='absolute error per event beyond sampling')
    p.add_argument('--iid',action='store_true',help='assume fixed independent batches')
    p.add_argument('--blanks',action='store_true',help='matched blank rows available')
    o=p.parse_args()
    if not o.iid:p.error('No sample guarantee without the declared design')
    with open(o.input,encoding='utf-8') as f: data=json.load(f)
    try:counts(data,o.error,o.blanks)
    except Rejected as e:print('Reporter assumptions rejected.',e)
    except Inconclusive as e:print('Inconclusive.',e)
