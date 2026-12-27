from row import one,power
from floor import values
from chain import kernel
from math import sqrt
def samples():
    result={}
    for n in (5,7):
        a=power(n,n)
        v=[]
        for e in range(1,n+1):
            p=kernel(n,e)*a[::2**(n-e)]
            v.append([sqrt(one(n,n,a,e)),sqrt(one(n,n,a,e,None,init=None)),p[1]/p.sum(),p[1::2].sum()/p.sum()])
        result[str(n)]=v
    result["control"]=[[b,*values(b)] for b in [3,5,8,12,15,16,18,20,24,32,48,64,96,128]]
    return result
