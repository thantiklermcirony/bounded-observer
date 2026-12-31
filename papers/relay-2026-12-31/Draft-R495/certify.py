"""All bounds after acquiring a candidate potential and decisions use exact rational arithmetic."""
from fractions import Fraction as Q
from math import isqrt
from bisect import bisect_right
from pathlib import Path
import json
def interval(v):
    assert v>=0
    r=10**29
    a=isqrt(v.numerator*r*r//v.denominator)
    return Q(a,r),Q(a+1,r)
def certify(data):
    n=len(data)-1
    X=[Q(i**4,2*n**4) for i in range(n+1)]
    Y=[Q(x[0],10**16) for x in data]
    X+= [1-x for x in X[-2::-1]]
    Y+=Y[-2::-1]
    slopes=[(b-a)/(v-u) for a,b,u,v in zip(Y,Y[1:],X,X[1:])]
    assert all(x>=y for x,y in zip(slopes,slopes[1:]))
    intercept=[a-s*u for a,s,u in zip(Y,slopes,X)]
    def line(v):
        i=min(len(slopes)-1,max(0,bisect_right(X,v)-1))
        return slopes[i],intercept[i]
    def value(v):
        assert 0<=v<=1
        a,b=line(v)
        return a*v+b
    def high(low,hi,mid,d0,D):
        # Trial supporting lines at the chosen d, just to the left and right.
        lines=[]
        for z in [d0-Q(1,10**10),d0,d0+Q(1,10**10)]:
            a,b=line(mid/(1+z));aa,bb=line(mid/(1-z))
            k=(a+aa)/2
            lines.append((k*(hi if k>=0 else low)+(b+bb)/2,1+(b-bb)/2))
        choices=[Q(0),D]
        for j,(u,r) in enumerate(lines):
            for v,s in lines[:j]:
                if s!=r:
                    x=(u-v)/(s-r)
                    if 0<x<D:choices.append(x)
        return max(min(u+s*z for u,s in lines) for z in choices)
    cl,cu=interval(Q(1,5))
    bounds=[]
    for j,(_,d0,d1) in enumerate(data):
        s=X[j];dl,du=interval(Q(4,5)*s*(1-s))
        lower=upper=Q(0)
        for sign,pick in [(1,d0),(-1,d1)]:
            low,hi=sorted([(1+sign*c*(1-2*s))/2 for c in [cl,cu]])
            d=min(dl,max(Q(0),Q(pick,10**16)))
            # 1-d >= high exact in the model, not necessarily for the padded interval
            # over A. Intersect with this valid inequality before evaluating.
            hi1=min(hi,1-d)
            assert low<=hi1
            def point(A):
                return d+sum((1+t*d)*value(A/(1+t*d))/2 for t in [1,-1])
            lower+=min(point(low),point(hi1))/2
            upper+=high(low,hi,(low+hi)/2,d,du)/2
        assert lower<=upper
        bounds.append((lower,upper))
    bounds+=bounds[-2::-1]
    low=min(x-y for (x,_),y in zip(bounds,Y))
    hi=low
    for j in range(n):
        dx=X[j+1]-X[j]
        # Secants support concave B outside their intervals.
        b0,b1=bounds[j][1]-Y[j],bounds[j+1][1]-Y[j+1]
        right=(bounds[j+2][0]-bounds[j+1][1])/(X[j+2]-X[j+1])-slopes[j]
        upper=b1-right*dx
        if j==0:bound=max(b1,upper)
        else:
            left=(bounds[j][1]-bounds[j-1][0])/(X[j]-X[j-1])-slopes[j]
            cuts=[0,dx]
            if left!=right:
                z=(upper-b0)/(left-right)
                if 0<z<dx:cuts.append(z)
            bound=max(min(b0+left*x,upper+right*x) for x in cuts)
        hi=max(hi,bound)
    assert low<=hi
    return low,hi
if __name__=='__main__':
    if not __debug__: raise RuntimeError("Enable assertions")
    data=json.loads(Path(__file__).with_name("potential.json").read_text())
    assert len(data)==2001 and all(len(r)==3 and all(type(x)==int for x in r) for r in data)
    assert data[-1][0]==0 and Q(-434,1000)<Q(data[0][0],10**16)
    a,b=certify(data)
    assert Q(3776416,10**7)<a<=b<Q(3776432,10**7)
    assert Q(6888208,10**7)<(1+a)/2<=(1+b)/2<Q(6888216,10**7)
    print("4001 knots, 4000 intervals by reflection. Rational comparisons passed.")
    for label,x,y in [("contrast",a,b),("accuracy",(1+a)/2,(1+b)/2)]:
        k=10**11
        print(label, "outward integer bounds in units of 1/10^11",x*k//1,-((-y*k)//1))
