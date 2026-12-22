"""Stationarity test for the proposed signed-mean drift. Python standard library."""
from math import comb, tanh, cosh, exp
from fractions import Fraction as F
from itertools import product
S = 10**45

def ceil(a,b):
    return -((-a)//b)

def base(A,n):
    # exp(A/(2n)). Bound the Taylor remainder by a geometric series.
    x=A/(2*n)
    assert 0<x<1
    term=total=F(1)
    for k in range(1,42):
        term*=x/k
        total+=term
    tail=term*x/42/(1-x/43)
    return int(S*total),int(S*(total+tail))+1

def power(pair,k):
    lo=hi=S
    a,b=pair
    while k:
        if k%2:
            lo=lo*a//S
            hi=ceil(hi*b,S)
        a=a*a//S
        b=ceil(b*b,S)
        k//=2
    return lo,hi

def fmt(v):
    p=10**12
    assert (v*S).denominator==1
    u=int(v*p)
    assert F(u,p)==v
    return ('-' if u<0 else '')+str(abs(u)//p)+'.'+str(abs(u)%p).zfill(12)

def certify(A,n):
    # m=N-2k>0 labels the negative half. All arithmetic is outward.
    root=base(A,n)
    dl=du=comb(n,n//2)*S if n%2==0 else 0
    lower=upper=0
    failures=[]
    for k in range((n+1)//2):
        m=n-2*k
        u,v=power(root,m*m)
        c=comb(n,k)
        dl+=2*c*u
        du+=2*c*v
        a,b=power(root,4*m)
        tl=S*(a-S)//(a+S)
        tu=ceil(S*(b-S),b+S)
        # signed drift m/n - tanh(Am/n), in units 1/S.
        bl=m*S//n-tu
        bu=ceil(m*S,n)-tl
        lower+=c*min(bl*u,bl*v)
        upper+=c*max(bu*u,bu*v)
        # Test the necessary noise inequality on both halves.
        if S*S-tl*tl < 2*S*max(0,bl,-bu):
            failures.append(k)
        else:
            assert S*S-tu*tu >= 2*S*max(abs(bl),abs(bu))
    lo=min(F(lower,S*dl),F(lower,S*du))
    hi=max(F(upper,S*dl),F(upper,S*du))
    outlo=F((lo*10**12)//1,10**12)
    outhi=F(-((-hi*10**12)//1),10**12)
    assert outhi-outlo==F(1,10**12)
    assert outhi<0 or outlo>0
    print(str(A),n,fmt(outlo),fmt(outhi),2*len(failures))
    if n==450:
        assert failures==list(range(6 if A==F(21,20) else 5))
    return lo>0

def reserve(A,n):
    # R S_i R, lifted to all visible and hidden bit assignments.
    states=list(product((-1,1),repeat=n+1))
    weights={x:exp(A*sum(x)**2/(2*n)) for x in states}
    def refresh(x,r):
        return (1+r*tanh(A*sum(x[:-1])/n))/2
    rows={}
    for x in states:
        p={}
        for r,i,z in product((-1,1),range(n),(-1,1)):
            y=x[:i]+(r,)+x[i+1:-1]+(z,)
            p[y]=p.get(y,0.)+refresh(x,r)*refresh(y,z)/n
        rows[x]=p
        assert abs(sum(p.values())-1)<1e-13
        m=sum(x[:-1])/n
        delta=[(sum(y[:-1])/n-m,w) for y,w in p.items()]
        f=tanh(A*m)
        assert abs(n*sum(d*w for d,w in delta)-(f-m))<1e-13
        assert abs(n*n*sum(d*d*w for d,w in delta)-2*(1-m*f))<1e-13
        assert abs((weights[x[:-1]+(-1,)]+weights[x[:-1]+(1,)])/
            (2*exp(A*(sum(x[:-1])**2+1)/(2*n))*cosh(A*m))-1)<1e-13
    for x,p in rows.items():
        for y,q in p.items():
            assert abs(q*weights[x]/weights[y]-rows[y][x])<1e-13

if __name__=='__main__':
    print('A N cut_lower cut_upper states_failing_noise')
    for a,sizes,signs in [(F(21,20),[450,1502,1504,2000],[1,1,0,0]),
                          (F(441,400),[276,278,450,2000],[1,0,0,0])]:
        for n,sign in zip(sizes,signs):
            assert certify(a,n)==sign
    for n in range(1,9):
        for a in (0,.8,1,1.05,1.1025,2):
            reserve(a,n)
    print('Reserve-spin lift: 48 full transition checks passed, N=1 through 8.')
