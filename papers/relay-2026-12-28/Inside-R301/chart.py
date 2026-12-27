"""Conditional silence probability and variation under two preparations."""
from math import sqrt
def samples():
    mean=63/253
    rows=[]
    for n,h,l in [(64,64/253,2945/11891),(248,64/253,1/253)]:
        f=n/252
        assert abs(f*h+(1-f)*l-mean)<1e-14
        sd=(h-l)*sqrt(f*(1-f)/253)
        rows.append([[x,x*h+(1-x)*l,mean,sd,sd/mean] for x in [f]+[i/100 for i in range(101)]])
    return {'rows':rows}
