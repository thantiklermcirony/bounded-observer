"""Exact rational tests of the stationary toy clock. No data inputs."""
from fractions import Fraction as F
def mean(xs,p):return sum(x*y for x,y in zip(xs,p,strict=True))
def cond(p,L):
    a=mean(p,L)
    assert 0<a<1
    return [r*x/a for r,x in zip(p,L)], [r*(1-x)/(1-a) for r,x in zip(p,L)],a
# Two times +/- pi/3, phase at integer x. cos(x*pi/3) by recurrence.
c0,c1=F(1),F(1,2)
rows=[]
for x in range(25):
    rows.append((c0*c0,F(1,4**(x*x))))
    c0,c1=c1,c1-c0
assert rows[:2]==[(1,1),(F(1,4),F(1,4))]
assert rows[2]==(F(1,4),F(1,256)) and rows[3]==(1,F(1,262144))
print("Clock and Gaussian at x = 0,1,2,3:",' '.join(f"{a}/{b}" if b==1 else f"({a}, {b})" for a,b in rows[:4]))
n=0
for k in range(1,21):
    p=[F(k,22),F(21-k,22),F(1,22)]
    h=[2,-1,4]
    for r in range(11):
        eta=F(r,10)
        L=[eta*v+(1-eta)/2 for v,g in rows[:3]]
        a,b,s=cond(p,L)
        assert [s*x+(1-s)*y for x,y in zip(a,b)]==p
        cov=mean([q*w for q,w in zip(h,L)],p)-s*mean(h,p)
        assert s*(mean(h,a)-mean(h,p))==cov
        assert (1-s)*(mean(h,b)-mean(h,p))==-cov
        if r==0:assert p==a==b
        # Equal alternatives with partially distinguishable middle routes
        assert F(1,2)-(1-eta)/2==eta/2
        n+=1
print(n,"population, covariance and visibility checks passed.")
