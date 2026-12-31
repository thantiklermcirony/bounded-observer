"""Optimal schedules at finite horizon, no fitted constants."""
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
def target(n,R):
    assert n>=1 and 0<=R<=1
    if R==1:return 1.,0.,[(1.,0.)]*n
    initial=solve(n)
    if initial[0]>=R:return initial
    lower,upper=0.,1.
    while solve(n,upper)[0]<R:upper*=2
    for _ in range(48):
        middle=(lower+upper)/2
        if solve(n,middle)[0]<R:lower=middle
        else:upper=middle
    best=solve(n,upper)
    assert abs(best[0]-R)<1.e-9
    return best
if __name__=='__main__':
    v=0.;w=1.
    print("  trials   expected correct    extra correct     final weight   V^2 - n + 1.25 log n")
    for n in range(1,100001):
        r,f,x=step(v)
        v=r*v+f;w*=r
        if n in [1,2,5,10,100,1000,10000,100000]:
            print("%8d %18.7f %16.7f %16.9f %16.9f"%(n,(n+v)/2,v/2,w,v*v-n+a*log(n)))
        assert n/5-1.e-10<=v*v<=n+1.e-10
    print("100 trials, balanced initial qubit")
    print("  required     achieved   expected correct   first ratio  last ratio")
    for R in (0,.25,.5,.8,.95,.98,.99,1.):
        w,v,plan=target(100,R)
        assert v*v<=100*(1-R*R)+1e-9
        assert all(x[0]>=y[0] for x,y in zip(plan,plan[1:]))
        print("%10.4f %12.8f %18.8f %13.8f %11.8f"%(R,w,50+v/2,plan[0][0],plan[-1][0]))
