"""R494 control versus finite-horizon bounds from R495."""
from math import sqrt,log,fsum,prod
a=1.25
def step(v):
    lo,hi=0.,.4
    for _ in range(57):
        x=(lo+hi)/2
        if v*v*x*(1-a*x)<(1-x)*(1-2*a*x)**2:lo=x
        else:hi=x
    x=(lo+hi)/2
    r=sqrt(1-x)
    return r,sqrt(x*(1-a*x)),x
def solve(n,b=0.):
    plan=[]
    v=b
    for j in range(n):
        r,f,x=step(v)
        new=v*r+f
        assert abs(new**2-v**2-1+a*x*(1-a*x*x)/(1-a*x)) < 1.e-9*max(new,1.)
        plan.append((r,f))
        v=new
    w=1.;scores=[]
    for r,f in reversed(plan):
        scores.append(w*f)
        w*=r
    total=fsum(scores)
    assert abs(total+b*w-v)<1e-9*(1+v)
    return w,total,list(reversed(plan))
def bounds(n,v):
    lower=max(.3776416,v/n)
    upper=min(1/sqrt(5),.3776432+.434/n)
    assert lower<=upper+1e-12
    return (1+v/n)/2,(1+lower)/2,(1+upper)/2
if __name__=="__main__":
    print("Turns  hidden optimum   feedback lower   feedback upper  (rounded fractions)")
    for n in (1,2,3,10,100,1000,10000):
        print("%5d  %.9f       %.9f      %.9f"%((n,)+bounds(n,solve(n)[1])))
