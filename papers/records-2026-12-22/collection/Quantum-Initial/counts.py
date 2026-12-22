"""Finite binary readings and exact intervals for 100 groups."""
from bounds import S,F,num,times,add,mul,inv,sub,show,step,record,determinant
from math import isqrt, comb

def root(x):
    a,b=x
    return isqrt(a*S),isqrt(b*S)+1
def power(x,n):
    y=num(1)
    for _ in range(n): y=mul(y,x)
    return y
def pack(q):
    return num(q.numerator,q.denominator)
def init(sign,N=100):
    z=F(sign,2*isqrt(N))
    assert isqrt(N)**2==N
    r=root(pack(1+z*z))
    h=root(times(add(times(r,3),num(1)),1,4))
    return [h,num(1),r,r,pack(z),num(1),num(0)]
def evolve(sign):
    state=init(sign)
    s=F(1107,400)
    goal=pack(s)
    bracket=None
    for k in range(1,830):
        old=state
        state=step(old)
        if old[-1][1]<goal[0] and state[-1][0]>goal[1]:
            lo=old
            t0=F(k-1,100)
            dt=F(1,100)
            for _ in range(27):
                dt/=2
                mid=step(lo,dt=dt)
                if mid[-1][1]<goal[0]:
                    t0+=dt
                    lo=mid
                else:
                    assert mid[-1][0]>goal[1]
            bracket=(pack(t0)[0],pack(t0+dt)[1])
        if k==800:
            C=record(state)
            D=determinant(C)
            assert D[0]<=S<=D[1]
            V=add(C[0],times(C[1],1,10000),times(C[2],1,50))
            print("sign",sign,"V, s at t=8",show(V),show(state[-1]))
    assert bracket
    print("echo time",show(bracket))
    return C,V,bracket
def cdfcenter(x):
    # Probability |N(0,1)| <= x. The quoted pi interval is wider than
    # the enclosure from the alternating series for Machin's identity.
    def atan(d):
        return sum(F((-1)**k,(2*k+1)*d**(2*k+1)) for k in range(33))
    a=16*atan(5)-4*atan(239)
    pi=(pack(a-F(1,10**38))[0],pack(a+F(1,10**38))[1])
    assert 0<x[0] and x[1]<S*3//2
    u=x
    total=num(0)
    m=times(mul(x,x),-1,2)
    for k in range(32):
        total=add(total,times(u,1,2*k+1))
        u=times(mul(u,m),1,k+1)
    radius=max(abs(a) for a in u)
    return mul(root(times(inv(pi),2)),add(total,(-radius,radius)))
def sinus(x):
    assert max(abs(a) for a in x)<S//4
    m=times(mul(x,x),-1)
    u=x
    total=num(0)
    for k in range(12):
        total=add(total,u)
        u=times(mul(m,u),1,(2*k+2)*(2*k+3))
    radius=max(abs(a) for a in u)
    return add(total,(-radius,radius))
def tail(n,k,p):
    def evalone(a,up):
        q=S-a
        v=[S]+[0]*k
        for _ in range(n):
            for i in range(1,k+1)[::-1]:
                v[i]=(v[i]*q+v[i-1]*a+(S-1 if up else 0))//S
        return v[k]
    assert 0<p[0]<=p[1]<S
    return evalone(p[0],False),evalone(p[1],True)
def trial(n,k,u,v):
    a,b=tail(n,k,u),tail(n,k,v)
    answer=times(add(a,sub(num(1),b)),1,2)
    print("p+ p- success",show(u),show(v),show(answer))
    return answer
if __name__=="__main__":
    p,q=evolve(1),evolve(-1)
    D=determinant([add(x,y) for x,y in zip(p[0],q[0])])
    oi=power(num(400,401),300)
    of=power(times(inv(D),4),300)
    din=root(sub(num(1),oi))
    dout=root(sub(num(1),of))
    limit=times(add(num(1),din),1,2)
    cost=times(sub(dout,din),1,2)
    print("times 10^10 input overlap squared, input and output distance",show(oi),show(din),show(dout))
    print("best input success and minimal worst error in field state",show(limit),show(cost))
    fields=[cdfcenter(mul(num(14,125),inv(root(r[1])))) for r in (p,q)]
    clocks=[times(add(num(1),sinus(times(sub(r[2],num(8)),2))),1,2) for r in (p,q)]
    A=trial(600,410,*fields)
    B=trial(100,51,*clocks)
    for n,pair in ((600,fields),(100,clocks)):
        gap=sub(*pair)
        var=times(mul(mul(gap,gap),mul(oi,inv(sub(num(1),oi)))),n,4)
        correlation=times(sub(var,num(1,4)),1,n-1)
        print("n, variance floor per bit, mean covariance floor times 10^10",n,show(var),show(correlation))
        assert var[0]>S//4
    assert A[0]>B[0]>limit[1]
    assert limit[1]<864*S//1000 and cost[0]>S//10
