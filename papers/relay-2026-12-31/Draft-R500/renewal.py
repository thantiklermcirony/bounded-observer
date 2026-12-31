"""Evaluate the two attaining policies by a finite recursion."""
from fractions import Fraction as Q
from math import ceil,sqrt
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
def values(n):
    v=[0.]
    for _ in range(n):
        r,f,_=step(v[-1])
        v.append(v[-1]*r+f)
    return v
def channel(K):
    rows=[((a+b)/2,abs((a-b)/(a+b))) for a,b in K if a+b]
    assert sum(a for a,b in K)==sum(b for a,b in K)==1
    return rows,sum(p*t*t for p,t in rows)
def run(n,K,v):
    rows,tau=channel(K)
    g2=tau+Q(1,n)
    cyc=[]
    for p,t in rows:
        m=ceil(t*t/(2*g2))
        assert m<=(n+1)//2
        cyc.append((float(p),m,2*float(t)*v[m]/sqrt(5)))
    result=[0.];counts=[0.]
    for l in range(1,n//2+1):
        result.append(sum(p*(w+result[max(0,l-1-m)]) for p,m,w in cyc))
        counts.append(1+sum(p*counts[max(0,l-1-m)] for p,m,w in cyc))
    assert abs(result[-1]-counts[-1]*sum(p*w for p,m,w in cyc))<1e-8
    if n>=2:assert counts[-1]>=2*n/15-1e-10
    gain=max(v[n],result[-1])/(2*n)
    assert sqrt(float(g2))/60<=gain+1e-12
    assert gain<=min(1/(2*sqrt(5)),sqrt(.5/n+16*float(tau)/27))+1e-10
    return gain
if __name__=="__main__":
    v=values(10000);count=0
    for j in range(11):
        for k in range(11):
            K=[(Q(j,10),Q(k,10)),(1-Q(j,10),1-Q(k,10))]
            for n in (1,2,3,4,5,9,10,20,50,127,512):
                run(n,K,v);count+=1
    print(count,"channel and horizon tests passed")
    print("Same quality, different policies. Best of the two constructed accuracies")
    for n in (10,100,1000,10000):
        h=Q(1,100);a=Q(11,20)
        er=[(h,0),(0,h),(1-h,1-h)];fl=[(a,1-a),(1-a,a)]
        assert channel(er)[1]==channel(fl)[1]==h
        print(n,"erasure %.8f, symmetric %.8f"%(.5+run(n,er,v),.5+run(n,fl,v)))
